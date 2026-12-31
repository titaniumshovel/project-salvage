"""Create the public reading editions of Project Salvage. Standard library, offline.

After changing the census or findings CSVs, run python3 -B analysis/vessel_index.py.
Run from the repository with python3 -B analysis/site_text.py [--check].
Only the named public sources below are read. No script or form is executed.
"""
import argparse
from vessel_index import build_index, reading_edition
import csv
from hashlib import sha256
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from urllib.parse import urljoin, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SITE = 'https://titaniumshovel.github.io/project-salvage/'
GIT = 'https://github.com/titaniumshovel/project-salvage'
BLOB = GIT + '/blob/main/'
# NOAA prints degrees followed by decimal minutes. Keep the source precision.
WRECK_POSITION = dict(
    source='https://stellwagen.noaa.gov/maritime/unidentified-trawler.html',
    as_published='N 42-18.73056 W 70-17.8425',
    degrees_decimal_minutes='42° 18.73056′ N, 70° 17.8425′ W',
    latitude_decimal_degrees=42.312176, longitude_decimal_degrees=-70.297375,
)
STATUS = 'Unidentified. AI analysis awaiting human review.'
NOTICE = ('The 55 ft estimate comes from the 19 ft beam. The dive team’s wreck page and NOAA both give about 65 ft. '
          'We do not know if their estimates are independent. A physical fit does not identify a vessel. '
          'Use the source links to check each claim. The reconstructions are illustrations.')
CREDIT = ('Wide wheelhouse view by Matthew Lawrence / NOAA, Stellwagen Bank National Marine Sanctuary. '
          'K photographs © Heather Knowles, used with permission. Ask Heather Knowles before reuse. '
          'Credit the original photographer for each image. This edition links to the images.')
PAGES = ['index.html', 'dives/index.html', 'review/index.html', 'model/index.html',
         'hulls/index.html', 'map/index.html', 'voyage/index.html', 'sonar/index.html',
         'frames/index.html', 'frames/files.html', 'census/index.html', 'fieldwork/index.html',
         'fieldwork/1991.html', 'fieldwork/microphone.html']
NOTES = ['photographs', 'photo-review', 'six-dives', 'second-look', 'film', 'reconstruction',
         'scale-check', 'trade-evidence', 'comparison', 'boardings', 'sarah-marie', 'hull-268', 'records',
         'sonar', 'newspapers', 'field-review', 'field-records']
DOCUMENTS = ['notes/' + n + '.md' for n in NOTES] + ['README.md', 'CONTRIBUTING.md']
TABLES = ('Pilothouse-points august-2009 boardings boarding-review later-boardings sarah-marie star-lookups star-permits sector-ix-2015 sector-ix-events brightness-control dive-checks dive-copies '
          'dive-matches fit-inputs guide-areas guide-overlap guide-photo hull-tilt last-109-events '
          'last-109-lengths lengths position-review six-dives shot-tests wall-motion wall-points wall-tests '
          'sonar-excerpts sonar-ranks sonar-settings camera-coverage dive-point-controls record-gaps '
          'expectation-events sonar-comparison survey-receipts')
DATA = ['analysis/' + n + '.csv' for n in TABLES.split()] + [
    'analysis/Pilothouse.json', 'analysis/photo-review.json', 'analysis/review-outlines.json',
    'analysis/sheet-review.json', 'images/sources.json', 'notes/trade-sources.csv',
    'notes/hull-268.json', 'model/Stellwagen-trawler.pdf']
DATA += ['fieldwork/1991-Archive-Guide.pdf', 'fieldwork/Survey-locator.pdf',
         'fieldwork/Albatross-IV-archive-guide.pdf', 'fieldwork/tracks.svg',
         'analysis/fieldwork/Mic-guides.json']
for folder in ('analysis/census', 'analysis/press', 'analysis/fieldwork'):
    DOCUMENTS += sorted(p.relative_to(ROOT).as_posix() for p in (ROOT / folder).glob('*.md'))
    DATA += sorted(p.relative_to(ROOT).as_posix() for p in (ROOT / folder).glob('*.csv'))
VOID = set('area base br col embed hr img input link meta param source track wbr'.split())


def read(name):
    return (ROOT / name).read_text(encoding='utf-8')


def link(href, path):
    absolute = urljoin(SITE + path, href)
    parts = urlsplit(absolute)
    if parts.scheme != 'https' or parts.username or parts.password:
        raise ValueError('Unexpected link in ' + path)
    if absolute.startswith(SITE):
        item = parts.path[len(urlsplit(SITE).path):]
        if not (ROOT / (item or '.')).exists() and item not in ('llms.txt', 'site.json', 'site.md'):
            raise FileNotFoundError(item + ' linked by ' + path)
        if item in DOCUMENTS or item.endswith(('.swift', '.py', '.js')):
            return BLOB + absolute[len(SITE):]
        if item.endswith('index.html'):
            return absolute.replace('index.html', '', 1)
    return absolute


class Node:
    def __init__(self, tag, attrs=()):
        self.tag, self.attrs, self.children = tag, dict(attrs), []

    def descendants(self, *tags):
        for child in self.children:
            if isinstance(child, Node):
                if child.tag in tags:
                    yield child
                yield from child.descendants(*tags)


class Article(HTMLParser):
    def __init__(self, name):
        super().__init__()
        self.name, self.root = name, Node('root')
        self.stack = [self.root]
        self.feed(read(name))
        self.close()
        if len(self.stack) != 1:
            raise ValueError('Unclosed markup in ' + name)

    def handle_starttag(self, tag, attrs):
        child = Node(tag, attrs)
        self.stack[-1].children.append(child)
        if tag not in VOID:
            self.stack.append(child)

    def handle_endtag(self, tag):
        if self.stack[-1].tag != tag:
            raise ValueError('Unbalanced ' + tag + ' in ' + self.name)
        self.stack.pop()

    def handle_data(self, data):
        self.stack[-1].children.append(data)

    def render(self, el, within_link=False):
        if isinstance(el, str):
            return re.sub(r'\s+', ' ', el).replace('↗', '')
        t, a = el.tag, el.attrs
        if t == 'form' and a.get('id') == 'clue-form':
            return '\n\n' + '\n\n'.join(self.render(p) for p in el.descendants('p')
                                        if p.attrs.get('id') in ('sharing', 'privacy'))
        if (t in ('svg', 'script', 'style', 'button', 'noscript', 'dialog', 'select',
                  'textarea', 'input', 'form', 'label', 'legend', 'output', 'header') or
                a.get('aria-hidden') == 'true' or 'hidden' in a or
                a.get('id') in ('study', 'agents', 'directions', 'load-note', 'list', 'detail') or
                'pin' in a.get('class', '').split()):
            return ''
        if t == 'img':
            alt = a.get('alt', '').strip()
            if not alt or not a.get('src'):
                return ''
            if within_link:
                return alt
            return '\n\n[' + alt + '](' + link(a['src'], self.name) + ')\n\n'
        if t == 'table':
            rows = []
            captions = list(el.descendants('caption'))
            if captions:
                rows.append(self.render(captions[0]).strip() + '\n')
            for i, tr in enumerate(el.descendants('tr')):
                cells = [self.render(c).strip().replace('|', r'\|') for c in tr.descendants('td', 'th')]
                rows.append('| ' + ' | '.join(cells) + ' |')
                if not i:
                    rows.append('| ' + ' | '.join(['---'] * len(cells)) + ' |')
            return '\n\n' + '\n'.join(rows) + '\n\n'
        if t == 'br':
            return ' '
        text = ''.join(self.render(child, within_link or t == 'a') for child in el.children).strip()
        if not text:
            return ''
        if t == 'a':
            if a.get('href'):
                return ' [' + flat(text) + '](' + link(a['href'], self.name) + ') '
            return ' ' + text + ' '
        if t in ('h1', 'h2', 'h3', 'h4', 'summary'):
            level = 3 if t == 'summary' else int(t[1])
            return '\n\n' + '#' * level + ' ' + flat(text) + '\n\n'
        if t in ('p', 'figcaption', 'li', 'nav', 'section', 'div', 'aside', 'details', 'article', 'figure', 'footer'):
            return '\n\n' + text + '\n\n'
        if t in ('span', 'em', 'b', 'strong', 'i', 'time'):
            return ' ' + text + ' '
        return text


def flat(s):
    return ' '.join(s.split())


def clean(s):
    s = re.sub(r'[ \t]+', ' ', s)
    s = re.sub(r' +([,.;?!])', r'\1', s)
    s = re.sub(r' *\n *', '\n', s)
    return re.sub(r'\n{3,}', '\n\n', s).strip()


def source_page(name):
    doc = Article(name)
    title = flat(doc.render(next(doc.root.descendants('h1')))).lstrip('# ')
    content = '\n\n'.join(doc.render(e) for e in doc.root.descendants('main', 'footer'))
    if name == 'voyage/index.html':
        # Compass bearings are angles. Spell the unit out in the reading editions.
        assert re.findall(r'[0-9.]+°', content) == [str(x) + '°' for x in (19.66, 350, 335, 2)]
        content = content.replace('°', ' degrees')
    return dict(title=clean(title), url=link(name, ''), markdown=clean(content))


def note(name):
    md = read(name)
    if name == 'README.md':
        md = re.sub(r' To preview it from a clone, run [^\n]+', '', md)
        md = '# Project Salvage\n\n' + md[md.index('> **The AI analysis'):]
    # References are absolute even when the reader has downloaded just one file.
    md = re.sub(r'\]\(([^()\s]+)\)', lambda m: '](' + link(m[1], name) + ')', md)
    md = re.sub(r'<summary>(.*?)</summary>', r'### \1', md).replace('<details>', '').replace('</details>', '')
    md = re.sub(r'\[!\[([^\]]+)\]\(([^)]+)\)\]\(([^)]+)\)', r'[\1](\2) · [Context](\3)', md)
    md = md.replace('![', '[')
    md = '\n'.join(row.rstrip() for row in md.splitlines())
    return dict(title=md.splitlines()[0].lstrip('# '), url=BLOB + name, markdown=md.strip())


def embedded(name):
    text = read(name)
    return json.loads(text[text.index('{'):text.rindex('}') + 1])


def model_captions():
    # Read string literals only. Never run JavaScript to build a text edition.
    js = read('model/model.js')
    out = {}
    for key in ('boatViews', 'wreckViews'):
        body = js.split('const ' + key + ' = {', 1)[1].split('};', 1)[0]
        out[key] = {k: json.loads(v) for k, v in re.findall(r'^ +(\w+): (.+?)(?:,)?$', body, re.M)}
        assert len(out[key]) == 8
    return out


def asset(path):
    data = (ROOT / path).read_bytes()
    entry = dict(url=SITE + path, sha256=sha256(data).hexdigest(), bytes=len(data))
    if path.endswith('.csv'):
        with (ROOT / path).open(encoding='utf-8-sig', newline='') as f:
            records = csv.reader(f)
            entry['fields'] = next(records)
            entry['rows'] = sum(1 for _ in records)
    return entry


def extra_content(pages):
    checks = json.loads(read('dives/index.html').split('<script id="data" type="application/json">')[1].split('</script>')[0])
    assert checks['public'] and len(checks['photos']) == 22 and len(checks['checks']) == 8
    parts = ['## Photograph checks', 'Photos © Heather Knowles. AI analysis awaiting human review.']
    for check in checks['checks']:
        images = dict.fromkeys(i[0] for i in check['images'])
        pics = ' · '.join(f'[{k}]({SITE}dives/photos/{k}.jpg)' for k in images)
        parts += [f"### [{check['title']}]({SITE}dives/#{check['slug']})", pics,
                  check['instruct'], check['answer'], check['seek']]
    parts += ['## Credited review photographs']
    for name, shot in checks['photos'].items():
        shot['url'] = link('dives/photos/' + name + '.jpg', '')
        parts.append(f"[{name}]({shot['url']}) · {shot['day']} · {shot['alt']}")
    pages[1]['markdown'] += '\n\n' + '\n\n'.join(parts)
    model = model_captions()
    parts = ['## AI model views', 'The models are hypotheses. The photographs are the evidence.']
    for key, text in model['boatViews'].items():
        stem = 'spin/{}-00' if key == 'spin' else 'views/{}-' + key
        sizes = ' · '.join(f'[{size} ft]({link("model/" + stem.format(size) + ".webp", "")})'
                           for size in (55, 65))
        parts.append(sizes + ' — ' + text)
    for key, (title, text) in model['wreckViews'].items():
        parts.append(f'[{title}]({link("model/views/site-" + key + ".webp", "")}) — {text}')
    pages[3]['markdown'] += '\n\n' + '\n\n'.join(parts)
    hulls = embedded('hulls/observations.js')
    size = hulls['cohort']
    sample = hulls.pop('sample')
    assert size == 475 and len(sample) == 478 and len(hulls['examples']) == 26
    hulls['sample'] = sample[:size]
    hulls['outside_sample'] = sample[size:]
    hulls['indexing'] = ('Examples use zero-based row indices. Rows from 475 onward refer to outside_sample '
                         'in order. Points are physical comparisons. None is an identity probability.')
    parts = ['## Named and unnamed examples', hulls['indexing']]
    for v in hulls['examples']:
        ident = v['number'] or 'yard-1979'
        title = v['name'] + (' · ' + v['number'] if v['number'] else '')
        if v['row'] >= size:
            title += ' · outside the 475'
        parts += [f'### [{title}]({SITE}hulls/?boat={ident}#example)', v['fit'], v['history']]
        parts.append(' · '.join('[' + a + '](' + url + ')' for a, url in v['sources']))
    pages[4]['markdown'] += '\n\n' + '\n\n'.join(parts)
    raw = embedded('map/exclusions-data.js')
    # Omit placement offsets and coastline geometry. The links lead to the public exhibit.
    fields = ('reference file date name number case code material fishing flag source_condition '
              'description review participants source_locator distance_nm coincident_refs').split()
    rows = [{key: r[key] for key in fields if key in r} for r in raw['records']]
    assert len(rows) == 162
    atlas = dict(sources=raw['scope']['sources'], records=rows,
                 scope='144 vessel entries and 18 investigation activities. Distances are in nautical miles. '
                       'No plotting geometry is included. These records are unsuitable for navigation.')
    parts = ['## Report index', atlas['scope']]
    for r in rows:
        values = [str(r.get(k) or '') for k in ('reference', 'date', 'name', 'number', 'source_locator')]
        parts.append('**' + ' · '.join(filter(None, values)) + '** ' + str(r['review'] or ''))
    pages[5]['markdown'] += '\n\n' + '\n\n'.join(parts)
    return dict(dive_review=checks, model_captions=model, hull_comparison=hulls, nearby_reports=atlas)


def build():
    bundle, census = build_index()
    if read('census/list.js') != bundle or read('analysis/press/README.md') != reading_edition():
        raise ValueError('Rebuild the index and reading notes with analysis/vessel_index.py')
    pages = [source_page(p) for p in PAGES]
    notes = [note(p) for p in DOCUMENTS]
    for page in (pages[0], next(p for p in pages if p['url'] == SITE + 'map/')):
        for key in ('source', 'degrees_decimal_minutes'):
            if WRECK_POSITION[key] not in page['markdown']:
                raise ValueError('Check NOAA position on ' + page['url'])
    exhibits = extra_content(pages)
    assets = [asset(p) for p in DATA]
    date = re.search(r'<time datetime="(\d{4}-\d{2}-\d{2})"', read(PAGES[0]))[1]
    with (ROOT / 'analysis/boardings.csv').open(encoding='utf-8', newline='') as f:
        boards = list(csv.DictReader(f))
    accepted = sum(r['result'] == 'later' for r in boards)
    conflict = [r for r in boards if r['result'] == 'conflict']
    assert len(boards) == 475 and accepted == 369 and len(conflict) == 1
    assert conflict[0]['official_number'] == '585098'
    stats = dict(cohort=len(boards), accepted_later_boarding=accepted,
                 without_accepted_later_boarding=len(boards) - accepted,
                 conflicts_included_in_without=len(conflict), source=SITE + 'analysis/boardings.csv')
    public = dict(title='Project Salvage · Stellwagen Bank', as_of=date, home=SITE, wreck_position=WRECK_POSITION,
                  status=STATUS, interpretation=NOTICE, image_credit=CREDIT, boarding_counts=stats,
                  census_counts=census, vessel_index=json.loads(bundle.partition(' = ')[2].rstrip(';\n')),
                  pages=pages, documents=notes, **exhibits, public_files=assets)
    index = ['# Project Salvage · Stellwagen Bank', '> ' + STATUS, NOTICE,
             'The most useful clue would be a dated photograph or a refit record showing the wheelhouse and working deck.',
             f"[NOAA wreck position]({WRECK_POSITION['source']}) · {WRECK_POSITION['degrees_decimal_minutes']}",
             CREDIT, '## Reading editions',
             f'- [Complete Markdown]({SITE}site.md)\n- [Text and structured records]({SITE}site.json)\n'
             f'- [Source repository]({GIT})\n- [Share a clue]({SITE}#contact)\n'
             '- [Project Salvage on YouTube](https://www.youtube.com/@ProjectSalvage)\n'
             '- [Community discussion](https://www.reddit.com/r/ProjectSalvage/)']
    for heading, docs in [('Public pages', pages), ('Research notes and project guides', notes)]:
        index += ['## ' + heading, '\n'.join(f"- [{d['title']}]({d['url']})" for d in docs)]
    short = '\n\n'.join(index) + '\n'
    full = [short.rstrip(), 'Text edition · ' + date,
            'The interactive settings remain on the linked pages. The report index omits map geometry. '
            'Source files are linked below. The separate public research log is not part of this snapshot.']
    for d in pages + notes:
        full += ['---', '[Source · ' + d['title'] + '](' + d['url'] + ')', d['markdown']]
    full += ['## Data and model sheet', '\n'.join(f"- [{p}]({a['url']})" for p, a in zip(DATA, assets))]
    rendered = {'site.md': '\n\n'.join(full) + '\n', 'llms.txt': short,
                'site.json': json.dumps(public, ensure_ascii=False, indent=2) + '\n'}
    for name, text in rendered.items():
        if re.search(r'(?i)(<script|<form|mailto:|[\w.+-]+@[\w-]+\.\w+|formsubmit\.co/(?!documentation)|'
                     r'/(?:Users|home)/|file:///|\.local/|mail\.google|drive\.google|google-site-verification|'
                     r'localhost|127\.0\.0\.1|(?:east|north)_nm")', text):
            raise ValueError('Unexpected sensitive content in ' + name)
    return rendered


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='verify the editions without writing')
    args = parser.parse_args()
    files = build()
    for name, body in files.items():
        target = ROOT / name
        data = body.encode('utf-8')
        if args.check:
            if not target.is_file() or target.read_bytes() != data:
                raise SystemExit('Rebuild ' + name + ' with analysis/site_text.py')
        else:
            target.write_bytes(data)
        print(name, len(data), sha256(data).hexdigest())


if __name__ == '__main__':
    main()

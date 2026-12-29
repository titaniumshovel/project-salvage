"""Build the vessel finder and the linked reading edition from the public CSVs."""
import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import quote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SITE = 'https://titaniumshovel.github.io/project-salvage/'


def rows(name):
    with (ROOT / 'analysis' / (name + '.csv')).open(encoding='utf-8-sig', newline='') as stream:
        yield from csv.DictReader(stream)


def label(name):
    return re.sub('[^A-Z0-9]', '', name.upper().replace('&', 'AND'))


def build_index():
    census = list(rows('census/Cohorts'))
    gaps = {row['number']: row for row in rows('census/Gap-register')}
    numbers = {c['number'] for c in census}
    assert len(numbers) == len(census) == 1856
    assert set(gaps) == {c['number'] for c in census if c['outcome'] != 'later'}
    assert len(gaps) == 1037
    totals = Counter(c['frame'] for c in census)
    accepted = Counter(c['frame'] for c in census if c['outcome'] == 'later')
    assert totals == {'C475': 475, 'Supplement': 1370, 'Z': 11}
    assert accepted == {'C475': 369, 'Supplement': 447, 'Z': 3}
    assert sum(int(c['accepted_later']) for c in census) == 9056
    aliases = defaultdict(list)
    for row in rows('census/Annual-observations'):
        aliases[row['number']].append(row['name'])
    for row in rows('census/Original-records'):
        aliases[row['number']].extend([row['entry_label'], row['roster_later_label']])
    # Documented spellings in findings F066–68 and F075–80. These help retrieval only.
    aliases['291259'].extend(['Tern', 'Ellen J.', 'Fedelsono', 'Fedelsonu', 'Kristy & Sandra'])
    aliases['555196'].extend(['Triumph', 'Rose & Pat', 'Andmac', 'And Mac'])
    output = []
    for c in census:
        n = c['number']
        gap = gaps.get(n, {})
        names = {}
        for name in [c['comparison_label'], c['profile_name']] + aliases[n]:
            if label(name) and label(name) not in ('NA', 'NONE', 'UNKNOWN'):
                names.setdefault(label(name), name.strip())
        assert names
        data = dict(number=n, names=list(names.values()), group=c['frame'], result=c['outcome'],
                    profile=c['US_profile'], count=int(c['accepted_later']))
        if c['outcome'] == 'later':
            assert data['count'] > 0 and c['last_later'] and c['last_later_id']
            data.update(date=c['last_later'], activity=c['last_later_id'])
        else:
            assert not data['count']
            data.update(assessment=gap['assessment_I'], status=gap['retained_status'],
                        why=gap['reason_I'], seek=gap['record_to_seek_I'])
        output.append(data)
    output.sort(key=lambda x: (label(x['names'][0]), x['number']))
    serialized = json.dumps(output, ensure_ascii=False, separators=(',', ':'))
    stats = dict(numbers=len(output), accepted_later_boarding=sum(accepted.values()),
                 without_accepted_later_boarding=len(gaps), groups={
                     key: dict(numbers=total, accepted_later_boarding=accepted[key])
                     for key, total in totals.items()}, source=SITE + 'analysis/census/Cohorts.csv')
    return 'const VESSELS = ' + serialized + ';\n', stats


def reading_edition():
    citations = defaultdict(list)
    for ref in rows('press/research-citations'):
        target = ref['source']
        assert urlsplit(target).scheme == 'https'
        target = quote(target, safe=':/?&=+%#,@!$;~*-._')
        text = ref['citation'].replace('[', '(').replace(']', ')')
        citations[ref['finding']].append((ref['key'], f'[{text}]({target})'))
    sections = [
        '# Fishing boats, newspaper notices and the search for earlier records',
        '**AI analysis awaiting human review · 29 December 2026.** The wreck remains unidentified. '
        'This reading edition brings together 92 findings from newspapers, vessel registers, '
        'photographs, court notices and other records. Repeated notices can describe the same event. '
        'A confirmed listing establishes what a record says. A vessel identification requires independent evidence.',
        '## Where to start',
        '- [The 1995 sale notice for Susie S.](#f075) and [the photograph of Tern](#f076)\n'
        '- [Rose & Pat and two conflicting build years](#f066) · [The two Higgins hulls](../census/Ksarar.md)\n'
        '- [The order renaming Miss Perri](#f050) and [Sarah Marie in 1983](#f051)\n'
        '- [Fishermen’s snag logs](#f087) and [the search for a television recording](#f089)\n'
        '- [Search the vessel index](' + SITE + 'census/) · [Send a dated reference](' + SITE + '#contact)',
        '## How to check the evidence',
        'The [456 searches](newspaper-queries.csv) record terms and date ranges. The [137 reading notes]'
        '(newspaper-evidence.csv) cover 135 different newspaper pages. The column describing access distinguishes '
        'full views, text, details and previews. Some links require a subscription. A preview only supports the '
        'visible details. Searches can miss a name when the print or the transcription is poor.',
        'Download [the findings](research-findings.csv) and [their citations](research-citations.csv). '
        'Join the two files on the finding number. The same source can appear under several findings. '
        'For the numbered vessel histories, see [the census methods](../census/Methods.md).'
    ]
    findings = list(rows('press/research-findings'))
    assert [f['finding'] for f in findings] == [f'F{i:03}' for i in range(1, 93)]
    for f in findings:
        code = f['finding']
        refs = citations[code]
        assert refs and {r[0] for r in refs} == set(f['source_keys'].split(' | ')), code
        sections.extend(['## ' + code, '**' + f['heading'] + '**', f['analysis'],
                         '\n'.join('- ' + ref[1] for ref in refs)])
    return '\n\n'.join(sections) + '\n'


if __name__ == '__main__':
    bundle, counts = build_index()
    notes = reading_edition()
    (ROOT / 'census/list.js').write_text(bundle, encoding='utf-8')
    (ROOT / 'analysis/press/README.md').write_text(notes, encoding='utf-8')
    print(counts)

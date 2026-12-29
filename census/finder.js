(() => {
  'use strict';
  if (typeof VESSELS === 'undefined') return;
  const el = id => document.getElementById(id);
  const keyword = el('keyword'), group = el('group'), decision = el('decision');
  const matches = el('matches'), total = el('total'), size = 10;
  const groups = {C475: 'Original 475', Supplement: 'Supplement', Z: 'Gulf'};
  const outcomes = {
    later: 'Accepted later boarding', 'only earlier': 'Earlier boarding only',
    'no closed boarding': 'No closed boarding', 'no direct response': 'No profile returned',
    'no usable response': 'Unusable profile', conflict: 'Conflicting entry held'
  };
  const normalize = text => text.toLowerCase().normalize('NFD').replace(/&/g, 'and').replace(/[^a-z0-9]/g, '');
  const index = VESSELS.map(v => [v.number, ...v.names.map(normalize)]);
  const format = value => value.toLocaleString('en-US');
  const github = 'https://github.com/titaniumshovel/project-salvage/blob/main/analysis/';
  const special = {
    '291259': 'press/README.md#f075', '555196': 'census/Ksarar.md',
    '612943': 'census/Findings.md', '597172': 'census/Findings.md', '290358': 'census/Findings.md',
    '585098': '../notes/boardings.md'
  };
  let page = 0, results;
  function put(parent, tag, text, cls) {
    const node = document.createElement(tag);
    if (text) node.textContent = text;
    if (cls) node.className = cls;
    parent.append(node);
    return node;
  }
  function detail(box, label, text) {
    if (!text) return;
    const line = put(box, 'p');
    put(line, 'strong', label + ' ');
    line.append(text);
  }
  function record(v, open) {
    const row = put(matches, 'details');
    const head = put(row, 'summary');
    put(head, 'span', v.number, 'number');
    put(head, 'strong', v.names[0]);
    put(head, 'span', groups[v.group], 'set');
    put(head, 'span', outcomes[v.result], 'outcome' + (v.result === 'conflict' ? ' held' : ''));
    const box = put(row, 'div', null, 'annotation');
    if (v.names.length > 1) detail(box, 'Other indexed names ·', v.names.slice(1).join(' · '));
    if (v.profile) detail(box, 'Coast Guard profile ·', v.profile);
    if (v.count) {
      detail(box, 'Last accepted boarding ·', v.date + ' · Activity ' + v.activity);
      detail(box, 'Accepted later boardings ·', format(v.count));
    } else {
      detail(box, 'Assessment ·', [v.status, v.assessment].filter(Boolean).join(' · '));
      detail(box, 'Evidence ·', v.why);
      detail(box, 'Next check ·', v.seek);
    }
    const links = put(box, 'div', null, 'sources');
    put(links, 'a', 'Link to this record').href = '?vessel=' + v.number + '#records';
    if (special[v.number]) put(links, 'a', 'Read the history ↗').href = new URL(special[v.number], github).href;
    put(links, 'a', v.count ? 'Boardings CSV' : 'Review notes CSV').href =
      '../analysis/census/' + (v.count ? 'Later-boardings' : 'Gap-register') + '.csv';
    if (open) row.open = true;
  }
  function paint() {
    const n = results.length, start = page * size, stop = Math.min(n, start + size);
    matches.replaceChildren();
    total.textContent = n === 1 ? '1 matching record' : n ?
      format(start + 1) + '–' + format(stop) + ' of ' + format(n) + ' records' : 'No matching records';
    if (!n) {
      const help = put(matches, 'p', null, 'empty');
      if (['504715','arsco','missperri','goldengreeki','sarahmarie','newbedfordstar'].includes(normalize(keyword.value))) {
        help.append('We traced 504715 separately. ');
        put(help, 'a', 'Read the five names from Arsco to New Bedford Star ↗').href =
          'https://github.com/titaniumshovel/project-salvage/blob/main/notes/sarah-marie.md';
      } else {
        help.textContent = 'Try a shorter name or clear the filters. Some historical names have yet to be linked to a number.';
      }
    }
    for (const v of results.slice(start, stop)) record(v, n === 1);
    el('page').textContent = 'Page ' + (page + 1) + ' of ' + Math.ceil(n / size);
    el('prev').disabled = !page;
    el('more').disabled = stop >= n;
    document.querySelector('.pager').hidden = n <= size;
  }
  function apply() {
    const term = normalize(keyword.value), sel = decision.value;
    results = VESSELS.filter((v, i) => {
      if (group.value && v.group !== group.value) return false;
      if (sel === 'gap' && v.count) return false;
      if (sel === 'missing' && !['no direct response','no usable response'].includes(v.result)) return false;
      if (sel && sel !== 'gap' && sel !== 'missing' && v.result !== sel) return false;
      return !term || index[i].some(s => s.includes(term));
    });
    page = 0;
    paint();
  }
  function changed() {
    if (location.search && location.protocol !== 'file:') history.replaceState(null, '', location.pathname + '#records');
    apply();
  }
  function move(by) {
    page += by;
    paint();
    total.focus({preventScroll:true});
    total.scrollIntoView({block:'start',behavior:'instant'});
  }
  el('prev').addEventListener('click', () => move(-1));
  el('more').addEventListener('click', () => move(1));
  keyword.addEventListener('input', changed);
  [group,decision].forEach(field => field.addEventListener('change', changed));
  el('reset').addEventListener('click', () => {
    keyword.value = group.value = decision.value = '';
    changed();
    keyword.focus();
  });
  const key = new URLSearchParams(location.search).get('vessel');
  if (key && /^\d{1,12}$/.test(key)) keyword.value = key;
  apply();
  el('finder').hidden = false;
  el('fallback').hidden = true;
})();

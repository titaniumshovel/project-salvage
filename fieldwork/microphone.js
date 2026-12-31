'use strict';
(() => {
  const byId = id => document.getElementById(id);
  const scene = byId('scene');
  const refs = JSON.parse(byId('models').textContent);
  const original = {title: byId('name').textContent, text: byId('observation').textContent};
  const notes = {
    y37: 'The seller attributes this example to a YM-37. Its single lower screw would fall near the edge of the black crossing. The obstruction makes that prediction difficult to test.',
    c347: 'This four-screw example also has two screws near the top. To tell these two patterns apart, we need a clearer view of the area near the cable.',
    std: 'The dealer’s second Standard example has a single screw near the top. The two lower screws fall on opposite sides of the axis through the dark patch and the cord entry.'
  };
  let active = 'off', points = [], pointer;
  const closeView = scene.getAttribute('viewBox');
  const context = '1150 838 1330 1092';
  const size = () => scene.viewBox.baseVal.width / 380;
  function ring(group, x, y, color, radius) {
    for (const [stroke, width] of [['#0c2427', 3], [color, 1.65]]) {
      const circle = document.createElementNS(scene.namespaceURI, 'circle');
      for (const [attr, value] of Object.entries({cx:x, cy:y, r:radius*size(), stroke, 'stroke-width':width*size(), fill:'none'})) {
        circle.setAttribute(attr, value);
      }
      byId(group).append(circle);
    }
  }
  function draw() {
    for (const layer of ['marks', 'overlay', 'cursor']) byId(layer).replaceChildren();
    const current = refs.find(model => model.key === active);
    if (current) {
      for (const [x,y] of Object.values(current.predicted)) ring('overlay', x, y, '#fff585', 7.5);
    }
    for (const [x,y] of points) ring('marks', x, y, '#9afeff', 4.4);
    if (pointer) ring('cursor', ...pointer, '#fff', 10.5);
    byId('back').disabled = byId('clear').disabled = !points.length;
    byId('points').textContent = points.length ? 'Photo points · '+points.map(p => '('+p.join(', ')+')').join(' ') : '';
    byId('zoom').textContent = size() > 1 ? 'Show close view' : 'Show more context';
  }
  function choose(key) {
    const current = refs.find(model => model.key === key);
    active = key;
    for (const b of byId('choices').querySelectorAll('button')) {
      b.setAttribute('aria-pressed', b.dataset.id === active ? 'true' : 'false');
    }
    byId('name').textContent = current ? current.title : original.title;
    byId('observation').textContent = current ? notes[active] : original.text;
    byId('listing').hidden = !current;
    if (current) byId('specimen').href = current.source;
    draw();
  }
  for (const b of byId('choices').querySelectorAll('button')) b.addEventListener('click', () => choose(b.dataset.id));
  byId('back').onclick = () => {points.pop(); draw()};
  byId('clear').onclick = () => {points=[]; pointer=undefined; draw()};
  byId('zoom').onclick = () => {
    scene.setAttribute('viewBox', size()>1 ? closeView : context);
    byId('zoom').setAttribute('aria-pressed', String(size()>1));
    pointer=undefined;
    draw();
  };
  scene.addEventListener('click', e => {
    const pt = new DOMPoint(e.clientX,e.clientY).matrixTransform(scene.getScreenCTM().inverse());
    pointer=undefined;
    points.push([Math.round(pt.x),Math.round(pt.y)]);
    draw();
  });
  scene.addEventListener('keydown', e => {
    const moves = {ArrowUp:[0,-1], ArrowDown:[0,1], ArrowLeft:[-1,0], ArrowRight:[1,0]};
    if (e.key === 'Escape') {pointer=undefined; draw(); return}
    if (!Object.hasOwn(moves, e.key) && e.key !== 'Enter' && e.key !== ' ') return;
    e.preventDefault();
    const v = scene.viewBox.baseVal;
    if (!pointer) pointer = [Math.round(v.x+v.width/2), Math.round(v.y+v.height/2)];
    const delta = moves[e.key];
    if (delta) {
      const step = e.shiftKey ? 12 : 1;
      pointer=pointer.map((x,i)=>Math.max(i?v.y:v.x,Math.min(i?v.y+v.height:v.x+v.width,x+step*delta[i])));
    } else if (!e.repeat) {
      points.push(pointer.slice());
      pointer=undefined;
    }
    draw();
  });
  scene.addEventListener('blur', () => {pointer=undefined; draw()});
  scene.setAttribute('tabindex','0');
  scene.setAttribute('aria-describedby','instructions');
  // Keep the comparison buttons near the detail on a narrow screen.
  const narrow = window.matchMedia('(max-width: 52rem)');
  const inPlace = byId('choices').previousElementSibling;
  function placeButtons() {
    if (narrow.matches) scene.after(byId('choices'));
    else inPlace.after(byId('choices'));
  }
  placeButtons();
  narrow.addEventListener('change', placeButtons);
  for (const id of ['tools','instructions','choices']) byId(id).hidden=false;
  choose('off');
})();

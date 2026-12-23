'use strict';

// Shared controls for published photographs and the device-only sequence reader.
const byId = id => document.getElementById(id);
const pad = n => String(n).padStart(2, '0');
function clock(seconds) {
  return Math.floor(seconds / 60) + ':' + pad(Math.floor(seconds % 60));
}
function lens() {
  const box = byId('surface'), picture = byId('picture'), tool = byId('zoom');
  let ratio = 1, x = 0, y = 0, start;
  function position() {
    const w = box.clientWidth, h = box.clientHeight;
    const fit = Math.min(w / picture.naturalWidth, h / picture.naturalHeight);
    if (picture.naturalWidth && picture.naturalHeight && w && h) {
      const dx = Math.max(0, (picture.naturalWidth * fit * ratio - w) / 2);
      const dy = Math.max(0, (picture.naturalHeight * fit * ratio - h) / 2);
      x = Math.min(dx, Math.max(-dx, x));
      y = Math.min(dy, Math.max(-dy, y));
    }
    picture.style.transform = 'translate(' + x + 'px,' + y + 'px) scale(' + ratio + ')';
    box.classList.toggle('lock', ratio > 1);
    tool.textContent = ratio === 1 ? 'Zoom 2×' : ratio === 2 ? 'Zoom 4×' : 'Fit photo';
  }
  function reset() { ratio = 1; x = y = 0; position(); }
  function enlarge(px = 0, py = 0) {
    if (ratio === 4) return reset();
    ratio *= 2;
    x = 2 * (x - px);
    y = 2 * (y - py);
    position();
  }
  box.addEventListener('pointerdown', e => {
    if (!e.isPrimary || e.button !== 0) return;
    start = {id:e.pointerId, px:e.clientX, py:e.clientY, x, y, drag:false};
    box.setPointerCapture(e.pointerId);
  });
  box.addEventListener('pointermove', e => {
    if (!start || start.id !== e.pointerId) return;
    const a = e.clientX - start.px, b = e.clientY - start.py;
    if (Math.abs(a) + Math.abs(b) > 5) start.drag = true;
    if (ratio > 1 && start.drag) {
      x = start.x + a;
      y = start.y + b;
      position();
    }
  });
  box.addEventListener('pointerup', e => {
    if (!start || start.id !== e.pointerId) return;
    const r = box.getBoundingClientRect();
    if (!start.drag) enlarge(e.clientX - r.left - r.width / 2, e.clientY - r.top - r.height / 2);
    start = null;
  });
  box.addEventListener('pointercancel', () => { start = null; });
  box.addEventListener('keydown', e => {
    if ([' ', 'Enter'].includes(e.key)) { e.preventDefault(); enlarge(); }
  });
  document.addEventListener('keydown', e => { if (e.key === 'Escape') reset(); });
  tool.onclick = () => enlarge();
  picture.addEventListener('load', () => {
    picture.style.visibility = 'visible';
    byId('missing').hidden = true;
    position();
  });
  function error() {
    picture.style.visibility = 'hidden';
    byId('missing').hidden = false;
  }
  picture.addEventListener('error', error);
  if (picture.getAttribute('src') && picture.complete && !picture.naturalWidth) error();
  window.addEventListener('resize', position);
  return {reset, position};
}
function csvExport(name, rows) {
  // Values are generated from known photo keys and numeric time or frame indices.
  const text = rows.map(row => row.map(s => '"' + String(s).replaceAll('"', '""') + '"').join(',')).join('\r\n');
  const href = URL.createObjectURL(new Blob([text+'\r\n'],{type:'text/csv;charset=utf-8'}));
  const a = document.createElement('a');
  a.href = href;
  a.download = name;
  document.body.append(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(href), 6000);
}
function chip(label, visit, remove) {
  const span = document.createElement('span');
  span.className = 'chip';
  const item = document.createElement('button'), del = document.createElement('button');
  item.textContent = label;
  item.onclick = visit;
  del.textContent = '×';
  del.setAttribute('aria-label', 'Remove ' + label);
  del.onclick = () => {
    const next = span.nextElementSibling || span.previousElementSibling;
    const index = next ? [...span.parentElement.children].indexOf(next) : -1;
    remove();
    const buttons = byId('flags').querySelectorAll('.chip button:last-child');
    (buttons[Math.min(buttons.length-1, index)] || byId('flag')).focus();
  };
  span.append(item,del);
  return span;
}
function stepKeys(callback) {
  document.addEventListener('keydown', e => {
    if (e.altKey || e.metaKey || e.ctrlKey || /INPUT|TEXTAREA|SELECT/.test(e.target.tagName)) return;
    if (['ArrowLeft','ArrowRight'].includes(e.key)) {
      e.preventDefault();
      callback(e.key === 'ArrowLeft' ? -1 : 1, e.shiftKey);
    } else if (e.key.toLowerCase() === 'f' && !e.repeat && !byId('flag').disabled) {
      e.preventDefault(); byId('flag').click();
    }
  });
}
function revealStage() {
  const screen = document.querySelector('.screen');
  if (screen.getBoundingClientRect().top < -40 || screen.getBoundingClientRect().top > innerHeight * 0.45) {
    screen.scrollIntoView({block:'start', behavior:'instant'});
  }
}

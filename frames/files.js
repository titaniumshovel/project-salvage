'use strict';

(() => {
  const glass = lens();
  const picture = byId('picture'), slider = byId('slider'), input = byId('number');
  let files = [], frame = 0, queue = 0, urls = [], flags = new Set(), unsaved = false;
  const collator = new Intl.Collator('en',{numeric:true, sensitivity:'base'});
  function release() {
    for (const url of urls) URL.revokeObjectURL(url);
    urls = [];
  }
  function flagState() {
    byId('flag').setAttribute('aria-pressed',String(flags.has(frame)));
    byId('flag').textContent = flags.has(frame) ? 'Flagged' : 'Flag frame';
  }
  function show(index) {
    if (!files.length || !Number.isInteger(index)) return;
    frame = Math.max(0,Math.min(files.length-1,index));
    const num = Math.min(innerWidth < 580 ? 5 : 7,files.length);
    const start = Math.max(0,Math.min(files.length-num,frame-Math.floor(num/2)));
    const strip = document.createDocumentFragment();
    const sources = [];
    picture.style.visibility = 'hidden';
    byId('missing').hidden = true;
    for (let n=start;n<start+num;n++) {
      const url = URL.createObjectURL(files[n]);
      sources.push(url);
      if (n === frame) picture.src = url;
      const b=document.createElement('button'),img=new Image(),t=document.createElement('span');
      img.alt = '';
      img.src = url;
      t.textContent = n;
      b.append(img,t);
      b.setAttribute('aria-label','Show frame ' + n);
      b.setAttribute('aria-current',String(n === frame));
      b.onclick=()=>{ show(n); byId('strip').querySelector('[aria-current=true]').focus({preventScroll:true}); };
      strip.append(b);
    }
    byId('strip').replaceChildren(strip);
    release();
    urls = sources;
    byId('file-name').textContent = files[frame].name;
    byId('ref').textContent = (frame+1) + ' of ' + files.length;
    byId('counter').textContent = slider.value = input.value = frame;
    document.querySelector('[data-step="-1"]').disabled = frame === 0;
    document.querySelector('[data-step="1"]').disabled = frame === files.length-1;
    flagState();
  }
  function redrawFlags() {
    byId('flags').replaceChildren(...[...flags].sort((a,b)=>a-b).map(n =>
      chip('Frame '+n,()=>{show(n);revealStage();},()=>{flags.delete(n);unsaved=!!flags.size;redrawFlags();})));
    byId('export').disabled = !flags.size;
    byId('saved').textContent = flags.size ? flags.size + ' flagged. Export before closing the sequence.' : 'Flags last until you leave or close the sequence.';
    flagState();
  }
  function start(e) {
    const chosen = Array.from(e.target.files);
    e.target.value = '';
    if (!chosen.length) return;
    files = chosen.filter(f => !f.name.startsWith('.') && /\.(jpe?g|png|webp)$/i.test(f.name))
        .sort((a,b) => collator.compare(a.name,b.name) || (a.webkitRelativePath||a.name).localeCompare(b.webkitRelativePath||b.name,'en'));
    if (!files.length) {
      byId('read').textContent='No supported images here. Select a folder with PNG, JPEG or WebP files.';
      return;
    }
    byId('pick').hidden = true;
    byId('work').hidden = false;
    slider.max = input.max = files.length-1;
    show(0);
    redrawFlags();
  }
  byId('images').onchange = byId('folder').onchange = start;
  byId('choose').onclick = () => byId('images').click();
  byId('directory').hidden = !('webkitdirectory' in byId('folder'));
  byId('directory').onclick = () => byId('folder').click();
  slider.oninput = e => {
    const n = Number(e.target.value);
    cancelAnimationFrame(queue);
    queue = requestAnimationFrame(()=>show(n));
  };
  byId('jump').onsubmit = e => { e.preventDefault();show(Number(input.value));input.blur();revealStage(); };
  for (const b of document.querySelectorAll('[data-step]')) b.onclick=()=>show(frame+Number(b.dataset.step));
  stepKeys((d,shift)=>show(frame+d*(shift?10:1)));
  byId('flag').onclick=()=>{
    if (!files.length) return;
    if (flags.has(frame)) flags.delete(frame);
    else flags.add(frame);
    unsaved = !!flags.size;
    redrawFlags();
  };
  byId('export').onclick=()=>{
    csvExport('image-flags.csv',[['index_zero_based','sequence_length'], ...[...flags].sort((a,b)=>a-b).map(n=>[n,files.length])]);
    unsaved = false;
  };
  byId('clear').onclick=()=>{
    if (unsaved && !window.confirm('Close without exporting the current flags?')) return;
    picture.removeAttribute('src');
    byId('strip').replaceChildren();
    release();
    files = [];
    flags.clear();
    unsaved = false;
    glass.reset();
    byId('file-name').textContent='';
    byId('work').hidden=true;
    byId('pick').hidden=false;
    byId('read').textContent='Sequence closed. Select images for a new review.';
    byId('choose').focus();
  };
  window.addEventListener('beforeunload',e=>{if(unsaved){e.preventDefault();e.returnValue='';}});
  document.documentElement.classList.add('enhanced');
})();

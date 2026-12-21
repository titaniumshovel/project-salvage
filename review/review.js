'use strict';
// The SVGs sit over the original NOAA images. Every coordinate is an image pixel.
// Reviewers' point selections live solely in this tab and never enter the URL.
const el = id => document.getElementById(id);
const S = 'http://www.w3.org/2000/svg';
function add(layer, type, attrs, text) {
  const item = document.createElementNS(S, type);
  for (const [k, v] of Object.entries(attrs)) item.setAttribute(k, v);
  if (text) item.textContent = text;
  layer.append(item);
}
function circle(svg, [cx,cy], r=7, type='') {
  add(svg, 'circle', {cx,cy,r,class:type});
}
function line(svg, [x1,y1], [x2,y2], cls='') {
  add(svg, 'line', {x1,y1,x2,y2,class:cls});
}
function label(svg,[x,y],text) {
  add(svg,'text',{x,y,'text-anchor':'middle'},text);
}
function select(id, action) {
  const group = el(id);
  for (const b of group.querySelectorAll('button')) {
    b.addEventListener('click', () => {
      for (const v of group.querySelectorAll('button')) v.setAttribute('aria-pressed',v===b?'true':'false');
      action(b.dataset.mode);
    });
  }
}
function axis(svg, a, c, p) {
  const dx = c[0]-a[0], dy = c[1]-a[1];
  const t = ((p[0]-a[0])*dx+(p[1]-a[1])*dy)/(dx*dx+dy*dy);
  const along = n => [a[0]+n*dx,a[1]+n*dy];
  const foot = along(t);
  line(svg,along(Math.min(-.14,t-.1)),along(Math.max(1.14,t+.1)));
  line(svg,p,foot,'dotted');
  circle(svg,p,10,'alt');
  return Math.hypot(p[0]-foot[0],p[1]-foot[1]);
}
function initReel(data) {
  const svg = el('reel-layer'), entry = el('pick'), result = el('readout');
  const points = [], cursor = [300,169];
  const prompts = ['Mark the left hub center.', 'Mark the right hub center.', 'Mark the point to test.'];
  let mode='plain', keyboard=false;
  function draw() {
    svg.replaceChildren();
    const own = mode==='own';
    el('own').hidden = !own;
    entry.hidden = !own;
    if (mode==='plain') {
      result.textContent='Try your own marks before looking at the two AI overlays.';
    } else if (own) {
      el('undo').disabled = el('reset').disabled = points.length===0;
      points.slice(0,2).forEach(p=>circle(svg,p));
      if (points.length===3) {
        const d=axis(svg,...points);
        result.textContent='Your point is '+d.toFixed(1)+' px from the line. Marks in order (x, y) '+
           points.map(p=>'('+p.join(', ')+')').join(' · ')+'.';
        entry.setAttribute('aria-label','Your three points are marked. Use Undo or Start over to change them.');
        return;
      }
      if (points.length===2) line(svg,...points);
      entry.setAttribute('aria-label',prompts[points.length]);
      result.textContent=prompts[points.length] + (keyboard?' Cursor ('+cursor.join(', ')+').':'');
      if (keyboard) {
        const [x,y]=cursor;
        line(svg,[x-10,y],[x+10,y],'cursor');
        line(svg,[x,y-10],[x,y+10],'cursor');
      }
    } else {
      const rows=data.axes[mode==='first'?0:1];
      const [a,b,c]=rows.hubs;
      const d=axis(svg,a,c,data.point_tested);
      for (const p of [a,b,c]) circle(svg,p);
      label(svg,[505,146],'Spot');
      label(svg,[330,265],'Hub line');
      result.textContent='The bright spot is '+d.toFixed(1)+' px off the hub line. The middle mark is '+
        rows.middle_miss_px.toFixed(1)+' px off. The dashed line shows the shortest gap.';
    }
  }
  function mark(p) {
    if (points.length>=3) return;
    if (points.length===1 && Math.hypot(p[0]-points[0][0],p[1]-points[0][1])<1) {
      result.textContent='Choose a different point for the other end of the reel.';
      return;
    }
    points.push([...p]);
    draw();
  }
  function bound(n, i) {return Math.min([599,337][i],Math.max(0,Math.round(n)));}
  entry.addEventListener('click',e=>{
    if (e.detail===0) return mark(cursor);
    const r=entry.getBoundingClientRect();
    keyboard=false;
    cursor[0]=bound((e.clientX-r.left)*600/r.width,0);
    cursor[1]=bound((e.clientY-r.top)*338/r.height,1);
    mark(cursor);
  });
  entry.addEventListener('focus',()=>{if (entry.matches(':focus-visible')) {keyboard=true; draw();}});
  entry.addEventListener('keydown',e=>{
    const delta={ArrowUp:[0,-1],ArrowDown:[0,1],ArrowLeft:[-1,0],ArrowRight:[1,0]}[e.key];
    if (!delta || points.length===3) return;
    e.preventDefault();
    keyboard=true;
    for (let i=0;i<2;i++) cursor[i]=bound(cursor[i]+delta[i]*(e.shiftKey?10:1),i);
    draw();
  });
  el('reset').onclick=()=>{points.length=0; keyboard=false; draw(); entry.focus({preventScroll:true});};
  el('undo').onclick=()=>{points.pop(); draw(); entry.focus({preventScroll:true});};
  select('reel-tools',v=>{
    mode=v;
    draw();
    if (mode==='own') entry.focus({preventScroll:true});
  });
  draw();
}
function initSonar(data) {
  const svg=el('scan-layer'), k=el('depth-layer'), out=el('scan-reading');
  function draw(mode) {
    svg.replaceChildren(); k.replaceChildren();
    if (mode==='plain') {
      out.textContent='Both sonar views are unmarked. Use the controls to compare five sets of reference points on J.';
      return;
    }
    const row=data.side_scan[mode], point=row.winner.reel;
    row.marks.forEach(([x,y],i)=>{
      circle(svg,[x,y],7);
      line(svg,[x,y+7],[x,y+36]);
      label(svg,[x,y+53],['Stern','Hull','House'][i]);
    });
    circle(svg,point,11,'alt');
    label(svg,[point[0]+42,point[1]+6],'Reel?');
    data.multibeam_marks.first_review.forEach(([x,y],i)=>{
      const tx=x+[-33,-22,30][i], ty=y+[44,-36,-24][i];
      circle(k,[x,y],7);
      line(k,[x,y],[tx,ty]);
      label(k,[tx,ty+(i===0?15:-5)],['K1','K2','K3'][i]);
    });
    out.textContent='J · Predicted reel center ('+point.map(v=>v.toFixed(1)).join(', ')+') px from top left. '+
      'Fit error '+row.winner.rms.toFixed(1)+' px. K · The three reference marks stay fixed.';
  }
  select('scan-tools',draw);
  draw('first_review');
}
function initLength(data) {
  const slider=el('extra');
  function render() {
    const n=Number(slider.value);
    const [a,b]=data.original_bow_fixed[n].scores;
    el('extra-val').textContent=n+'%';
    slider.setAttribute('aria-valuetext',n+' percent extra hull length');
    for (const [id,v] of [['short',a],['long',b]]) {
      el(id).style.width=(v*100)+'%';
      el(id+'-value').textContent=v.toFixed(3);
    }
    const msg = Math.abs(a-b)<.005?'the scores are nearly tied.':(a>b?'55 ft':'65 ft')+' fits better.';
    el('score-reading').textContent='At '+n+'% extra hull length, '+msg;
  }
  slider.addEventListener('input',render);
  render();
}
async function start() {
  try {
    const response=await fetch('../analysis/photo-review.json');
    if (!response.ok) throw Error('Unavailable');
    const data=await response.json();
    initReel(data.reel);
    initSonar(data.sonar);
    initLength(data.length);
    document.documentElement.classList.add('enhanced');
  } catch {
    el('load-note').hidden=false;
  }
}
start();

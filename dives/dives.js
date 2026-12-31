'use strict';
const $=id=>document.getElementById(id);
const {checks,photos,marks}=JSON.parse($('data').textContent);
const kOf=i=>'K'+String(i).padStart(2,'0');
const center={x:49,y:34,z:3.55};
let chapter=-1,view=0;
const tabs=Array.from(document.querySelectorAll('[data-q]'));
const confine=(x,l,r)=>Math.min(r,Math.max(l,x));
function lens(){
  const a=$('photo'),b=$('loupe'),frame=b.parentNode;
  if(!frame.clientWidth || !a.clientWidth)return;
  const ratio=(a.naturalWidth/a.naturalHeight)||2160/1436;
  const z=center.z, w=100/z,h=w*ratio*frame.clientHeight/frame.clientWidth;
  const x=confine(center.x-w/2,0,100-w),y=confine(center.y-h/2,0,100-h);
  const style=$('locator').style;
  style.width=w+'%';style.height=h+'%';style.left=x+'%';style.top=y+'%';
  b.style.width=(z*100)+'%';b.style.left= -x*z+'%';b.style.top= -(y/h)*100+'%';
  $('amount').value=z;$('readout').textContent=Number(z.toFixed(2))+'×';
}
$('photo').onload=lens;
$('light').onchange=()=>{ $('loupe').classList.toggle('brighter',$('light').checked); };
$('pick').addEventListener('click',e=>{
  if(e.detail===0)return;
  const r=e.currentTarget.getBoundingClientRect();
  center.x=(e.clientX-r.left)/r.width*100;center.y=(e.clientY-r.top)/r.height*100;
  lens();
});
$('pick').onkeydown=e=>{
  const delta=e.shiftKey?6:1;
  if(e.key==='Home')return resetDetail();
  if(!['ArrowUp','ArrowDown','ArrowRight','ArrowLeft'].includes(e.key))return;
  e.preventDefault();
  center.x=confine(center.x+delta*((e.key==='ArrowRight')-(e.key==='ArrowLeft')),0,100);
  center.y=confine(center.y+delta*((e.key==='ArrowDown')-(e.key==='ArrowUp')),0,100);
  lens();
};
window.addEventListener('resize',lens);
$('amount').oninput=e=>{center.z=+e.target.value;lens()};
function resetDetail(){
  const [,x,y,z]=checks[chapter].images[view];
  Object.assign(center,{x,y,z});lens();
}
$('reset').onclick=()=>{resetDetail();$('light').checked=false;$('loupe').classList.remove('brighter');};
function show(i){
  view=i;
  const [k]=checks[chapter].images[i],info=photos[k];
  const src=info.src || 'photos/'+k+'.jpg';
  $('light').checked=false;
  $('loupe').classList.remove('brighter');
  $('photo').src=src;$('photo').alt=info.alt;
  $('loupe').src=src;$('full').href=src;
  $('caption').textContent=k+' · '+info.day;
  [...$('views').children].forEach((b,j)=>b.setAttribute('aria-pressed',String(i===j)));
  resetDetail();
}
function openCheck(i,go=false){
  if(i<0||i>=checks.length)return;
  const ck=checks[i];
  chapter=i;view=0;
  tabs.forEach((t,n)=>{if(n===i)t.setAttribute('aria-current','step');else t.removeAttribute('aria-current')});
  $('reveal').open=false;
  const link=$('film-links');
  link.replaceChildren();
  const times={openings:[34,'00:34'],stern:[150,'02:30'],overlap:[82,'01:22'],reel:[172,'02:52']};
  const match=times[ck.slug];
  link.hidden=!match && ck.slug!=='sill';
  if(ck.slug==='sill'){
    const a=document.createElement('a');
    a.href='../fieldwork/microphone.html';
    a.textContent='Compare three microphone screw layouts';
    link.append(a);
  }
  if(match){
    const a=document.createElement('a');
    a.href='https://www.youtube.com/watch?v=oQ1LG955zWY&t='+match[0]+'s';
    a.textContent='Watch at '+match[1];
    link.append(a);
    if(ck.slug==='overlap'){
      const pdf=document.createElement('a');
      pdf.href='https://nmssanctuaries.blob.core.windows.net/sanctuaries-prod/media/docs/2014-sbnms-maritime-heritage-activity.pdf#page=53';
      pdf.textContent='NOAA guide, page 53';
      link.append(pdf);
    }
  }
  $('views').replaceChildren(...ck.images.map(([k,x,y],j)=>{
    const b=document.createElement('button'),im=document.createElement('img'),l=document.createElement('span');
    im.src='photos/'+k+'.jpg';im.alt='';
    const detail=ck.images[j][4] || (ck.slug==='reel' && k==='K71' ? (y>65?'Low':'High') : '');
    l.textContent=detail ? k+' '+detail : k;
    b.append(im,l);b.title=l.textContent+' · '+photos[k].day;
    b.onclick=()=>show(j);return b;
  }));
  $('question').textContent=ck.title;
  for(const name of ['answer','seek'])$(name).textContent=ck[name];
  $('ask').textContent=ck.instruct;
  $('counter').textContent=(i+1)+' of '+checks.length;
  $('back').disabled=!i;
  $('forward').textContent=i<checks.length-1?'Next · '+checks[i+1].label+' →':'Compare the film ↓';
  show(0);
  document.dispatchEvent(new CustomEvent('reviewchange',{detail:i}));
  if(go)document.querySelector('.chapters').scrollIntoView({block:'start'});
}
function choose(i){
  if(i>=checks.length){location.hash='film';return}
  if(i<0)return;
  const slug=checks[i].slug;
  if(location.hash==='#'+slug)openCheck(i,true);
  else location.hash=slug;
}
function route(initial=false){
  const i=checks.findIndex(t=>t.slug===location.hash.slice(1));
  if(i>=0)openCheck(i,true);
  else if(initial)openCheck(0);
}
window.addEventListener('hashchange',()=>route());
$('back').onclick=()=>choose(chapter-1);
$('forward').onclick=()=>choose(chapter+1);
route(true);

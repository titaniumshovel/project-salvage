'use strict';
(()=>{
const $=s=>document.getElementById(s);
const {records:rows,scope,coast}=window.salvageAtlas;
const names={total:'Total loss',founder:'Foundering only',other:'Other vessel report',actual:'Actual loss',constructive:'Constructive loss',activity:'Other investigation'};
const log=new Map(rows.map(r=>[r.reference,r]));
let mode='flags',selected='R40618',zoom=1,view=[],center=[-2,0],units=17.2;
const clean=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const label=t=>t.name==='Multiple vessels'?'Multiple vessels':t.name;
const distance=t=>t.distance_nm.toFixed(2)+' nmi';
const time=t=>new Date(t.date+'T12:00:00Z').toLocaleDateString('en-US',{year:'numeric',month:'short',day:'numeric',timeZone:'UTC'});
const delta=t=>[t.east_nm,t.north_nm];
const xy=([e,n])=>[400+(e-center[0])*units,330-(n-center[1])*units];
const xystr=pos=>xy(pos).map(x=>x.toFixed(2)).join(',');
const cut=(v,lo,hi)=>Math.max(lo,Math.min(hi,v));
const same=(a,b)=>a.east_nm===b.east_nm&&a.north_nm===b.north_nm;
const groups=arr=>{const m=new Map();for(const q of arr){const k=delta(q).join('/');if(!m.has(k))m.set(k,[]);m.get(k).push(q)}return [...m.values()]};
const origin=()=>xy([0,0]);
let baseView='';
function drawBase(){
 const key=center+';'+zoom;if(baseView===key)return;
 baseView=key;
 const [x,y]=origin();
 let shapes='<rect width="800" height="660" fill="#e6f1f3"/>';
 let g='',step=zoom===1?5:zoom===2?2:1;
 for(let i=-50;i<=50;i+=step){const [xx,yy]=xy([i,i]);if(xx>=0&&xx<=800)g+='M'+xx+' 0v660';if(yy>=0&&yy<=660)g+='M0 '+yy+'h800'}
 shapes+='<path d="'+g+'" stroke="#cfdfe4" fill="none" stroke-width=".8"/>';
 let land='';
 for(const line of coast)land+='M'+line.map(xystr).join('L')+'Z';
 shapes+='<path d="'+land+'" class="land"/>';
 for(const m of [5,10,15]){
  const r=m*units;
  shapes+='<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="none" stroke="'+(m===15?'#7697a1':'#91aeb8')+'" stroke-width="'+(m===15?1.5:1)+'" '+(m===15?'':'stroke-dasharray="5 5"')+'/>';
  let pos=xy([m*.4472136,m*.89442719]);
  if(pos[0]>35&&pos[0]<761&&pos[1]>24&&pos[1]<636)shapes+='<text x="'+pos[0]+'" y="'+(pos[1]+4)+'" font-size="13" font-weight="600" text-anchor="middle" stroke="#e6f1f3" stroke-width="6" fill="#456574" paint-order="stroke">'+m+' nmi</text>';
 }
 if(zoom===1){
  const geography=[[-21.75,-6.8,'South Shore'],[-18.35,15.22,'Cape Ann'],[3.95,-17.78,'Cape Cod']];
  for(const [e,n,t]of geography){const [x,y]=xy([e,n]);shapes+='<text x="'+x+'" y="'+y+'" font-size="16" font-family="Georgia,serif" font-style="italic" fill="#5c614e" stroke-width="3" paint-order="stroke" stroke="#f3f1e5" text-anchor="middle">'+t+'</text>'}
  shapes+='<text x="165" y="614" text-anchor="middle" fill="#567683" letter-spacing="2.2" font-size="13">MASSACHUSETTS BAY</text>';
 }
 const L=zoom===1?5:zoom===2?2:zoom===4?1:.5, h=units*L;
 shapes+='<g fill="#214354"><text x="39" y="36" text-anchor="middle" font-size="16" font-weight="700">N</text><path d="M39 43l8 28-8-6-8 6Z"/></g>'+
 '<g transform="translate('+(775-h)+' 626)" stroke="#264a5a" fill="none" stroke-width="2.1"><path d="M0-8v8h'+h+'v-8m'+(-h/2)+' 8v-5"/><text x="'+h/2+'" y="-14" text-anchor="middle" font-size="14" font-weight="640" fill="#214354" stroke="none">'+L+' nmi</text></g>';
 $('base').innerHTML=shapes;
}
function marker(r,many,pick){
 const [x,y]=xy(delta(r)),type=r.code;
 const c=r.flag?(r.file==='vessel'?'#99411b':'#006e70'):'#657f8e';
 const fill=['founder','constructive'].includes(type)?'#fff':c;
 const s=r.flag?7.3:4.1,ring=pick?'<circle r="14" fill="none" stroke="#17364a" stroke-width="2.4"/><circle r="11" fill="none" stroke="#fff" stroke-width="2"/>':'';
 let shape=r.file==='vessel'?'<circle r="'+s+'"':'<rect x="'+(-s*.88)+'" y="'+(-s*.88)+'" width="'+(1.76*s)+'" height="'+(1.76*s)+'" rx="1" transform="rotate(45)"';
 shape+=' class="shape" fill="'+fill+'" stroke="'+(fill==='#fff'?c:'#fff')+'" stroke-width="'+(fill==='#fff'?2.9:1.5)+'"/>';
 let tooltip=many.map(t=>label(t)+' · '+time(t)+' · '+names[t.code]).join('\n');
 return '<g class="spot" transform="translate('+x+' '+y+')" data-ref="'+r.reference+'" role="img" aria-label="'+clean(tooltip)+'"><title>'+clean(tooltip)+'</title><circle r="10" fill="transparent"/>'+ring+shape+(many.length>1?'<circle cx="8" cy="-8" r="7" fill="#1b4055"/><text x="8" y="-4.2" fill="white" font-size="10.5" text-anchor="middle">'+many.length+'</text>':'')+'</g>';
}
function plot(){
 const active=log.get(selected);
 units=17.2*zoom;
 if(zoom===1||!active)center=[-2,0];else center=delta(active);
 drawBase();
 const [x,y]=origin(),pins=groups(view);
 pins.sort((a,b)=>Math.max(...a.map(r=>r.reference===selected?2:r.flag))-Math.max(...b.map(r=>r.reference===selected?2:r.flag)));
 let labelBox='';
 $('dots').innerHTML=pins.map(g=>{
  let a=g.find(t=>t.reference===selected)||g.find(t=>t.flag)||g[0];return marker(a,g,a.reference===selected)
 }).join('');
 const cross='<g transform="translate('+x+' '+y+')" stroke="#122f46" fill="none"><circle r="9.2" stroke-width="1.5" fill="white"/><path d="M-13 0h26M0-13v26" stroke-width="3"/></g>';
 let title='';
 if(active){
  const [px,py]=xy(delta(active));
  let txt=(active.case==='MC87002094'&&view.some(t=>t.reference!==selected&&same(t,active)))?'Mary A & Mary P':label(active);
  if(txt.length>29)txt=txt.slice(0,28)+'…';
  const w=Math.max(116,Math.min(309,9.8*txt.length+28));
  const occ=pins.map(g=>xy(delta(g[0]))).concat([[x,y],[x+45,y],[39,52],[690,32],[751,32],[727,632]]);
  const options=[[px-w/2,py-61],[px-w/2,py+25],[px-w-24,py-18],[px+24,py-18],[px-w+12,py-63],[px-w+12,py+27],[px-12,py-63],[px-12,py+27]];
  const [left,top]=options.map(([l,t],i)=>{
   l=cut(l,6,794-w);t=cut(t,6,618);
   return [l,t,occ.filter(([a,b])=>a>=l-14&&a<=l+w+14&&b>=t-14&&b<=t+50).length*100+i];
  }).sort((a,b)=>a[2]-b[2])[0];
  const ax=cut(px,left,left+w),ay=cut(py,top,top+36),len=Math.hypot(ax-px,ay-py)||1,tailX=px+(ax-px)*14/len,tailY=py+(ay-py)*14/len;
  labelBox='<g><path d="M'+tailX+' '+tailY+'L'+ax+' '+ay+'" fill="none" stroke-width="1.7" stroke="#16364b"/><rect x="'+left+'" y="'+top+'" rx="6" width="'+w+'" height="36" fill="#16364b"/><text text-anchor="middle" font-size="15.5" font-weight="600" fill="white" x="'+(left+w/2)+'" y="'+(top+23.5)+'">'+clean(txt)+'</text></g>';
 }
 if(zoom===1&&(!active||active.distance_nm>4))title='<text x="'+(x+18)+'" y="'+(y+5)+'" class="marktext">Trawler</text>';
 $('anno').innerHTML=cross+title+labelBox;
 $('plus').disabled=zoom>=8||!active;$('minus').disabled=zoom<=1;$('fit').disabled=zoom===1;
}
function detail(){
 const t=log.get(selected);
 if(!t){$('detail').innerHTML='<h2>No matching reports</h2><p>Try a shorter name or reset the filters to see all flagged records.</p>';return}
 const co=t.coincident_refs.split(' ').filter(v=>v!==t.reference).map(v=>log.get(v));
 const vessel=t.file==='vessel';
 const stat=vessel?t.material+' · '+(t.fishing?'Fishing':'Other service')+' · '+names[t.code]:names[t.code]+' · '+(t.fishing?'Fishing participant':'No fishing code');
 const field=vessel?'Condition '+t.source_condition+' · '+t.description:t.description;
 $('detail').innerHTML='<div class="eyebrow">'+(vessel?'Vessel row':'Investigation')+' &nbsp; / &nbsp; '+clean(t.reference.slice(1))+'</div><h2>'+clean(label(t))+'</h2>'+
 '<p class="meta">'+time(t)+' &nbsp;·&nbsp; '+distance(t)+' from reference</p>'+
 '<p><strong>'+clean(stat)+'</strong></p><p>'+clean(t.review)+'</p>'+
 (co.length?'<div class="twin"><span class="ref">At this position</span>'+co.map(a=>'<button type="button" data-show="'+a.reference+'">'+clean(label(a))+' →</button>').join('')+'</div>':'')+
 '<details><summary>Source details</summary><p>'+clean(t.source_locator)+'<br>Case '+clean(t.case)+(t.number?' · '+clean(t.number):'')+'<br>'+clean(field)+'</p><p>'+clean(t.participants)+'</p>'+
 '<p><a target="_blank" rel="noopener noreferrer" href="'+clean(vessel?scope.sources.na80:scope.sources.iirSearch)+'">'+(vessel?'Coast Guard archive':'Find this activity')+' ↗</a>'+
 (t.case==='MC87002094'?' &nbsp; <a href="'+clean(scope.sources.maryAT)+'" target="_blank" rel="noopener noreferrer">Rescue account ↗</a>':'')+'</p></details>';
}
function pick(ref,scroll){
 if(!log.has(ref))return;
 if(!view.some(q=>q.reference===ref)){setMode('all',true);$('query').value='';apply(ref);return}
 selected=ref;
 for(const el of $('list').querySelectorAll('[data-ref]'))el.setAttribute('aria-pressed',String(el.dataset.ref===ref));
 detail();plot();
 const found=$('list').querySelector('[aria-pressed=true]');
 if(scroll&&found){let a=found.getBoundingClientRect(),p=$('list').getBoundingClientRect();if(a.top<p.top||a.bottom>p.bottom)$('list').scrollTop+=a.top-p.top-p.height/3}
}
function apply(ref){
 const search=$('query').value.toLowerCase().trim(),file=$('source').value;
 view=rows.filter(r=>{
  if(mode==='flags'&&!r.flag)return false;
  if(mode==='steel'&&!(r.file==='vessel'&&r.fishing&&r.material==='Steel'))return false;
  if(file!=='all'&&r.file!==file)return false;
  return !search||[r.reference,r.name,r.number,r.date,r.case,r.participants,r.description,r.material,names[r.code]].join(' ').toLowerCase().includes(search);
 });
 zoom=1;
 const n=groups(view).length;
 $('count').textContent=view.length+' '+(view.length===1?'record':'records')+' · '+n+' '+(n===1?'position':'positions');
 $('csv').disabled=!view.length;
 $('list').innerHTML=view.map(r=>'<button type="button" class="item" data-ref="'+r.reference+'" aria-pressed="false"><i class="symbol '+r.code+'"></i><span><b>'+clean(label(r))+'</b><small>'+r.date.slice(0,4)+' · '+names[r.code]+' · '+(r.file==='vessel'?clean(r.material):'Activity '+r.reference.slice(1))+'</small></span><span class="range">'+distance(r)+'</span></button>').join('')||'<p class="no">No records meet all the filters.</p>';
 $('list').scrollTop=0;
 if(view.length)pick(view.some(r=>r.reference===ref)?ref:view[0].reference,true);
 else{selected='';detail();plot()}
}
function setMode(m,quiet=false){
 mode=m;
 for(let btn of document.querySelectorAll('[data-mode]'))btn.setAttribute('aria-pressed',String(btn.dataset.mode===m));
 $('source').value=m==='steel'?'vessel':'all';
 $('source').disabled=m==='steel';if(!quiet)apply(m==='flags'?'R40618':'');
}
for(const btn of document.querySelectorAll('[data-mode]'))btn.addEventListener('click',()=>setMode(btn.dataset.mode));
$('source').addEventListener('change',()=>apply());
$('query').addEventListener('input',()=>apply());
$('reset').addEventListener('click',()=>{$('query').value='';setMode('flags')});
$('list').addEventListener('click',e=>{const b=e.target.closest('button[data-ref]');if(b)pick(b.dataset.ref,false)});
$('dots').addEventListener('click',e=>{
 const b=e.target.closest('[data-ref]');if(!b)return;
 const t=log.get(b.dataset.ref),near=view.filter(r=>same(t,r));
 const index=near.findIndex(z=>z.reference===selected);
 pick(near[(index+1)%near.length].reference,true)
});
$('detail').addEventListener('click',e=>{const b=e.target.closest('button[data-show]');if(b)pick(b.dataset.show,true)});
for(const [id,f]of [['plus',2],['minus',.5],['fit',0]])$(id).addEventListener('click',()=>{zoom=cut(zoom*f,1,8);plot()});
$('csv').addEventListener('click',()=>{
 const field=v=>'"'+String(typeof v==='string'&&/^[\s]*[+\-=@]/.test(v)?"'"+v:v).replace(/"/g,'""')+'"';
 const hdr=Object.keys(rows[0]);
 const text=[hdr,...view.map(r=>hdr.map(k=>r[k]))].map(r=>r.map(field).join(',')).join('\r\n');
 const url=URL.createObjectURL(new Blob(['\uFEFF'+text+'\r\n'],{type:'text/csv;charset=utf-8'}));
 const a=document.createElement('a');a.download='Stellwagen-'+mode+'-'+view.length+'.csv';a.href=url;document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),5000)
});
apply('R40618');
})();

"use strict";

// Components are scored against the observations alone. No names or dates enter the calculation.
const WEIGHTS = {base:[40,35,25], rig:[55,25,20], length:[25,50,25]};
const GEAR = {stern:1, trawl:0.65, side:0.35, other:0.15, missing:null};
const LABEL = {
  stern:"Stern or western rig", trawl:"Trawler, rig unspecified", side:"Side-trawl code",
  other:"Another use", missing:"Unknown layout"
};
const HISTORY = {
  later:"A later boarding", elsewhere:"A loss elsewhere", known:"A different, named wreck",
  uncertain:"Final position uncertain", open:"A gap in the record"
};

function compare(row, center, profile, extra) {
  const [gear, length, registered, breadth] = row;
  const distance = Math.max(length - center, center - length - (registered ? extra : 0), 0);
  const components = [
    GEAR[gear],
    length === null ? null : Math.min(registered ? 0.8 : 1, Math.max(0, 1 - Math.max(0, distance - 3) / 15)),
    breadth === null ? null : Math.max(0,Math.min(1, (breadth - 14) / 4, (32 - breadth) / 10))
  ];
  const weights = WEIGHTS[profile];
  const parts = components.map((x,i)=> x === null ? null : x * weights[i]);
  const total = parts.reduce((sum,x)=>sum+(x ?? 0),0);
  const gap = parts.reduce((sum,x,i)=>sum+(x === null ? weights[i] : 0),0);
  return {parts, weights, total, gap, upper:total + gap};
}

function summarize(scores) {
  const full = scores.filter(s=>s.total === 100).length;
  const pending = scores.filter(s=>s.total < 100 && s.upper === 100).length;
  return {full, pending, rest:scores.length - full - pending, high:scores.filter(s=>s.total >= 90).length};
}

function init(data) {
  const byId = id=>document.getElementById(id);
  const write = (id,txt)=>{ byId(id).textContent = txt; };
  const make = (type,txt,cl)=>{
    const node = document.createElement(type);
    if (txt !== undefined) node.textContent = txt;
    if (cl) node.className = cl;
    return node;
  };
  const format = value=> String(Math.min(value < 100 ? 99.9 : 100, Math.round(value * 10) / 10));
  const code = entry=>entry.number || "yard-1979";
  const el = byId("settings").elements;
  const entries = data.examples;
  const roster = byId("choices");
  const select = byId("chooser");
  const params = new URLSearchParams(location.search);
  const preferred = entries.find(v=>code(v) === params.get("boat"));
  let pinned = Boolean(preferred);
  let selected = preferred, scores, stats, center, profile, extra;
  if (params.get("feet") === "55") el.target.value = "55";
  if (["rig","length"].includes(params.get("weights"))) el.profile.value = params.get("weights");
  if (params.get("extra") === "0") el.extra.checked = false;

  const marks = Array.from({length:data.cohort},(_,i)=>{
    const mark = document.createElementNS("http://www.w3.org/2000/svg","rect");
    mark.setAttribute("transform","translate(" + (i%25*10+5) + " " + (Math.floor(i/25)*10+5) + ")");
    byId("dots").append(mark);
    return mark;
  });

  function chart() {
    write("fits",stats.full);
    write("ninety",stats.high);
    write("unknown",stats.pending);
    write("others",stats.rest);
    write("scenario","At " + center + " feet");
    marks.forEach((node,i)=>{
      const full = i < stats.full;
      const possible = !full && i < stats.full + stats.pending;
      const size = full ? 7.5 : (possible ? 6.3 : 4.6);
      for (const attr of ["width","height"]) node.setAttribute(attr,size);
      for (const attr of ["x","y"]) node.setAttribute(attr,-size/2);
      node.setAttribute("rx",full ? 0.8 : size/2);
      node.setAttribute("fill",full ? "#d6fa8b" : (possible ? "none" : "#87a69c"));
      node.setAttribute("stroke",possible ? "#ffbd83" : "none");
      node.setAttribute("stroke-width","1.7");
    });
  }

  function choose(v) {
    selected = v;
    pinned = true;
    byId("refs").open = false;
    details();
  }

  function list() {
    const ordered = [...entries].sort((a,b)=>scores[b.row].total - scores[a.row].total || a.name.localeCompare(b.name,"en"));
    roster.replaceChildren();
    select.replaceChildren();
    ordered.forEach(v=>{
      const label = v.name + (v.row >= data.cohort ? " †" : "");
      const pts = format(scores[v.row].total);
      const button = make("button",undefined,"choice");
      button.type = "button";
      button.dataset.code = code(v);
      button.append(make("span",label),make("span",pts,"mono"));
      button.setAttribute("aria-label",label + ", " + pts + " points");
      button.addEventListener("click",()=>choose(v));
      roster.append(button);
      select.add(new Option(label + " · " + pts + " pts",code(v)));
    });
  }

  function details() {
    const v = selected;
    const s = scores[v.row];
    const [layout,length,registered,breadth] = data.sample[v.row];
    for (const btn of roster.children) {
      const on = btn.dataset.code === code(v);
      btn.setAttribute("aria-pressed",String(on));
      if (on && roster.clientHeight) {
        const offset = btn.getBoundingClientRect().top - roster.getBoundingClientRect().top;
        if (offset < 0 || offset + btn.offsetHeight > roster.clientHeight) roster.scrollTop += offset - 30;
      }
    }
    select.value = code(v);
    write("identity",(v.number ? "Official no. " + v.number : "Number unknown") + (v.row >= data.cohort ? " · Extra example †" : ""));
    write("boat",v.name);
    write("points",format(s.total));
    const descriptors = [
      [LABEL[layout],"Working arrangement"],
      [length + " ft",v.basis + (registered && extra ? " · up to +" + extra + " ft" : "")],
      [breadth === null ? "Unknown" : breadth + " ft","Hull breadth"]
    ];
    const measures = byId("measures");
    measures.replaceChildren();
    s.parts.forEach((value,i)=>{
      const [measure,desc] = descriptors[i];
      const row = make("div",undefined,"measure");
      const label = make("div");
      label.append(make("b",measure),make("small",desc));
      const bar = make("div",undefined,value === null ? "track unseen" : "track");
      bar.setAttribute("aria-hidden","true");
      const fill = make("span");
      fill.style.width = ((value ?? 0) * 100 / s.weights[i]) + "%";
      bar.append(fill);
      const amount = (value === null ? "?" : format(value)) + " / " + s.weights[i];
      row.append(label,bar,make("span",amount,"mono"));
      measures.append(row);
    });
    byId("gap").hidden = !s.gap;
    write("gap",s.gap ? "Up to " + format(s.upper) + " points if the missing evidence fully agrees. Stripes mark what we cannot score." : "");
    write("physical",v.fit);
    write("outcome",HISTORY[v.group]);
    write("story",v.history);
    byId("boarding").hidden = !v.boarding;
    write("boarding",v.boarding ? "USCG · " + v.boarding.day + " · Activity " + v.boarding.activity : "");
    write("psix",v.vesselId ? "Coast Guard PSIX vessel ID " + v.vesselId + ". Use this ID on the linked service pages to request the underlying records." : "The shipyard lists disagree. No vessel ID has been assigned here.");
    const links = byId("links");
    links.replaceChildren();
    for (const [label,url] of v.sources) {
      const li = make("li");
      const link = make("a",label);
      link.href = url;
      li.append(link);
      links.append(li);
    }
    const args = new URLSearchParams({boat:code(v),feet:center,weights:profile,extra});
    const url = "?" + args + "#example";
    byId("permalink").href = url;
    if (params.has("boat") && location.protocol !== "file:") history.replaceState(null,"",url);
    write("announce",center + " feet. " + stats.full + " full fits and " + stats.pending + " possible with missing data. " +
      stats.high + " of 475 score 90 or more. " + v.name + ", " + format(s.total) + " points. " + HISTORY[v.group] + ".");
  }

  function update() {
    center = Number(el.target.value);
    profile = el.profile.value;
    extra = el.extra.checked ? 12 : 0;
    if (!pinned) selected = entries.find(v=>v.number === (center === 65 ? "942391" : "588781"));
    scores = data.sample.map(row=>compare(row,center,profile,extra));
    stats = summarize(scores.slice(0,data.cohort));
    chart();
    list();
    details();
  }

  select.addEventListener("change",()=>choose(entries.find(v=>code(v) === select.value)));
  byId("settings").addEventListener("change",update);
  byId("settings").addEventListener("reset",event=>{
    event.preventDefault();
    el.target.value = "65";
    el.profile.value = "base";
    el.extra.checked = true;
    byId("refs").open = false;
    pinned = false;
    update();
  });
  byId("yard").addEventListener("click",()=>choose(entries.find(v=>!v.number)));
  for (const section of ["settings","panel","workspace"]) byId(section).hidden = false;
  update();
}

if (typeof document !== "undefined") init(HULL_DATA);

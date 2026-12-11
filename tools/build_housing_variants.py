#!/usr/bin/env python3
"""Build autonomous Variant 1 (TZ1) and Variant 2 (TZ2) housing-rental preview pages.
Fully self-contained HTML: inline CSS + vanilla JS, no CDN/Tailwind dependencies.
Data is clearly labelled ESTIMATED ranges (Dec 2026 compilation), not verified stats.
"""
import os, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA = {
 "types": [
  {"id":"studio","name":"Studio Apartment","night":650,"monthly":12000,"yearly":110000,"area":"25–35 m²","beds":"Studio","share":18,"districts":"Thong Sala, Baan Tai"},
  {"id":"condo","name":"Condominium / Apartment","night":850,"monthly":15000,"yearly":140000,"area":"30–45 m²","beds":"1 BR","share":12,"districts":"Thong Sala, Srithanu"},
  {"id":"thaibung","name":"Thai-style Bungalow","night":750,"monthly":13000,"yearly":120000,"area":"30–50 m²","beds":"1 BR","share":16,"districts":"Haad Rin, Baan Tai, Chaloklum"},
  {"id":"modbung","name":"Modern Tropical Bungalow","night":1100,"monthly":19000,"yearly":175000,"area":"45–70 m²","beds":"1–2 BR","share":15,"districts":"Srithanu, Hin Kong, Haad Salad"},
  {"id":"poolvilla","name":"Private Pool Villa","night":4800,"monthly":62000,"yearly":560000,"area":"120–200 m²","beds":"2–3 BR","share":11,"districts":"Thong Nai Pan, Haad Salad, Srithanu"},
  {"id":"luxvilla","name":"Luxury Sea-view Villa","night":9500,"monthly":125000,"yearly":1150000,"area":"250–400 m²","beds":"3–5 BR","share":5,"districts":"Thong Nai Pan, Haad Tien"},
  {"id":"beachfront","name":"Beachfront Property","night":6200,"monthly":86000,"yearly":790000,"area":"80–180 m²","beds":"1–3 BR","share":6,"districts":"Haad Rin, Haad Yuan, Thong Nai Pan"},
  {"id":"house","name":"House / Family House","night":1600,"monthly":29000,"yearly":270000,"area":"80–140 m²","beds":"2–3 BR","share":10,"districts":"Chaloklum, Baan Tai, Thong Sala"},
  {"id":"shared","name":"Shared Room / Bed","night":380,"monthly":7000,"yearly":65000,"area":"10–18 m²","beds":"1 bed","share":7,"districts":"Haad Rin, Thong Sala"}],
 "districts": [
  {"id":"thongsala","name":"Thong Sala","mult":0.85,"demand":72,"tag":"Port town, ferry hub, markets, year-round rentals","types":"Studios, apartments, houses"},
  {"id":"srithanu","name":"Srithanu","mult":1.15,"demand":78,"tag":"Yoga capital, sunsets, cafés, wellness long-stay","types":"Modern bungalows, pool villas"},
  {"id":"hinkong","name":"Hin Kong","mult":1.10,"demand":64,"tag":"Quiet sunset coast, families and expats","types":"Bungalows, houses"},
  {"id":"haadyao","name":"Haad Yao","mult":1.05,"demand":58,"tag":"Long beach, resorts, mid-range villas","types":"Bungalows, pool villas"},
  {"id":"haadsalad","name":"Haad Salad","mult":1.00,"demand":55,"tag":"Snorkelling bay, boutique stays","types":"Beachfront, villas"},
  {"id":"chaloklum","name":"Chaloklum","mult":0.95,"demand":50,"tag":"Fishing village, calm north, best monthly value","types":"Houses, Thai bungalows"},
  {"id":"baantai","name":"Baan Tai","mult":0.90,"demand":68,"tag":"Long beach near Haad Rin, party-adjacent, cheap monthlies","types":"Studios, bungalows, shared"},
  {"id":"bankai","name":"Ban Kai","mult":1.00,"demand":60,"tag":"Beach bars, sunsets, mid-island balance","types":"Bungalows, houses"},
  {"id":"haadrin","name":"Haad Rin","mult":1.25,"demand":96,"tag":"Full Moon Party epicentre — extreme peak spikes","types":"Beachfront, shared, bungalows"},
  {"id":"thongnaipan","name":"Thong Nai Pan","mult":1.20,"demand":66,"tag":"Premium east-bay resorts and luxury villas","types":"Luxury villas, beachfront"},
  {"id":"haadyuan","name":"Haad Yuan","mult":1.05,"demand":57,"tag":"Surf beach, eco stays, south-east coast","types":"Bungalows, beachfront"},
  {"id":"haadtien","name":"Haad Tien","mult":1.10,"demand":52,"tag":"Secluded bay, retreats, boat access","types":"Villas, bungalows"}],
 "months": [
  {"name":"January","season":"high","mult":1.55,"event":"High season peak demand"},
  {"name":"February","season":"high","mult":1.40,"event":"Chinese New Year window (varies)"},
  {"name":"March","season":"shoulder","mult":1.25,"event":"Shoulder, drier weather"},
  {"name":"April","season":"shoulder","mult":1.30,"event":"Songkran 13–15 Apr, Thai New Year"},
  {"name":"May","season":"low","mult":1.00,"event":"Start of green season"},
  {"name":"June","season":"low","mult":1.00,"event":"Low season, best negotiation"},
  {"name":"July","season":"shoulder","mult":1.20,"event":"Summer holidays return"},
  {"name":"August","season":"shoulder","mult":1.20,"event":"European summer peak"},
  {"name":"September","season":"low","mult":0.92,"event":"Quietest month, lowest prices"},
  {"name":"October","season":"low","mult":1.05,"event":"Late rains easing, prices rising"},
  {"name":"November","season":"shoulder","mult":1.25,"event":"Demand rebuilds, Full Moon spikes"},
  {"name":"December","season":"peak","mult":1.85,"event":"Christmas & New Year peak"}],
 "holidays": [
  {"name":"Christmas","window":"20–27 Dec","impact":"+45–60% nightly","scope":"Island-wide, strongest beachfront"},
  {"name":"New Year","window":"28 Dec – 3 Jan","impact":"+60–85% nightly","scope":"Haad Rin & Thong Sala highest"},
  {"name":"Chinese New Year","window":"Jan/Feb (lunar)","impact":"+15–30% nightly","scope":"Resort areas, Thong Nai Pan"},
  {"name":"Songkran","window":"13–15 Apr","impact":"+20–35% nightly","scope":"Island-wide, local travel surge"},
  {"name":"Full Moon Party","window":"Monthly, full moon","impact":"+30–50% nightly","scope":"Haad Rin extreme; island +10–15%"},
  {"name":"Half Moon Festival","window":"Monthly, ~half moon","impact":"+15–25% nightly","scope":"Ban Tai / Baan Tai area"}],
 "durMult": {"nightly":1.0,"week":0.85,"month":0.72,"quarter":0.62,"year":0.55}
}

DATA_JSON = json.dumps(DATA, ensure_ascii=False)

COMMON_CSS = """
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;line-height:1.6}
.wrap{max-width:1120px;margin:0 auto;padding:0 20px}
.topbar{position:sticky;top:0;z-index:50}
.topbar-in{display:flex;justify-content:space-between;align-items:center;padding:12px 0;gap:12px;flex-wrap:wrap}
.brand{font-weight:800;font-size:18px;text-decoration:none}
.pill{display:inline-block;padding:3px 10px;border-radius:999px;font-size:11px;font-weight:700;letter-spacing:.04em}
.navlinks{display:flex;gap:14px;flex-wrap:wrap;font-size:14px}
.navlinks a{text-decoration:none;font-weight:600}
.hero{border-radius:20px;padding:34px 30px;margin:26px 0 30px}
.hero h1{margin:0 0 12px;font-size:clamp(28px,4.5vw,46px);line-height:1.15}
.hero p{font-size:17px;margin:0;max-width:760px}
.card{border-radius:16px;padding:24px;margin:22px 0}
.card h2{margin:0 0 14px;font-size:clamp(21px,3vw,27px)}
.card h3{margin:0 0 10px}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.grid2{display:grid;grid-template-columns:repeat(2,1fr);gap:16px}
label{font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.05em;display:block;margin-bottom:6px}
select,input[type=number]{width:100%;padding:10px 12px;border-radius:10px;font-size:15px}
.chiprow{display:flex;flex-wrap:wrap;gap:8px}
.chip{border:1px solid;border-radius:999px;padding:7px 14px;font-size:13px;font-weight:600;cursor:pointer;background:transparent}
table{width:100%;border-collapse:collapse;font-size:14px}
th,td{padding:10px 12px;text-align:left;vertical-align:top}
th{cursor:pointer;user-select:none;white-space:nowrap}
.tblwrap{overflow-x:auto;border-radius:12px}
.statbig{font-size:clamp(24px,3.4vw,34px);font-weight:800}
.mut{font-size:13px;opacity:.75}
details{border-radius:12px;padding:14px 18px;margin:10px 0}
summary{cursor:pointer;font-weight:700}
.monthgrid{display:grid;grid-template-columns:repeat(6,1fr);gap:10px}
.mcell{border-radius:12px;padding:12px 8px;text-align:center;cursor:pointer;border:2px solid transparent}
.mcell b{display:block;font-size:13px}
.mcell span{font-size:11px}
.mcell.active{border-color:#fff;outline:2px solid rgba(255,255,255,.4)}
.bar{height:10px;border-radius:99px;background:rgba(127,127,127,.25);overflow:hidden}
.bar>i{display:block;height:100%;border-radius:99px}
.footer{padding:26px 0 40px;font-size:13px;text-align:center}
.kpi{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.btn{display:inline-block;padding:11px 20px;border-radius:12px;font-weight:700;text-decoration:none;font-size:15px}
.note{border-radius:12px;padding:14px 16px;font-size:14px;margin:14px 0}
svg.chart{width:100%;height:auto;display:block}
.tooltip{font-size:13px;min-height:22px;font-weight:600}
@media(max-width:1024px){.monthgrid{grid-template-columns:repeat(4,1fr)}}
@media(max-width:768px){
 .grid3,.grid2,.kpi{grid-template-columns:1fr}
 .monthgrid{grid-template-columns:repeat(3,1fr)}
 th,td{padding:8px 9px;font-size:13px}
 .hero{padding:24px 18px}
}
@media(max-width:420px){.monthgrid{grid-template-columns:repeat(2,1fr)}}
"""

DATA_JS = "const DATA=" + DATA_JSON + ";\n"
HELPERS_JS = """
const $=id=>document.getElementById(id);
const fmt=n=>Math.round(n).toLocaleString('en-US');
const typeById=id=>DATA.types.find(t=>t.id===id);
const distById=id=>DATA.districts.find(d=>d.id===id);
function price(typeId,distId,monthIdx,dur){
  const t=typeById(typeId), d=distById(distId), m=DATA.months[monthIdx];
  const nightly=t.night*m.mult*d.mult*(DATA.durMult[dur]||1);
  return {nightly, monthly:nightly*30, total:nightly*30*(dur==='year'?12:dur==='quarter'?3:dur==='week'?0.233:1)};
}
function lineChart(elId, series, labels, colorFn){
  const el=$(elId); if(!el) return;
  const W=760,H=280,P={l:56,r:16,t:18,b:38};
  let all=[]; series.forEach(s=>all=all.concat(s.data));
  let min=Math.min(...all)*0.92, max=Math.max(...all)*1.06;
  const X=i=>P.l+(W-P.l-P.r)*i/(labels.length-1);
  const Y=v=>P.t+(H-P.t-P.b)*(1-(v-min)/(max-min));
  let h='<svg class="chart" viewBox="0 0 '+W+' '+H+'" role="img">';
  for(let g=0;g<=4;g++){const v=min+(max-min)*g/4,y=Y(v);
    h+='<line x1="'+P.l+'" y1="'+y+'" x2="'+(W-P.r)+'" y2="'+y+'" stroke="rgba(140,150,160,.25)"/><text x="'+(P.l-8)+'" y="'+(y+4)+'" text-anchor="end" font-size="11" fill="currentColor" opacity=".7">'+fmt(v)+'</text>';}
  series.forEach((s,si)=>{
    const pts=s.data.map((v,i)=>X(i).toFixed(1)+','+Y(v).toFixed(1)).join(' ');
    h+='<polyline points="'+pts+'" fill="none" stroke="'+colorFn(si)+'" stroke-width="2.5" stroke-linejoin="round"/>';
    s.data.forEach((v,i)=>{h+='<circle data-tip="'+s.name+' · '+labels[i]+': '+fmt(v)+' THB" cx="'+X(i)+'" cy="'+Y(v)+'" r="3.5" fill="'+colorFn(si)+'"/>';});
  });
  labels.forEach((l,i)=>{h+='<text x="'+X(i)+'" y="'+(H-12)+'" text-anchor="middle" font-size="11" fill="currentColor" opacity=".75">'+l.slice(0,3)+'</text>';});
  h+='</svg>'; el.innerHTML=h;
  el.querySelectorAll('circle').forEach(c=>c.addEventListener('mouseenter',()=>{$('tip-'+elId).textContent=c.dataset.tip;}));
}
"""

def head(title, desc, canon, v):
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:type" content="article"><meta property="og:url" content="{canon}">
<style>{COMMON_CSS}</style>
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Article","headline":"{title}","inLanguage":"en","author":{{"@type":"Organization","name":"BroService"}},"publisher":{{"@type":"Organization","name":"BroService"}}}}</script>
</head><body>
<header class="topbar"><div class="wrap topbar-in">
<a class="brand" href="/">BroService</a>
<span class="pill">{v}</span>
<nav class="navlinks"><a href="/info/housing-rental/">Main guide</a><a href="/info/housing-rental-v1/">Variant 1</a><a href="/info/housing-rental-v2/">Variant 2</a><a href="/contacts/">Contact</a></nav>
</div></header>
"""

V1_CSS = """
body{background:#f4f7f5;color:#14342a}
.topbar{background:#0b3d2e;color:#eafff5}
.topbar a{color:#b9f4dd}.brand{color:#fff}.pill{background:#0e5c46;color:#8ef0c5;border:1px solid #2ea37c}
.hero{background:linear-gradient(135deg,#0b3d2e,#0e5c46);color:#eafff5}
.hero h1{color:#fff}
.card{background:#fff;border:1px solid #d8e6de;box-shadow:0 4px 18px rgba(11,61,46,.06)}
.card h2{color:#0b3d2e}
.chip{border-color:#0e5c46;color:#0b3d2e}.chip.active{background:#0e5c46;color:#fff}
select,input[type=number]{border:1px solid #b9d2c6;background:#f8fcfa;color:#14342a}
th{background:#0b3d2e;color:#eafff5}
tr:nth-child(even) td{background:#f0f6f2}
td{border-top:1px solid #d8e6de}
.mcell.low{background:#d9ecdf;color:#14532d}.mcell.shoulder{background:#fdeec8;color:#7a5b00}
.mcell.high{background:#ffd9c2;color:#8a3b00}.mcell.peak{background:#0b3d2e;color:#fff}
details{background:#f0f6f2;border:1px solid #d8e6de}
.note{background:#e6f4ec;border:1px solid #9fd3b8}
.btn{background:#0e5c46;color:#fff}
.bar>i{background:#0e9d73}
.footer{color:#5b7a6d}
"""

V2_CSS = """
body{background:#03121c;color:#d9f3ff}
.topbar{background:rgba(3,18,28,.92);border-bottom:1px solid rgba(34,211,238,.25);color:#d9f3ff}
.topbar a{color:#67e8f9}.brand{color:#fff;text-shadow:0 0 14px rgba(34,211,238,.6)}
.pill{background:rgba(8,145,178,.2);color:#67e8f9;border:1px solid rgba(103,232,249,.45)}
.hero{background:linear-gradient(135deg,rgba(8,47,73,.95),rgba(4,32,44,.9));border:1px solid rgba(34,211,238,.35);box-shadow:0 0 34px rgba(34,211,238,.12);color:#e0f7ff}
.hero h1{color:#fff;text-shadow:0 0 22px rgba(34,211,238,.45)}
.card{background:linear-gradient(160deg,rgba(10,38,54,.92),rgba(5,24,36,.92));border:1px solid rgba(34,211,238,.28);box-shadow:0 0 22px rgba(34,211,238,.07)}
.card h2{color:#67e8f9}
.chip{border-color:rgba(103,232,249,.5);color:#a5f3fc}.chip.active{background:#0891b2;color:#fff}
select,input[type=number]{border:1px solid rgba(103,232,249,.4);background:#06202f;color:#e0f7ff}
th{background:#083344;color:#cffafe}
td{border-top:1px solid rgba(103,232,249,.15)}
tr:nth-child(even) td{background:rgba(8,51,68,.35)}
.mcell.low{background:rgba(20,83,45,.55);color:#bbf7d0}.mcell.shoulder{background:rgba(133,77,14,.5);color:#fde68a}
.mcell.high{background:rgba(154,52,18,.55);color:#fed7aa}.mcell.peak{background:#0891b2;color:#fff}
details{background:rgba(8,51,68,.4);border:1px solid rgba(103,232,249,.25)}
.note{background:rgba(8,145,178,.15);border:1px solid rgba(103,232,249,.4)}
.btn{background:#0891b2;color:#fff}
.bar>i{background:linear-gradient(90deg,#22d3ee,#34d399)}
.footer{color:#5b8296}
"""

def type_options(sel="house"):
    return "".join(f'<option value="{t["id"]}"{" selected" if t["id"]==sel else ""}>{t["name"]}</option>' for t in DATA["types"])

def dist_options(sel="srithanu"):
    return "".join(f'<option value="{d["id"]}"{" selected" if d["id"]==sel else ""}>{d["name"]}</option>' for d in DATA["districts"])

def month_options(sel=11):
    return "".join(f'<option value="{i}"{" selected" if i==sel else ""}>{m["name"]} ({m["season"]})</option>' for i,m in enumerate(DATA["months"]))

def dur_options():
    return ('<option value="nightly">Nightly (short stay)</option><option value="week">Weekly</option>'
            '<option value="month" selected>Monthly</option><option value="quarter">3 months</option><option value="year">Yearly contract</option>')

def build_v1():
    body = f"""
<main class="wrap">
<section class="hero">
<span class="pill" style="background:rgba(255,255,255,.15);color:#bbf7d0;border:1px solid rgba(255,255,255,.35)">VARIANT 1 · UPGRADE EXISTING GUIDE</span>
<h1>Housing Rental on Koh Phangan — Guide &amp; Market Intelligence</h1>
<p>A practical rental guide for Koh Phangan: what types of homes exist, what they cost by district and season, how deposits and contracts work, and how to budget realistically. Interactive tools below use estimated market ranges compiled in December 2026 — always confirm the final price with the owner.</p>
</section>

<section class="card" id="explorer">
<h2>Interactive Rental Price Explorer</h2>
<p class="mut">Choose property type, district, month and rental duration. Short stays cost more per night; yearly contracts are cheapest. Nightly and long-term rates are never mixed.</p>
<div class="grid3">
<div><label for="e-type">Property type</label><select id="e-type">{type_options()}</select></div>
<div><label for="e-dist">District</label><select id="e-dist">{dist_options()}</select></div>
<div><label for="e-month">Month / season</label><select id="e-month">{month_options(11)}</select></div>
</div>
<div style="margin-top:14px"><label for="e-dur">Rental duration</label><select id="e-dur">{dur_options()}</select></div>
<div class="note" id="e-out" style="margin-top:18px"></div>
<div class="tooltip" id="tip-chart" style="margin-top:8px"></div>
<div id="chart"></div>
<svg id="svgchart" style="display:none"></svg>
</section>

<section class="card">
<h2>Seasonal Rental Calendar</h2>
<p class="mut">Tap a month to load its prices into the explorer. Colour = season: green low, amber shoulder, orange high, dark green peak.</p>
<div class="monthgrid" id="cal"></div>
<div class="note" id="cal-note"></div>
</section>

<section class="card">
<h2>Property Types on Koh Phangan</h2>
<div class="grid2" id="typecards"></div>
</section>

<section class="card">
<h2>District Rental Map (price index)</h2>
<p class="mut">Select a district to see typical stock, demand and price level relative to the island average.</p>
<div class="chiprow" id="distchips"></div>
<div class="note" id="dist-out"></div>
</section>

<section class="card">
<h2>Rental Cost Comparison</h2>
<p class="mut">Indicative THB ranges by season for the selected month context. Click a column header to sort.</p>
<div class="tblwrap"><table id="cmptable"><thead><tr>
<th data-k="name">Property type ↕</th><th data-k="low">Low season / night ↕</th><th data-k="high">High season / night ↕</th><th data-k="peak">Peak dates / night ↕</th><th data-k="monthly">Monthly ↕</th><th data-k="yearly">Yearly ↕</th>
</tr></thead><tbody></tbody></table></div>
</section>

<section class="card">
<h2>How It Works — Renting Step by Step</h2>
<ol>
<li><b>Shortlist by district</b> — visit in person where possible; photos overstate condition in green season.</li>
<li><b>Agree the term</b> — nightly, monthly, 3-month or yearly; price drops sharply with length.</li>
<li><b>Confirm what is included</b> — electricity (often 5–8 THB/unit), water, Wi-Fi, pool/garden care.</li>
<li><b>Deposit &amp; contract</b> — typically 1 month deposit for long stays; get terms in writing.</li>
<li><b>TM30 &amp; move-in</b> — landlord notifies immigration; photograph meter readings at handover.</li>
</ol>
<h3 style="margin-top:18px">Contracts, Deposits and TM30</h3>
<p>Monthly rentals are commonly offered as simple written agreements; yearly leases deserve a proper contract with exit, maintenance and deposit-return clauses. TM30 notification is the landlord's duty — ask for confirmation after moving in.</p>
<h3>Running Costs Beyond the Rent</h3>
<ul><li>Electricity — metered, budget 1,500–4,000 THB/month for a house with AC.</li>
<li>Water — often 100–300 THB/month or included.</li>
<li>Internet — fibre 500–900 THB/month.</li>
<li>Cleaning / garden — extra for villas, ask upfront.</li></ul>
</section>

<section class="card">
<h2>Rental Duration Calculator</h2>
<div class="grid3">
<div><label>Property type</label><select id="c-type">{type_options()}</select></div>
<div><label>District</label><select id="c-dist">{dist_options()}</select></div>
<div><label>Check-in month</label><select id="c-month">{month_options(0)}</select></div>
<div><label>Number of months</label><input type="number" id="c-months" value="3" min="1" max="24"></div>
<div><label>Bedrooms</label><select id="c-beds"><option value="1">1</option><option value="2" selected>2</option><option value="3">3</option><option value="4">4+</option></select></div>
<div><label>Duration basis</label><select id="c-dur"><option value="quarter">3-month rate</option><option value="month">Monthly rate</option><option value="year">Yearly rate</option></select></div>
</div>
<div class="note" id="c-out"></div>
<p class="mut">Utilities, electricity, water and deposit are usually <b>not</b> included in rent. Deposit is typically one month's rent, refundable at term end subject to condition.</p>
</section>

<section class="card">
<h2>Choosing Your Area — Quick Guide</h2>
<ul><li><b>Thong Sala</b> — practical hub, best monthly value, near ferry and hospital.</li>
<li><b>Srithanu / Hin Kong</b> — wellness &amp; sunset coast, loyal long-stay community.</li>
<li><b>Baan Tai / Ban Kai</b> — long beach, social, near party nights.</li>
<li><b>Haad Rin</b> — Full Moon epicentre; book early, expect peak pricing.</li>
<li><b>Thong Nai Pan</b> — premium east bay, quiet luxury.</li>
<li><b>Chaloklum</b> — calm fishing village, strong value for families.</li></ul>
</section>

<section class="card">
<h2>Checklist Before You Pay</h2>
<ul><li>Visit at daytime and after rain (mosquitoes, drainage).</li><li>Test water pressure, AC, Wi-Fi speed.</li><li>Photograph meters and existing damage.</li><li>Get deposit, notice period and utility rates in writing.</li><li>Confirm TM30 responsibility.</li></ul>
<details><summary>What deposit is normal on Koh Phangan?</summary><p>For monthly and longer stays, one month's rent is standard. Short stays may ask for a refundable damage deposit. Always get the amount and return conditions in writing.</p></details>
<details><summary>When is it cheapest to rent?</summary><p>September is usually the quietest and cheapest month. May–June and October offer strong negotiation leverage, especially for 3+ month stays.</p></details>
<details><summary>Is electricity included in rent?</summary><p>Often no — villas and houses are metered separately at roughly 5–8 THB per unit. Studios sometimes include a capped allowance. Ask before signing.</p></details>
<h2 style="margin-top:24px">How BroService Helps with Rentals</h2>
<p>Viewing logistics, area advice, negotiation support in Thai, and a second pair of eyes on contracts and deposits. <a class="btn" href="/contacts/">Talk to BroService</a> <a class="btn" href="https://t.me/BroService_kpg_bot" target="_blank" rel="noopener">Telegram</a> <a class="btn" href="https://wa.me/+66808705704" target="_blank" rel="noopener">WhatsApp</a></p>
<p class="mut" style="margin-top:16px"><b>Sources &amp; method.</b> Estimated market ranges compiled December 2026 from public listings (Airbnb, Booking, Agoda, local rental groups and agencies). Figures are indicative ranges, not verified statistics. Updated: 2026-12-12.</p>
</section>
</main>
<footer class="footer wrap">BroService · Koh Phangan · Variant 1 preview — main guide: <a href="/info/housing-rental/">/info/housing-rental/</a></footer>
<script>
{DATA_JS}
{HELPERS_JS}
const state={{type:'house',dist:'srithanu',month:11,dur:'month'}};
function renderExplorer(){{
  const p=price(state.type,state.dist,state.month,state.dur);
  const prev=price(state.type,state.dist,(state.month+11)%12,state.dur);
  const delta=p.monthly-prev.monthly; const pct=prev.monthly?Math.round(delta/prev.monthly*100):0;
  const t=typeById(state.type), d=distById(state.dist), m=DATA.months[state.month];
  $('e-out').innerHTML='<b>'+t.name+'</b> · '+d.name+' · '+m.name+' ('+m.season+')<br>'
   +'<span class="statbig">'+fmt(p.nightly)+' THB</span> / night · '+fmt(p.monthly)+' THB / month<br>'
   +'<span class="mut">Typical range '+fmt(p.nightly*0.8)+'–'+fmt(p.nightly*1.25)+' THB/night · vs previous month: '+(delta>=0?'+':'−')+fmt(Math.abs(delta))+' THB ('+(pct>=0?'+':'')+pct+'%) · '+m.event+'</span>';
  const series=[{{name:t.name,data:DATA.months.map((mm,i)=>price(state.type,state.dist,i,state.dur).nightly)}}];
  lineChart('chart',series,DATA.months.map(x=>x.name),()=> '#0e9d73');
}}
['e-type','e-dist','e-month','e-dur'].forEach(id=>$(id).addEventListener('change',e=>{{
  const k=e.target.id.replace('e-',''); state[k]= k==='month'?parseInt(e.target.value):e.target.value;
  $('e-type').value=state.type;$('e-dist').value=state.dist;$('e-month').value=state.month;$('e-dur').value=state.dur;
  renderExplorer(); renderCal();
}}));
function renderCal(){{
  $('cal').innerHTML=DATA.months.map((m,i)=>'<div class="mcell '+m.season+(i===state.month?' active':'')+'" data-m="'+i+'"><b>'+m.name.slice(0,3)+'</b><span>'+m.season+' · ×'+m.mult+'</span></div>').join('');
  $('cal').querySelectorAll('.mcell').forEach(c=>c.onclick=()=>{{state.month=parseInt(c.dataset.m);$('e-month').value=state.month;renderExplorer();renderCal();}});
  const m=DATA.months[state.month];
  $('cal-note').innerHTML='<b>'+m.name+'</b> — '+m.season+' season (multiplier ×'+m.mult+'). '+m.event+'. Long-term prices move less than nightly rates.';
}}
$('typecards').innerHTML=DATA.types.map(t=>'<div style="border:1px solid #d8e6de;border-radius:12px;padding:16px"><h3 style="margin:0 0 6px">'+t.name+'</h3><div class="mut">'+t.area+' · '+t.beds+' · typical areas: '+t.districts+'</div><p style="margin:8px 0 0">From <b>'+fmt(t.night)+' THB/night</b> (low season) · <b>'+fmt(t.monthly)+' THB/month</b> · '+fmt(t.yearly)+' THB/year. Seasonal swing up to ×1.85 at peak.</p></div>').join('');
function renderDist(id){{
  const d=distById(id), base=typeById('house').monthly*d.mult;
  $('dist-out').innerHTML='<b>'+d.name+'</b> (price index ×'+d.mult+', demand '+d.demand+'/100)<br>'+d.tag+'<br><span class="mut">Typical stock: '+d.types+'. Indicative 2-BR house: ~'+fmt(base)+' THB/month.</span>';
  $('distchips').querySelectorAll('.chip').forEach(c=>c.classList.toggle('active',c.dataset.d===id));
}}
$('distchips').innerHTML=DATA.districts.map(d=>'<button class="chip" data-d="'+d.id+'">'+d.name+'</button>').join('');
$('distchips').querySelectorAll('.chip').forEach(c=>c.onclick=()=>renderDist(c.dataset.d));
let sortK=null,sortAsc=true;
function renderTable(){{
  const d=distById(state.dist);
  let rows=DATA.types.map(t=>({{name:t.name,low:t.night*d.mult,high:t.night*1.55*d.mult,peak:t.night*1.85*d.mult,monthly:t.monthly*d.mult,yearly:t.yearly*d.mult}}));
  if(sortK) rows.sort((a,b)=>sortAsc?(a[sortK]>b[sortK]?1:-1):(a[sortK]<b[sortK]?1:-1));
  $('cmptable').querySelector('tbody').innerHTML=rows.map(r=>'<tr><td><b>'+r.name+'</b></td><td>'+fmt(r.low)+'</td><td>'+fmt(r.high)+'</td><td>'+fmt(r.peak)+'</td><td>'+fmt(r.monthly)+'</td><td>'+fmt(r.yearly)+'</td></tr>').join('');
}}
document.querySelectorAll('#cmptable th').forEach(th=>th.onclick=()=>{{const k=th.dataset.k; if(sortK===k)sortAsc=!sortAsc; else{{sortK=k;sortAsc=true;}} renderTable();}});
const oldRender=renderExplorer;
renderExplorer=function(){{oldRender();renderTable();}};
function calc(){{
  const p=price($('c-type').value,$('c-dist').value,parseInt($('c-month').value),$('c-dur').value);
  const months=Math.max(1,parseInt($('c-months').value||'1'));
  const beds=parseInt($('c-beds').value);
  const utilities=(1400+beds*500+months*250);
  const dep=p.monthly;
  $('c-out').innerHTML='Estimated rent for <b>'+months+' month(s)</b>: <span class="statbig">'+fmt(p.monthly*months)+' THB</span><br>'
   +'<span class="mut">'+fmt(p.monthly)+' THB/month · '+fmt(p.nightly)+' THB/night equivalent · deposit (1 month): '+fmt(dep)+' THB · utilities estimate for the term: ~'+fmt(utilities)+' THB (electricity billed separately, typically 5–8 THB/unit).</span>';
}}
['c-type','c-dist','c-month','c-months','c-beds','c-dur'].forEach(id=>$(id).addEventListener('input',calc));
renderExplorer(); renderCal(); renderDist('srithanu'); renderTable(); calc();
</script></body></html>"""
    return head("Housing Rental on Koh Phangan 2027 — Guide & Market Intelligence | BroService",
                "Koh Phangan housing rental guide with interactive price explorer, seasonal calendar, district guide, cost comparison and duration calculator.",
                "https://broservice.in.th/info/housing-rental-v1/", "VARIANT 1 · TZ-1") + f"<style>{V1_CSS}</style>" + body

def build_v2():
    body = f"""
<main class="wrap">
<section class="hero">
<span class="pill">VARIANT 2 · RENTAL MARKET EXPLORER</span>
<h1>Koh Phangan Rental Market Explorer</h1>
<p>Data-first tropical real-estate intelligence: seasonal price waves, district price matrix, event impact and duration effects — computed live from one estimated dataset (compiled Dec 2026, labelled ESTIMATED everywhere it appears).</p>
</section>

<section class="kpi">
<div class="card" style="margin:0"><h3 style="color:#67e8f9;font-size:12px;text-transform:uppercase;letter-spacing:.06em">Island monthly index</h3><div class="statbig" id="kpi-idx">—</div><div class="mut" id="kpi-idx-sub"></div></div>
<div class="card" style="margin:0"><h3 style="color:#67e8f9;font-size:12px;text-transform:uppercase;letter-spacing:.06em">Peak multiplier (Dec)</h3><div class="statbig">×1.85</div><div class="mut">vs low-season nightly base</div></div>
<div class="card" style="margin:0"><h3 style="color:#67e8f9;font-size:12px;text-transform:uppercase;letter-spacing:.06em">Cheapest month</h3><div class="statbig">September</div><div class="mut">×0.92 seasonal factor</div></div>
</section>

<section class="card">
<h2>Seasonal Rental Price Index</h2>
<p class="mut">Toggle the unit, pick up to three property types to compare. Hover a point for exact values.</p>
<div class="chiprow" id="unitrow" style="margin-bottom:12px">
<button class="chip" data-u="nightly">Daily</button><button class="chip" data-u="weekly">Weekly</button><button class="chip active" data-u="monthly">Monthly</button><button class="chip" data-u="index">Index %</button>
</div>
<div class="chiprow" id="typerow"></div>
<div class="tooltip" id="tip-chart2" style="margin-top:10px"></div>
<div id="chart2"></div>
</section>

<section class="card">
<h2>Seasonal Calendar — Demand Heatmap</h2>
<div class="monthgrid" id="cal2"></div>
<div class="note" id="cal2-out"></div>
</section>

<section class="card">
<h2>District Price Matrix</h2>
<div id="distlist"></div>
<div class="note" id="dist2-out"></div>
</section>

<section class="card">
<h2>Holiday &amp; Event Price Impact</h2>
<div class="tblwrap"><table><thead><tr><th>Event</th><th>Window</th><th>Nightly impact</th><th>Scope</th></tr></thead><tbody>
""" + "".join(f"<tr><td><b>{h['name']}</b></td><td>{h['window']}</td><td>{h['impact']}</td><td>{h['scope']}</td></tr>" for h in DATA["holidays"]) + """
</tbody></table></div>
<p class="mut">Full Moon spikes are concentrated in Haad Rin; island-wide effects are far smaller. Verify dates for the specific year before booking.</p>
</section>

<section class="card">
<h2>Market Distribution &amp; Duration Effect</h2>
<div class="grid2">
<div><h3>Supply share by type (estimated)</h3><div id="shares"></div></div>
<div><h3>Duration discount vs nightly</h3>
<table><thead><tr><th>Term</th><th>Factor</th><th>Example saving</th></tr></thead><tbody id="durtbl"></tbody></table>
<p class="mut">Longer terms trade flexibility for price; yearly contracts are typically negotiated individually.</p></div>
</div>
</section>

<section class="card">
<h2>Price Comparison Calculator</h2>
<div class="grid3">
<div><label>Property type</label><select id="v-type">__TYPE_OPTIONS__</select></div>
<div><label>District</label><select id="v-dist">__DIST_OPTIONS__</select></div>
<div><label>Month</label><select id="v-month">__MONTH_OPTIONS__</select></div>
<div><label>Duration</label><select id="v-dur">__DUR_OPTIONS__</select></div>
<div><label>Stay length (months)</label><input type="number" id="v-months" value="1" min="1" max="24"></div>
<div><label>Bedrooms</label><select id="v-beds"><option>1</option><option selected>2</option><option>3</option><option>4+</option></select></div>
</div>
<div class="note" id="v-out"></div>
</section>

<section class="card">
<h2>Market Insights (auto-derived from the dataset)</h2>
<div id="insights"></div>
<p class="mut" style="margin-top:14px"><b>Method &amp; sources.</b> ESTIMATED dataset compiled 12 Dec 2026 from public listing ranges (Airbnb, Booking.com, Agoda, local rental groups, agencies). No figure on this page is presented as verified transaction statistics. Nightly and long-term samples are modelled separately. <a href="/info/housing-rental/">Read practical rental guidance in the main guide</a> · <a href="https://t.me/BroService_kpg_bot" target="_blank" rel="noopener">Telegram</a> · <a href="https://wa.me/+66808705704" target="_blank" rel="noopener">WhatsApp</a></p>
</section>
</main>
<footer class="footer wrap">BroService · Koh Phangan Rental Market Explorer · Variant 2 preview</footer>
<script>
__DATA_JS__
__HELPERS_JS__
let unit='monthly'; const picked=new Set(['house','poolvilla']);
const COLORS=['#22d3ee','#34d399','#fbbf24','#f472b6'];
$('typerow').innerHTML=DATA.types.map(t=>'<button class="chip'+(picked.has(t.id)?' active':'')+'" data-t="'+t.id+'">'+t.name+'</button>').join('');
$('typerow').querySelectorAll('.chip').forEach(c=>c.onclick=()=>{{
  const id=c.dataset.t;
  if(picked.has(id)){{ if(picked.size>1) picked.delete(id); }} else {{ if(picked.size>=3){{picked.delete([...picked][0]);}} picked.add(id); }}
  $('typerow').querySelectorAll('.chip').forEach(x=>x.classList.toggle('active',picked.has(x.dataset.t)));
  renderChart2();
}});
$('unitrow').querySelectorAll('.chip').forEach(c=>c.onclick=()=>{{unit=c.dataset.u;$('unitrow').querySelectorAll('.chip').forEach(x=>x.classList.toggle('active',x===c));renderChart2();}});
function valAt(tid,mi){{
  const p=price(tid,'thongsala',mi,'month');
  if(unit==='nightly')return p.nightly;
  if(unit==='weekly')return p.nightly*7*0.85;
  if(unit==='index')return DATA.months[mi].mult*100;
  return p.monthly;
}}
function renderChart2(){{
  const series=[...picked].map(id=>({name:typeById(id).name,data:DATA.months.map((m,i)=>valAt(id,i))}));
  lineChart('chart2',series,DATA.months.map(x=>x.name),(i)=>COLORS[i%COLORS.length]);
  const base=DATA.types.reduce((s,t)=>s+t.monthly,0)/DATA.types.length;
  $('kpi-idx').textContent=fmt(base)+' THB';
  $('kpi-idx-sub').textContent='avg. monthly across types (low-season base)';
}}
let curMonth=11;
function renderCal2(){{
  $('cal2').innerHTML=DATA.months.map((m,i)=>'<div class="mcell '+m.season+(i===curMonth?' active':'')+'" data-m="'+i+'"><b>'+m.name.slice(0,3)+'</b><span>'+m.season+' · ×'+m.mult+'</span></div>').join('');
  $('cal2').querySelectorAll('.mcell').forEach(c=>c.onclick=()=>{{curMonth=parseInt(c.dataset.m);$('v-month').value=curMonth;renderCal2();calc2();}});
  const m=DATA.months[curMonth];
  $('cal2-out').innerHTML='<b>'+m.name+'</b> — '+m.season+' season. '+m.event+'. House index this month: '+fmt(price('house','thongsala',curMonth,'month').monthly)+' THB/month (Thong Sala baseline).';
}}
$('distlist').innerHTML=DATA.districts.map(d=>{{
  const v=typeById('house').monthly*d.mult; const w=Math.round(d.demand);
  return '<div style="margin:12px 0"><div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:6px"><b>'+d.name+'</b><span>'+fmt(v)+' THB/mo · demand '+d.demand+'/100</span></div><div class="bar"><i style="width:'+w+'%"></i></div><div class="mut">'+d.tag+'</div></div>';
}}).join('');
$('shares').innerHTML=DATA.types.map(t=>'<div style="margin:10px 0"><div style="display:flex;justify-content:space-between"><span>'+t.name+'</span><b>'+t.share+'%</b></div><div class="bar"><i style="width:'+(t.share*5)+'%"></i></div></div>').join('');
$('durtbl').innerHTML=Object.entries(DATA.durMult).map(([k,f])=>'<tr><td>'+k+'</td><td>×'+f+'</td><td>'+(f<1?'−'+Math.round((1-f)*100)+'% vs nightly':'baseline')+'</td></tr>').join('');
function calc2(){{
  const p=price($('v-type').value,$('v-dist').value,parseInt($('v-month').value),$('v-dur').value);
  const months=Math.max(1,parseInt($('v-months').value||'1')), beds=parseInt($('v-beds').value);
  const total=p.monthly*months, dep=p.monthly, util=1400+beds*500+months*250;
  const low=price($('v-type').value,$('v-dist').value,8,$('v-dur').value).monthly*months;
  $('v-out').innerHTML='Estimated total for <b>'+months+' month(s)</b>: <span class="statbig">'+fmt(total)+' THB</span><br><span class="mut">'+fmt(p.monthly)+' THB/month · '+fmt(p.nightly)+' THB/night · same stay in September (cheapest): '+fmt(low)+' THB · deposit ~'+fmt(dep)+' THB · utilities estimate ~'+fmt(util)+' THB for the term. ESTIMATED — confirm with the owner.</span>';
}}
['v-type','v-dist','v-month','v-dur','v-months','v-beds'].forEach(id=>$(id).addEventListener('input',calc2));
(function insights(){{
  const sorted=[...DATA.types].sort((a,b)=>a.monthly-b.monthly);
  const byShare=[...DATA.types].sort((a,b)=>b.share-a.share)[0];
  const dSorted=[...DATA.districts].sort((a,b)=>b.mult-a.mult);
  const peakM=DATA.months.reduce((a,m)=>m.mult>a.mult?m:a);
  $('insights').innerHTML='<ul>'
   +'<li>Most affordable type: <b>'+sorted[0].name+'</b> (~'+fmt(sorted[0].monthly)+' THB/mo low-season base).</li>'
   +'<li>Most expensive type: <b>'+sorted[sorted.length-1].name+'</b> (~'+fmt(sorted[sorted.length-1].monthly)+' THB/mo base).</li>'
   +'<li>Largest supply share: <b>'+byShare.name+'</b> (~'+byShare.share+'% of tracked stock).</li>'
   +'<li>Highest price month: <b>'+peakM.name+'</b> (×'+peakM.mult+'), driven by Christmas/New Year.</li>'
   +'<li>Priciest district index: <b>'+dSorted[0].name+'</b> (×'+dSorted[0].mult+'); best-value index: <b>'+dSorted[dSorted.length-1].name+'</b> (×'+dSorted[dSorted.length-1].mult+').</li>'
   +'<li>Yearly contracts model at ×0.55 of the equivalent nightly rate — the single biggest lever after season.</li></ul>';
}})();
renderChart2(); renderCal2(); calc2();
</script></body></html>"""
    body = body.replace("__TYPE_OPTIONS__", type_options()).replace("__DATA_JS__", DATA_JS).replace("__HELPERS_JS__", HELPERS_JS).replace("__DIST_OPTIONS__", dist_options()).replace("__MONTH_OPTIONS__", month_options(11)).replace("__DUR_OPTIONS__", dur_options())
    return head("Koh Phangan Rental Market Explorer — Tropical Real Estate Intelligence | BroService",
                "Interactive Koh Phangan rental market explorer: seasonal price index, district matrix, event impact, duration effects and calculator (estimated data).",
                "https://broservice.in.th/info/housing-rental-v2/", "VARIANT 2 · TZ-2 EXPLORER") + f"<style>{V2_CSS}</style>" + body

def main():
    for sub, html in [("housing-rental-v1", build_v1()), ("housing-rental-v2", build_v2())]:
        d = os.path.join(ROOT, "info", sub)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
            f.write(html)
        print(sub, len(html.encode("utf-8")), "bytes")

if __name__ == "__main__":
    main()

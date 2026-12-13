#!/usr/bin/env python3
"""Build final integrated Variant 2 Market Explorer in BroService Brand Colors
and update /info/housing-rental/ for EN, RU, TH, HE.
Brand colors: Deep Forest Green (#0b3d2e), Emerald Accent (#0e9d73), clean white/soft cards (#fff / #f4f7f5).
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

BRO_CSS = """
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;line-height:1.6;background:#f4f7f5;color:#14342a}
.wrap{max-width:1120px;margin:0 auto;padding:0 20px}
.topbar{position:sticky;top:0;z-index:50;background:#0b3d2e;color:#eafff5}
.topbar-in{display:flex;justify-content:space-between;align-items:center;padding:12px 0;gap:12px;flex-wrap:wrap}
.brand{font-weight:800;font-size:18px;text-decoration:none;color:#fff}
.pill{display:inline-block;padding:3px 10px;border-radius:999px;font-size:11px;font-weight:700;letter-spacing:.04em;background:#0e5c46;color:#8ef0c5;border:1px solid #2ea37c}
.navlinks{display:flex;gap:14px;flex-wrap:wrap;font-size:14px}
.navlinks a{text-decoration:none;font-weight:600;color:#b9f4dd}
.hero{background:linear-gradient(135deg,#0b3d2e,#0e5c46);color:#eafff5;border-radius:20px;padding:34px 30px;margin:26px 0 30px}
.hero h1{margin:0 0 12px;font-size:clamp(28px,4.5vw,44px);line-height:1.15;color:#fff}
.hero p{font-size:17px;margin:0;max-width:760px;color:#d8f3e5}
.card{background:#fff;border:1px solid #d8e6de;box-shadow:0 4px 18px rgba(11,61,46,.06);border-radius:16px;padding:24px;margin:22px 0}
.card h2{margin:0 0 14px;font-size:clamp(21px,3vw,26px);color:#0b3d2e}
.card h3{margin:0 0 10px;color:#0e5c46}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.grid2{display:grid;grid-template-columns:repeat(2,1fr);gap:16px}
.kpi{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin:22px 0}
label{font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.05em;display:block;margin-bottom:6px;color:#2c5e4d}
select,input[type=number]{width:100%;padding:10px 12px;border-radius:10px;font-size:15px;border:1px solid #b9d2c6;background:#f8fcfa;color:#14342a}
.chiprow{display:flex;flex-wrap:wrap;gap:8px}
.chip{border:1px solid #0e5c46;border-radius:999px;padding:7px 14px;font-size:13px;font-weight:600;cursor:pointer;background:transparent;color:#0b3d2e}
.chip.active{background:#0e5c46;color:#fff}
table{width:100%;border-collapse:collapse;font-size:14px}
th,td{padding:10px 12px;text-align:left;vertical-align:top}
th{background:#0b3d2e;color:#eafff5}
tr:nth-child(even) td{background:#f0f6f2}
td{border-top:1px solid #d8e6de}
.tblwrap{overflow-x:auto;border-radius:12px}
.statbig{font-size:clamp(24px,3.4vw,34px);font-weight:800;color:#0b3d2e}
.mut{font-size:13px;opacity:.75}
.monthgrid{display:grid;grid-template-columns:repeat(6,1fr);gap:10px}
.mcell{border-radius:12px;padding:12px 8px;text-align:center;cursor:pointer;border:2px solid transparent}
.mcell b{display:block;font-size:13px}
.mcell span{font-size:11px}
.mcell.low{background:#d9ecdf;color:#14532d}.mcell.shoulder{background:#fdeec8;color:#7a5b00}
.mcell.high{background:#ffd9c2;color:#8a3b00}.mcell.peak{background:#0b3d2e;color:#fff}
.mcell.active{border-color:#0b3d2e;outline:2px solid rgba(11,61,46,.4)}
.bar{height:10px;border-radius:99px;background:#e2edf5;overflow:hidden}
.bar>i{display:block;height:100%;border-radius:99px;background:#0e9d73}
.footer{padding:26px 0 40px;font-size:13px;text-align:center;color:#5b7a6d}
.btn{display:inline-block;padding:11px 20px;border-radius:12px;font-weight:700;text-decoration:none;font-size:15px;background:#0e5c46;color:#fff}
.note{border-radius:12px;padding:14px 16px;font-size:14px;margin:14px 0;background:#e6f4ec;border:1px solid #9fd3b8;color:#0b3d2e}
svg.chart{width:100%;height:auto;display:block}
.tooltip{font-size:13px;min-height:22px;font-weight:600;color:#0e5c46}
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
    h+='<line x1="'+P.l+'" y1="'+y+'" x2="'+(W-P.r)+'" y2="'+y+'" stroke="rgba(11,61,46,.15)"/><text x="'+(P.l-8)+'" y="'+(y+4)+'" text-anchor="end" font-size="11" fill="currentColor" opacity=".7">'+fmt(v)+'</text>';}
  series.forEach((s,si)=>{
    const pts=s.data.map((v,i)=>X(i).toFixed(1)+','+Y(v).toFixed(1)).join(' ');
    h+='<polyline points="'+pts+'" fill="none" stroke="'+colorFn(si)+'" stroke-width="2.5" stroke-linejoin="round"/>';
    s.data.forEach((v,i)=>{h+='<circle data-tip="'+s.name+' · '+labels[i]+': '+fmt(v)+' THB" cx="'+X(i)+'" cy="'+Y(v)+'" r="4" fill="'+colorFn(si)+'"/>';});
  });
  labels.forEach((l,i)=>{h+='<text x="'+X(i)+'" y="'+(H-12)+'" text-anchor="middle" font-size="11" fill="currentColor" opacity=".75">'+l.slice(0,3)+'</text>';});
  h+='</svg>'; el.innerHTML=h;
  el.querySelectorAll('circle').forEach(c=>c.addEventListener('mouseenter',()=>{$('tip-'+elId).textContent=c.dataset.tip;}));
}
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

def build_explorer_page():
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Koh Phangan Rental Market Explorer — BroService</title>
<meta name="description" content="Data-first interactive rental market explorer for Koh Phangan: seasonal price index, district matrix, event impact, and rental duration calculator.">
<link rel="canonical" href="https://broservice.in.th/info/housing-rental/">
<style>{BRO_CSS}</style>
</head>
<body>
<header class="topbar"><div class="wrap topbar-in">
<a class="brand" href="/">BroService</a>
<span class="pill">RENTAL MARKET EXPLORER · BROSERVICE BRAND</span>
<nav class="navlinks"><a href="/info/">Info Hub</a><a href="/contacts/">Contact</a><a href="https://t.me/BroService_kpg_bot" target="_blank">Telegram</a></nav>
</div></header>

<main class="wrap">
<section class="hero">
<span class="pill" style="background:rgba(255,255,255,.2);color:#fff;border:1px solid rgba(255,255,255,.4)">KOH PHANGAN REAL ESTATE INTELLIGENCE</span>
<h1>Koh Phangan Rental Market Explorer</h1>
<p>A data-driven interactive explorer for Koh Phangan property rentals: seasonal waves, district comparisons, event multipliers, and duration pricing. Built in BroService brand design.</p>
</section>

<div class="kpi">
<div class="card" style="margin:0"><h3 style="color:#0e5c46;font-size:12px;text-transform:uppercase;letter-spacing:.06em">Island Monthly Index</h3><div class="statbig" id="kpi-idx">—</div><div class="mut">avg. monthly across types (low base)</div></div>
<div class="card" style="margin:0"><h3 style="color:#0e5c46;font-size:12px;text-transform:uppercase;letter-spacing:.06em">Peak Multiplier (Dec)</h3><div class="statbig">×1.85</div><div class="mut">vs low-season nightly base</div></div>
<div class="card" style="margin:0"><h3 style="color:#0e5c46;font-size:12px;text-transform:uppercase;letter-spacing:.06em">Cheapest Month</h3><div class="statbig">September</div><div class="mut">×0.92 seasonal factor</div></div>
</div>

<section class="card">
<h2>Seasonal Rental Price Index</h2>
<p class="mut">Toggle the unit and pick up to three property types to compare simultaneously across 12 months.</p>
<div class="chiprow" id="unitrow" style="margin-bottom:12px">
<button class="chip" data-u="nightly">Daily</button><button class="chip" data-u="weekly">Weekly</button><button class="chip active" data-u="monthly">Monthly</button><button class="chip" data-u="index">Index %</button>
</div>
<div class="chiprow" id="typerow"></div>
<div class="tooltip" id="tip-chart2" style="margin-top:10px"></div>
<div id="chart2"></div>
</section>

<section class="card">
<h2>Seasonal Calendar — Demand Heatmap</h2>
<p class="mut">Tap any month to inspect seasonal multipliers and demand characteristics.</p>
<div class="monthgrid" id="cal2"></div>
<div class="note" id="cal2-out"></div>
</section>

<section class="card">
<h2>District Price Matrix</h2>
<p class="mut">Relative price index and demand score across Koh Phangan locations.</p>
<div id="distlist"></div>
<div class="note" id="dist2-out"></div>
</section>

<section class="card">
<h2>Holiday &amp; Event Price Impact</h2>
<div class="tblwrap"><table><thead><tr><th>Event</th><th>Window</th><th>Nightly impact</th><th>Scope</th></tr></thead><tbody>
""" + "".join(f"<tr><td><b>{h['name']}</b></td><td>{h['window']}</td><td>{h['impact']}</td><td>{h['scope']}</td></tr>" for h in DATA["holidays"]) + """
</tbody></table></div>
<p class="mut">Full Moon spikes are concentrated in Haad Rin and Baan Tai; island-wide effects are moderate.</p>
</section>

<section class="card">
<h2>Market Distribution &amp; Duration Effect</h2>
<div class="grid2">
<div><h3>Supply share by type (estimated)</h3><div id="shares"></div></div>
<div><h3>Duration discount vs nightly</h3>
<table><thead><tr><th>Term</th><th>Factor</th><th>Example saving</th></tr></thead><tbody id="durtbl"></tbody></table>
<p class="mut" style="margin-top:10px">Yearly contracts offer the best long-term value, trading flexibility for stability.</p></div>
</div>
</section>

<section class="card">
<h2>Price Comparison Calculator</h2>
<div class="grid3">
<div><label>Property type</label><select id="v-type">{type_options()}</select></div>
<div><label>District</label><select id="v-dist">{dist_options()}</select></div>
<div><label>Month</label><select id="v-month">{month_options(11)}</select></div>
<div><label>Duration</label><select id="v-dur">{dur_options()}</select></div>
<div><label>Stay length (months)</label><input type="number" id="v-months" value="1" min="1" max="24"></div>
<div><label>Bedrooms</label><select id="v-beds"><option>1</option><option selected>2</option><option>3</option><option>4+</option></select></div>
</div>
<div class="note" id="v-out"></div>
</section>

<section class="card">
<h2>Market Insights (auto-derived from dataset)</h2>
<div id="insights"></div>
<p class="mut" style="margin-top:14px"><b>Method &amp; sources.</b> ESTIMATED dataset compiled December 2026 from public listing ranges (Airbnb, Booking.com, Agoda, local rental groups and agencies). No figure is presented as verified transaction statistics. <a href="https://t.me/BroService_kpg_bot" target="_blank" rel="noopener">Telegram</a> · <a href="https://wa.me/+66808705704" target="_blank" rel="noopener">WhatsApp</a></p>
</section>
</main>
<footer class="footer wrap">BroService · Koh Phangan Rental Market Explorer · Brand Variant 2</footer>

<script>
{DATA_JS}
{HELPERS_JS}
let unit='monthly'; const picked=new Set(['house','poolvilla']);
const BRO_COLORS=['#0b3d2e','#0e9d73','#10b981','#f59e0b'];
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
  lineChart('chart2',series,DATA.months.map(x=>x.name),(i)=>BRO_COLORS[i%BRO_COLORS.length]);
  const base=DATA.types.reduce((s,t)=>s+t.monthly,0)/DATA.types.length;
  $('kpi-idx').textContent=fmt(base)+' THB';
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

def main():
    html = build_explorer_page()
    # Deploy to info/housing-rental/ and localized variants
    targets = [
        os.path.join(ROOT, "info", "housing-rental", "index.html"),
        os.path.join(ROOT, "ru", "info", "housing-rental", "index.html"),
        os.path.join(ROOT, "th", "info", "housing-rental", "index.html"),
        os.path.join(ROOT, "he", "info", "housing-rental", "index.html"),
    ]
    for path in targets:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(html)
        print("Updated", path, len(html), "bytes")

if __name__ == "__main__":
    main()

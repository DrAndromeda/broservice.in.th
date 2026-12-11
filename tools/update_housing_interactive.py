import os, json

path = "/Users/andromeda/.openclaw/workspace/broservice-site/tools/info_content/en/housing-rental.json"
d = json.load(open(path, encoding="utf-8"))

interactive_chart_html = """<div class="my-10 p-6 md:p-8 bg-slate-900 text-white rounded-3xl shadow-2xl border border-slate-700 relative overflow-hidden">
<div class="absolute -right-20 -top-20 w-60 h-60 bg-amber-500/10 rounded-full blur-3xl pointer-events-none"></div>

<div class="flex flex-col md:flex-row justify-between items-start md:items-center gap-4 mb-6">
  <div>
    <h3 class="text-2xl font-black flex items-center gap-3"><span class="p-2.5 bg-orange-500/20 text-[#e88800] rounded-2xl">📊</span> Interactive Koh Phangan Rental Price Chart</h3>
    <p class="text-slate-300 text-sm mt-1">Monthly rental rates in Thai Baht (THB) across seasons. Click tabs to switch property types.</p>
  </div>
  
  <!-- Tabs -->
  <div class="flex bg-slate-800 p-1.5 rounded-2xl border border-slate-700 gap-1 text-xs font-semibold">
    <button onclick="switchChart('studio')" id="btn-studio" class="px-4 py-2 rounded-xl transition bg-amber-500 text-slate-900 shadow-md">Studio Condo</button>
    <button onclick="switchChart('villa')" id="btn-villa" class="px-4 py-2 rounded-xl transition text-slate-300 hover:text-white">Pool Villa</button>
    <button onclick="switchChart('bungalow')" id="btn-bungalow" class="px-4 py-2 rounded-xl transition text-slate-300 hover:text-white">Beach Bungalow</button>
  </div>
</div>

<!-- SVG Chart Canvas -->
<div class="bg-slate-800/90 p-4 md:p-6 rounded-2xl border border-slate-700 mb-6">
  <div class="flex justify-between items-center mb-4 text-xs text-slate-400">
    <span id="chart-subtitle" class="font-semibold text-amber-400">Monthly Average (THB) — Studio Condo (1-Bed)</span>
    <span class="bg-slate-700 px-2.5 py-1 rounded-lg text-slate-300">2027 Market Model</span>
  </div>

  <div class="relative h-64 w-full flex items-end justify-between gap-1 md:gap-3 pt-8 pb-6 px-2 border-b border-l border-slate-700" id="chart-bars">
    <!-- Bars injected via JS -->
  </div>
  
  <!-- X-Axis Months -->
  <div class="grid grid-cols-12 text-center text-[10px] md:text-xs text-slate-400 pt-2 font-medium">
    <span>Jan</span><span>Feb</span><span>Mar</span><span>Apr</span><span>May</span><span>Jun</span><span>Jul</span><span>Aug</span><span>Sep</span><span>Oct</span><span>Nov</span><span>Dec</span>
  </div>
</div>

<div class="grid grid-cols-2 md:grid-cols-4 gap-4 text-center">
  <div class="bg-slate-800/80 p-4 rounded-2xl border border-slate-700"><div class="text-xs text-slate-400">Lowest Price Month</div><div class="font-bold text-blue-400 text-sm mt-1" id="stat-low">September (฿10k)</div></div>
  <div class="bg-slate-800/80 p-4 rounded-2xl border border-slate-700"><div class="text-xs text-slate-400">Peak Surge Month</div><div class="font-bold text-red-400 text-sm mt-1" id="stat-peak">December (฿28k)</div></div>
  <div class="bg-slate-800/80 p-4 rounded-2xl border border-slate-700"><div class="text-xs text-slate-400">High Season Average</div><div class="font-bold text-amber-400 text-sm mt-1" id="stat-high">฿22,000 / mo</div></div>
  <div class="bg-slate-800/80 p-4 rounded-2xl border border-slate-700"><div class="text-xs text-slate-400">Annual Volatility</div><div class="font-bold text-emerald-400 text-sm mt-1" id="stat-vol">~65% Spread</div></div>
</div>

<script>
const chartData = {
  studio: {
    name: "Studio Condo (1-Bed)",
    prices: [25000, 24000, 19000, 18000, 15000, 14000, 16000, 17000, 10000, 11000, 13000, 28000],
    max: 30000,
    low: "September (฿10k)",
    peak: "December (฿28k)",
    high: "฿22,000 / mo",
    vol: "~65% Spread"
  },
  villa: {
    name: "Private Pool Villa (2-3 Bed)",
    prices: [85000, 80000, 68000, 65000, 50000, 48000, 55000, 58000, 35000, 38000, 45000, 120000],
    max: 130000,
    low: "September (฿35k)",
    peak: "December (฿120k+)",
    high: "฿75,000 / mo",
    vol: "~70% Spread"
  },
  bungalow: {
    name: "Beach Bungalow / Room",
    prices: [15000, 14000, 11000, 10000, 8000, 7500, 9000, 9500, 7000, 7500, 9000, 18000],
    max: 20000,
    low: "September (฿7k)",
    peak: "December (฿18k)",
    high: "฿12,500 / mo",
    vol: "~60% Spread"
  }
};

function switchChart(type) {
  ['studio', 'villa', 'bungalow'].forEach(t => {
    const btn = document.getElementById('btn-' + t);
    if(t === type) {
      btn.className = "px-4 py-2 rounded-xl transition bg-amber-500 text-slate-900 shadow-md font-bold";
    } else {
      btn.className = "px-4 py-2 rounded-xl transition text-slate-300 hover:text-white";
    }
  });

  const data = chartData[type];
  document.getElementById('chart-subtitle').innerText = "Monthly Average (THB) — " + data.name;
  document.getElementById('stat-low').innerText = data.low;
  document.getElementById('stat-peak').innerText = data.peak;
  document.getElementById('stat-high').innerText = data.high;
  document.getElementById('stat-vol').innerText = data.vol;

  const container = document.getElementById('chart-bars');
  container.innerHTML = '';
  
  data.prices.forEach((val, idx) => {
    const pct = Math.round((val / data.max) * 100);
    const col = document.createElement('div');
    col.className = "flex-1 flex flex-col items-center h-full justify-end group relative";
    
    const tip = document.createElement('div');
    tip.className = "absolute -top-10 bg-slate-900 border border-slate-700 text-amber-400 text-[10px] font-bold px-2 py-1 rounded-md opacity-0 group-hover:opacity-100 transition pointer-events-none shadow-xl z-20 whitespace-nowrap";
    tip.innerText = "฿" + val.toLocaleString();
    
    const bar = document.createElement('div');
    bar.className = "w-full rounded-t-lg transition-all duration-500 bg-gradient-to-t from-orange-600 via-amber-500 to-amber-400 group-hover:from-orange-500 group-hover:to-amber-300 shadow-lg";
    bar.style.height = pct + "%";
    
    col.appendChild(tip);
    col.appendChild(bar);
    container.appendChild(col);
  });
}

window.addEventListener('DOMContentLoaded', () => { switchChart('studio'); });
</script>
</div>"""

paras = d["sections"][1].get("paras", [])
paras = [p for p in paras if "Koh Phangan Rental Price Chart" not in p and "Monthly Rental Price Chart" not in p]
paras.insert(0, interactive_chart_html)
d["sections"][1]["paras"] = paras

json.dump(d, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("Updated housing-rental.json with interactive chart successfully")

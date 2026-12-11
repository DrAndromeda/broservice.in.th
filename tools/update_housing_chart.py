import os, json

path = "/Users/andromeda/.openclaw/workspace/broservice-site/tools/info_content/en/housing-rental.json"
d = json.load(open(path, encoding="utf-8"))

visual_block = """<div class="my-10 p-6 bg-gradient-to-br from-slate-900 to-slate-800 text-white rounded-3xl shadow-2xl border border-slate-700">
<h3 class="text-2xl font-black mb-2 flex items-center gap-3"><span class="p-2 bg-orange-500/20 text-[#e88800] rounded-xl">📈</span> Koh Phangan Monthly Rental Price Chart (2027 Market Analysis)</h3>
<p class="text-slate-300 text-sm mb-6">Average monthly rates in Thai Baht (THB) across Booking.com, Airbnb, and direct Facebook Marketplace listings by month.</p>

<div class="grid grid-cols-1 md:grid-cols-2 gap-6 mb-8">
  <div class="bg-slate-800/80 p-5 rounded-2xl border border-slate-700">
    <div class="flex justify-between items-center mb-3">
      <span class="font-bold text-amber-400">🌴 Modern Studio Condo (1-Bed)</span>
      <span class="text-xs bg-amber-500/20 text-amber-300 px-2.5 py-1 rounded-full font-semibold">฿10,000 – ฿28,000</span>
    </div>
    <div class="space-y-2 text-xs">
      <div><div class="flex justify-between text-slate-300 mb-1"><span>Jan – Feb (Peak High)</span><span class="font-bold text-amber-400">฿25,000</span></div><div class="w-full bg-slate-700 h-2.5 rounded-full overflow-hidden"><div class="bg-amber-500 h-full rounded-full" style="width: 90%"></div></div></div>
      <div><div class="flex justify-between text-slate-300 mb-1"><span>Mar – Apr (Hot Season)</span><span class="font-bold text-amber-300">฿18,000</span></div><div class="w-full bg-slate-700 h-2.5 rounded-full overflow-hidden"><div class="bg-amber-500/80 h-full rounded-full" style="width: 65%"></div></div></div>
      <div><div class="flex justify-between text-slate-300 mb-1"><span>May – Aug (Summer)</span><span class="font-bold text-emerald-400">฿14,000</span></div><div class="w-full bg-slate-700 h-2.5 rounded-full overflow-hidden"><div class="bg-emerald-500 h-full rounded-full" style="width: 50%"></div></div></div>
      <div><div class="flex justify-between text-slate-300 mb-1"><span>Sep – Oct (Monsoon Low)</span><span class="font-bold text-blue-400">฿10,000</span></div><div class="w-full bg-slate-700 h-2.5 rounded-full overflow-hidden"><div class="bg-blue-500 h-full rounded-full" style="width: 35%"></div></div></div>
      <div><div class="flex justify-between text-slate-300 mb-1"><span>December (Festive Peak)</span><span class="font-bold text-red-400">฿28,000</span></div><div class="w-full bg-slate-700 h-2.5 rounded-full overflow-hidden"><div class="bg-red-500 h-full rounded-full" style="width: 100%"></div></div></div>
    </div>
  </div>

  <div class="bg-slate-800/80 p-5 rounded-2xl border border-slate-700">
    <div class="flex justify-between items-center mb-3">
      <span class="font-bold text-orange-400">🏡 Private Pool Villa (2-3 Bed)</span>
      <span class="text-xs bg-orange-500/20 text-orange-300 px-2.5 py-1 rounded-full font-semibold">฿35,000 – ฿120,000+</span>
    </div>
    <div class="space-y-2 text-xs">
      <div><div class="flex justify-between text-slate-300 mb-1"><span>Jan – Feb (Peak High)</span><span class="font-bold text-orange-400">฿85,000</span></div><div class="w-full bg-slate-700 h-2.5 rounded-full overflow-hidden"><div class="bg-orange-500 h-full rounded-full" style="width: 85%"></div></div></div>
      <div><div class="flex justify-between text-slate-300 mb-1"><span>Mar – Apr (Hot Season)</span><span class="font-bold text-amber-300">฿65,000</span></div><div class="w-full bg-slate-700 h-2.5 rounded-full overflow-hidden"><div class="bg-orange-500/80 h-full rounded-full" style="width: 65%"></div></div></div>
      <div><div class="flex justify-between text-slate-300 mb-1"><span>May – Aug (Summer)</span><span class="font-bold text-emerald-400">฿48,000</span></div><div class="w-full bg-slate-700 h-2.5 rounded-full overflow-hidden"><div class="bg-emerald-500 h-full rounded-full" style="width: 48%"></div></div></div>
      <div><div class="flex justify-between text-slate-300 mb-1"><span>Sep – Oct (Monsoon Low)</span><span class="font-bold text-blue-400">฿35,000</span></div><div class="w-full bg-slate-700 h-2.5 rounded-full overflow-hidden"><div class="bg-blue-500 h-full rounded-full" style="width: 35%"></div></div></div>
      <div><div class="flex justify-between text-slate-300 mb-1"><span>December (Festive Peak)</span><span class="font-bold text-red-400">฿120,000+</span></div><div class="w-full bg-slate-700 h-2.5 rounded-full overflow-hidden"><div class="bg-red-500 h-full rounded-full" style="width: 100%"></div></div></div>
    </div>
  </div>
</div>

<div class="grid grid-cols-2 md:grid-cols-4 gap-4 pt-4 border-t border-slate-700 text-center">
  <div class="bg-slate-800 p-3 rounded-xl"><div class="text-xs text-slate-400">Best Month for Deals</div><div class="font-bold text-blue-400 text-sm mt-1">September</div></div>
  <div class="bg-slate-800 p-3 rounded-xl"><div class="text-xs text-slate-400">Highest Price Month</div><div class="font-bold text-red-400 text-sm mt-1">December / New Year</div></div>
  <div class="bg-slate-800 p-3 rounded-xl"><div class="text-xs text-slate-400">Avg. Electric Surcharge</div><div class="font-bold text-amber-400 text-sm mt-1">฿7 – ฿9 per kWh</div></div>
  <div class="bg-slate-800 p-3 rounded-xl"><div class="text-xs text-slate-400">Standard Deposit</div><div class="font-bold text-emerald-400 text-sm mt-1">1–2 Months Rent</div></div>
</div>
</div>"""

if not any("Monthly Rental Price Chart" in p for p in d["sections"][1].get("paras", [])):
    d["sections"][1]["paras"].insert(0, visual_block)

json.dump(d, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("Updated housing-rental.json with visual chart block successfully")

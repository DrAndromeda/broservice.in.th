#!/usr/bin/env python3
"""Self-contained (no-Tailwind) branded housing chart for info_content JSON (en/ru/th/he)."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS = """
<style>
.bs-chart-wrap{background:linear-gradient(135deg,#0f172a,#1e293b);color:#fff;border:1px solid #334155;border-radius:24px;padding:26px;margin:28px 0;box-shadow:0 20px 45px rgba(15,23,42,.25);font-family:Inter,system-ui,-apple-system,'Segoe UI',Roboto,Arial,sans-serif}
.bs-chart-head{display:flex;flex-wrap:wrap;gap:16px;align-items:flex-start;justify-content:space-between;margin-bottom:18px}
.bs-chart-title{font-size:22px;font-weight:900;line-height:1.25;margin:0}
.bs-chart-sub{color:#cbd5e1;font-size:14px;margin:6px 0 0;max-width:640px}
.bs-chart-icon{display:inline-flex;align-items:center;justify-content:center;width:38px;height:38px;border-radius:12px;background:rgba(249,115,22,.18);margin-right:10px;vertical-align:-9px}
.bs-tabs{display:flex;gap:6px;background:#1e293b;border:1px solid #334155;border-radius:16px;padding:6px}
.bs-tab{border:0;background:transparent;color:#cbd5e1;font-weight:700;font-size:13px;padding:9px 14px;border-radius:11px;cursor:pointer;transition:all .25s}
.bs-tab:hover{color:#fff}
.bs-tab.active{background:#f59e0b;color:#0f172a;box-shadow:0 6px 16px rgba(245,158,11,.35)}
.bs-chart-card{background:rgba(30,41,59,.92);border:1px solid #334155;border-radius:18px;padding:18px 18px 14px;margin-bottom:18px}
.bs-chart-meta{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;margin-bottom:14px}
.bs-chart-name{color:#fbbf24;font-weight:800;font-size:14px}
.bs-chart-badge{background:#334155;color:#e2e8f0;font-size:12px;font-weight:700;padding:5px 10px;border-radius:8px}
.bs-bars{position:relative;display:flex;align-items:flex-end;gap:8px;height:230px;border-bottom:2px solid #475569;border-left:2px solid #475569;padding:0 6px}
.bs-bar-col{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:100%;position:relative;min-width:0}
.bs-bar-val{font-size:10px;font-weight:800;color:#fcd34d;margin-bottom:5px;white-space:nowrap}
.bs-bar{width:100%;max-width:44px;border-radius:8px 8px 0 0;background:linear-gradient(180deg,#fbbf24,#f97316 55%,#ea580c);box-shadow:0 8px 18px rgba(249,115,22,.25);transform:scaleY(0);transform-origin:bottom;transition:transform .8s cubic-bezier(.22,1,.36,1)}
.bs-chart-wrap.inview .bs-bar{transform:scaleY(1)}
.bs-bar-col:hover .bs-bar{background:linear-gradient(180deg,#fde68a,#fb923c 55%,#f97316)}
.bs-bar-tip{position:absolute;bottom:100%;left:50%;transform:translateX(-50%) translateY(4px);background:#020617;border:1px solid #475569;color:#fbbf24;font-size:11px;font-weight:800;padding:4px 8px;border-radius:8px;opacity:0;pointer-events:none;transition:all .2s;white-space:nowrap;z-index:5}
.bs-bar-col:hover .bs-bar-tip{opacity:1;transform:translateX(-50%) translateY(0)}
.bs-months{display:grid;grid-template-columns:repeat(12,1fr);text-align:center;font-size:11px;color:#94a3b8;padding-top:8px;font-weight:600}
.bs-stats{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;text-align:center}
.bs-stat{background:rgba(30,41,59,.85);border:1px solid #334155;border-radius:16px;padding:14px}
.bs-stat-label{font-size:11px;color:#94a3b8;font-weight:700;letter-spacing:.02em;text-transform:uppercase}
.bs-stat-val{font-size:14px;font-weight:800;margin-top:5px}
.bs-stat-blue .bs-stat-val{color:#60a5fa}.bs-stat-red .bs-stat-val{color:#f87171}.bs-stat-amber .bs-stat-val{color:#fbbf24}.bs-stat-green .bs-stat-val{color:#34d399}
@keyframes bsBarPulse{0%,100%{box-shadow:0 8px 18px rgba(249,115,22,.25)}50%{box-shadow:0 8px 24px rgba(249,115,22,.5)}}
.bs-chart-wrap.inview .bs-bar.peak{animation:bsBarPulse 2.2s ease-in-out infinite}
@media(max-width:760px){.bs-bars{height:190px;gap:4px}.bs-bar-val{font-size:8px}.bs-stats{grid-template-columns:repeat(2,1fr)}.bs-tabs{width:100%}.bs-tab{flex:1}.bs-chart-title{font-size:18px}.bs-months{font-size:9px}}
@media(prefers-reduced-motion:reduce){.bs-bar{transition:none;transform:scaleY(1)}.bs-chart-wrap.inview .bs-bar.peak{animation:none}}
</style>
"""
T = {
 'en': dict(title='Interactive Koh Phangan Rental Price Chart', sub='Monthly rental rates in Thai Baht (THB) across seasons. Click a property type to switch the chart.', s1='Studio Condo', s2='Pool Villa', s3='Beach Bungalow', badge='2027 Market Model', name='Monthly Average (THB) \— ', low='Lowest Price Month', peak='Peak Surge Month', high='High Season Average', vol='Annual Volatility'),
 'ru': dict(title='Интерактивный график цен аренды на Ко Пангане', sub='Месячная аренда в тайских батах (THB) по сезонам. Нажмите тип жилья, чтобы переключить график.', s1='Студия', s2='Вилла с бассейном', s3='Бунгало у моря', badge='Модель рынка 2027', name='Средняя цена в месяц (THB) \— ', low='Самый дешёвый месяц', peak='Пиковый месяц', high='Средняя цена в высокий сезон', vol='Годовой разброс цен'),
 'th': dict(title='กราฟราคาค่าเช่าแบบอินเทอร์แอ็กทีฟ เกาะพะงัน', sub='ค่าเช่ารายเดือนเป็นบาทไทย (THB) ตามฤดูกาล คลิกประเภทที่พักเพื่อสลับกราฟ', s1='สตูดิโอคอนโด', s2='วิลล่าสระว่ายน้ำ', s3='บังกะโลริมทะเล', badge='โมเดลตลาด 2027', name='ค่าเฉลี่ยรายเดือน (THB) \— ', low='เดือนราคาต่ำสุด', peak='เดือนพีคสูงสุด', high='ค่าเฉลี่ยฤดูท่องเที่ยว', vol='ช่วงผันผวนรายปี'),
 'he': dict(title='תרשים אינטראקטיבי של מחירי שכירות בקו פנגן', sub='דמי שכירות חודשיים בבאט תאילנדי (THB) לפי עונות. לחצו על סוג הנכס כדי להחליף את התרשים.', s1='דירת סטודיו', s2='וילת בריכה', s3='בונגלow חוף', badge='מודל שוק 2027', name='ממוצע חודשי (THB) \— ', low='החודש הזול ביותר', peak='חודש השיא', high='ממוצע העונה הגבוהה', vol='תנודתיות שנתית'),
}
def block(loc):
    t = T[loc]
    js = """
<script>
(function(){
  var DATA={
    studio:{name:%(s1)r,prices:[25000,24000,19000,18000,15000,14000,16000,17000,10000,11000,13000,28000],max:30000,low:'September (\\u0e3f10k)',peak:'December (\\u0e3f28k)',high:'\\u0e3f22,000 / mo',vol:'~65%% Spread'},
    villa:{name:%(s2)r,prices:[85000,80000,68000,65000,50000,48000,55000,58000,35000,38000,45000,120000],max:130000,low:'September (\\u0e3f35k)',peak:'December (\\u0e3f120k+)',high:'\\u0e3f75,000 / mo',vol:'~70%% Spread'},
    bungalow:{name:%(s3)r,prices:[15000,14000,11000,10000,8000,7500,9000,9500,7000,7500,9000,18000],max:20000,low:'September (\\u0e3f7k)',peak:'December (\\u0e3f18k)',high:'\\u0e3f12,500 / mo',vol:'~60%% Spread'}
  };
  var SUB=%(name)r;
  function fmt(v){return '\\u0e3f'+v.toLocaleString('en-US');}
  function render(type){
    var d=DATA[type]; if(!d) return;
    document.querySelectorAll('.bs-tab').forEach(function(b){b.classList.toggle('active',b.dataset.type===type); b.setAttribute('aria-selected',b.dataset.type===type?'true':'false');});
    var nm=document.getElementById('bs-chart-name'); if(nm) nm.textContent=SUB+d.name;
    var ids={low:'bs-stat-low',peak:'bs-stat-peak',high:'bs-stat-high',vol:'bs-stat-vol'};
    for(var k in ids){var el=document.getElementById(ids[k]); if(el) el.textContent=d[k];}
    var c=document.getElementById('bs-bars'); if(!c) return;
    c.innerHTML='';
    var maxIdx=0; d.prices.forEach(function(v,i){if(v>d.prices[maxIdx])maxIdx=i;});
    d.prices.forEach(function(val,idx){
      var pct=Math.round((val/d.max)*100);
      var col=document.createElement('div'); col.className='bs-bar-col';
      var tip=document.createElement('div'); tip.className='bs-bar-tip'; tip.textContent=fmt(val);
      var lab=document.createElement('div'); lab.className='bs-bar-val'; lab.textContent=(val>=1000?Math.round(val/1000)+'k':val);
      var bar=document.createElement('div'); bar.className='bs-bar'+(idx===maxIdx?' peak':''); bar.style.height=Math.max(6,Math.round(196*pct/100))+'px';
      col.appendChild(tip); col.appendChild(lab); col.appendChild(bar); c.appendChild(col);
    });
    var wrap=document.querySelector('.bs-chart-wrap'); if(wrap){wrap.classList.remove('inview'); void wrap.offsetWidth; wrap.classList.add('inview');}
  }
  window.bsSwitchChart=render;
  function init(){
    document.querySelectorAll('.bs-tab').forEach(function(b){b.addEventListener('click',function(){render(b.dataset.type);});});
    var wrap=document.querySelector('.bs-chart-wrap');
    if(wrap && 'IntersectionObserver' in window){
      var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){wrap.classList.add('inview'); io.disconnect();}});},{threshold:.15});
      io.observe(wrap);
    } else if(wrap){ wrap.classList.add('inview'); }
    render('studio');
  }
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',init); else init();
})();
</script>
""" % {'s1': t['s1'], 's2': t['s2'], 's3': t['s3'], 'name': t['name']}
    months = ''.join('<span>%s</span>' % m for m in ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'])
    return CSS + f'''<div class="bs-chart-wrap" role="region" aria-label="{t['title']}">
<div class="bs-chart-head">
<div><h3 class="bs-chart-title"><span class="bs-chart-icon">📊</span>{t['title']}</h3><p class="bs-chart-sub">{t['sub']}</p></div>
<div class="bs-tabs" role="tablist">
<button type="button" class="bs-tab active" data-type="studio" role="tab" aria-selected="true">{t['s1']}</button>
<button type="button" class="bs-tab" data-type="villa" role="tab" aria-selected="false">{t['s2']}</button>
<button type="button" class="bs-tab" data-type="bungalow" role="tab" aria-selected="false">{t['s3']}</button>
</div></div>
<div class="bs-chart-card">
<div class="bs-chart-meta"><span class="bs-chart-name" id="bs-chart-name">{t['name']}{t['s1']}</span><span class="bs-chart-badge">{t['badge']}</span></div>
<div class="bs-bars" id="bs-bars"></div>
<div class="bs-months">{months}</div>
</div>
<div class="bs-stats">
<div class="bs-stat bs-stat-blue"><div class="bs-stat-label">{t['low']}</div><div class="bs-stat-val" id="bs-stat-low">September (฿10k)</div></div>
<div class="bs-stat bs-stat-red"><div class="bs-stat-label">{t['peak']}</div><div class="bs-stat-val" id="bs-stat-peak">December (฿28k)</div></div>
<div class="bs-stat bs-stat-amber"><div class="bs-stat-label">{t['high']}</div><div class="bs-stat-val" id="bs-stat-high">฿22,000 / mo</div></div>
<div class="bs-stat bs-stat-green"><div class="bs-stat-label">{t['vol']}</div><div class="bs-stat-val" id="bs-stat-vol">~65% Spread</div></div>
</div>
{js}
</div>'''
def is_old(p):
    return isinstance(p, str) and ('bs-chart-wrap' in p or 'id="chart-bars"' in p or 'switchChart' in p or 'Koh Phangan Monthly Rental Price Chart' in p or 'Interactive Koh Phangan Rental Price Chart' in p or 'bg-slate-900 text-white rounded-3xl' in p)
for loc in ['en','ru','th','he']:
    path = os.path.join(ROOT, 'tools/info_content', loc, 'housing-rental.json')
    d = json.load(open(path, encoding='utf-8'))
    blk = block(loc)
    removed = 0
    for sec in d.get('sections', []):
        paras = sec.get('paras', [])
        keep = [p for p in paras if not is_old(p)]
        removed += len(paras) - len(keep)
        sec['paras'] = keep
    inserted = False
    for sec in d.get('sections', []):
        paras = sec.get('paras', [])
        for i, p in enumerate(paras):
            if isinstance(p, str) and ('fluctuate significantly' in p or 'Rental prices on Koh Phangan' in p):
                paras.insert(i+1, blk); inserted = True; break
        if inserted: break
    if not inserted:
        d['sections'][1].setdefault('paras', []).insert(0, blk)
    json.dump(d, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    d2 = json.load(open(path, encoding='utf-8'))
    ok = any(isinstance(p, str) and 'bs-chart-wrap' in p and 'bs-bars' in p for s in d2['sections'] for p in s.get('paras', []))
    print(loc, 'removed=', removed, 'inserted=', inserted, 'verified_bs=', ok)

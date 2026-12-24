#!/usr/bin/env python3
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
OUT=Path("/Users/andromeda/.openclaw/workspace/memory/tasks/bs-dj-equipment-20261225")
SHOTS=OUT/"screens"/"live"; SHOTS.mkdir(parents=True,exist_ok=True)
WIDTHS=[2560,1920,1440,1280,1024,768,390]
PAGES=["info/dj-equipment-rental-koh-phangan/","ru/info/dj-equipment-rental-koh-phangan/","th/info/dj-equipment-rental-koh-phangan/","he/info/dj-equipment-rental-koh-phangan/"]
res=[]
with sync_playwright() as p:
    b=p.chromium.launch(headless=True); ctx=b.new_context(); page=ctx.new_page()
    for path in PAGES:
        lang=path.split('/')[0] if path.split('/')[0] in ('ru','th','he') else 'en'
        for w in WIDTHS:
            page.set_viewport_size({"width":w,"height":900})
            errs=[]; page.on("pageerror", lambda e: errs.append(str(e)))
            try:
                page.goto("https://broservice.in.th/"+path+"?v=20261225dj", wait_until="domcontentloaded", timeout=45000)
                page.wait_for_timeout(1200)
                page.evaluate("window.scrollTo(0,document.body.scrollHeight)"); page.wait_for_timeout(1200); page.evaluate("window.scrollTo(0,0)")
                info=page.evaluate("""() => { const d=document.documentElement; const bad=[...document.querySelectorAll('img')].filter(i=>i.getAttribute('src')&&(!i.complete||i.naturalWidth===0)).map(i=>i.src.split('/').pop()); const over=[...document.querySelectorAll('main *')].filter(el=>{const r=el.getBoundingClientRect(); if(!(r.width>0)||r.right<=0) return false; return r.right>d.clientWidth+3||r.left<-3;}).slice(0,4).map(e=>e.tagName+'.'+e.className.toString().slice(0,30)); return {sw:d.scrollWidth,cw:d.clientWidth,h1:document.querySelectorAll('h1').length,badImgs:bad.slice(0,4),over}; }""")
                ok=info["sw"]<=info["cw"] and not info["badImgs"] and not info["over"] and info["h1"]==1
                page.screenshot(path=str(SHOTS/f"{lang}-{w}.png"), full_page=False)
                res.append({"lang":lang,"w":w,"ok":ok,**info,"jsErr":len(errs)})
                print(("OK " if ok else "BAD"),lang,w,info["sw"],info["cw"],info["badImgs"],info["over"][:2],flush=True)
            except Exception as e:
                res.append({"lang":lang,"w":w,"ok":False,"error":str(e)[:200]}); print("ERR",lang,w,str(e)[:120],flush=True)
    b.close()
(OUT/"live_qa_results.json").write_text(json.dumps(res,ensure_ascii=False,indent=1))
print("TOTAL",len(res),"BAD",len([x for x in res if not x.get("ok")]))

#!/usr/bin/env python3
"""Live multi-viewport QA for the BroService water-well cluster (2026-12-25)."""
import json, os, sys, time
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
OUT = Path("/Users/andromeda/.openclaw/workspace/memory/tasks/bs-infohub-welldrilling-20261225")
SHOTS = OUT / "screens" / "live"
SHOTS.mkdir(parents=True, exist_ok=True)
WIDTHS = [2560, 1920, 1440, 1280, 1024, 768, 390]
PAGES = [
    ("en", "info/well-drilling-koh-phangan/"),
    ("ru", "ru/info/well-drilling-koh-phangan/"),
    ("th", "th/info/well-drilling-koh-phangan/"),
    ("he", "he/info/well-drilling-koh-phangan/"),
    ("en", "info/deep-well-drilling/"),
    ("en", "info/site-survey-groundwater/"),
    ("en", "info/water-delivery/"),
    ("en", "info/villa-hotel-water-systems/"),
    ("th", "th/info/deep-well-drilling/"),
    ("he", "he/info/deep-well-drilling/"),
]

def main():
    base = "https://broservice.in.th"
    results = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        ctx = browser.new_context()
        page = ctx.new_page()
        for lang, path in PAGES:
            url = f"{base}/{path}?v=20261225b"
            for w in WIDTHS:
                page.set_viewport_size({"width": w, "height": 900})
                errs = []
                page.on("pageerror", lambda e: errs.append(str(e)))
                try:
                    page.goto(url, wait_until="domcontentloaded", timeout=45000)
                    page.wait_for_timeout(1200)
                    # trigger lazy loading
                    page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                    page.wait_for_timeout(1300)
                    page.evaluate("window.scrollTo(0, 0)")
                    page.wait_for_timeout(200)
                    info = page.evaluate("""() => {
                        const d = document.documentElement;
                        const bad = [...document.querySelectorAll('img')].filter(i => i.getAttribute('src') && (!i.complete || i.naturalWidth === 0)).map(i => i.src.split('/').pop());
                        const over = [...document.querySelectorAll('main *')].filter(el => {
                            const r = el.getBoundingClientRect();
                            if (!(r.width > 0)) return false;
                            if (r.right <= 0) return false; // hidden off-canvas (e.g. thead clipped)
                            return r.right > d.clientWidth + 3 || r.left < -3;
                        }).slice(0, 5).map(el => el.tagName + '.' + (el.className||'').toString().slice(0,40));
                        return {
                            sw: d.scrollWidth, cw: d.clientWidth,
                            h1: document.querySelectorAll('h1').length,
                            h1text: (document.querySelector('h1')||{}).textContent,
                            title: document.title,
                            badImgs: bad.slice(0,5),
                            over: over,
                            bodyH: document.body.scrollHeight
                        };
                    }""")
                    ok = info["sw"] <= info["cw"] and not info["badImgs"] and not info["over"] and info["h1"] == 1
                    shot = SHOTS / f"{lang}-{path.split('/')[-2]}-{w}.png"
                    page.screenshot(path=str(shot), full_page=False)
                    results.append({"lang": lang, "path": path, "w": w, "ok": ok, **info, "jsErrors": len(errs)})
                    print(("OK " if ok else "BAD"), lang, path.split('/')[-2], w, "sw", info["sw"], "cw", info["cw"], "badImgs", len(info["badImgs"]), "over", info["over"][:2], flush=True)
                except Exception as e:
                    results.append({"lang": lang, "path": path, "w": w, "ok": False, "error": str(e)[:200]})
                    print("ERR", lang, path, w, str(e)[:150], flush=True)
        browser.close()
    (OUT / "live_qa_results.json").write_text(json.dumps(results, ensure_ascii=False, indent=1))
    bad = [r for r in results if not r.get("ok")]
    print("TOTAL", len(results), "BAD", len(bad))

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Recovery live multi-viewport check: restored info pages.
7 widths x 4 pages (EN taxi, EN housing, RU taxi, TH taxi)."""
import json, os, sys
from playwright.sync_api import sync_playwright

OUT = "/tmp/bs-recovery-check"
os.makedirs(OUT, exist_ok=True)

PAGES = [
    ("en-taxi", "http://127.0.0.1:18080/info/taxi/?v=recovery20261212"),
    ("en-housing", "http://127.0.0.1:18080/info/housing-rental/?v=recovery20261212"),
    ("ru-taxi", "http://127.0.0.1:18080/ru/info/taxi/?v=recovery20261212"),
    ("th-taxi", "http://127.0.0.1:18080/th/info/taxi/?v=recovery20261212"),
]
VIEWPORTS = [(2560, 1080), (1920, 1080), (1440, 900), (1280, 800), (1024, 768), (768, 1024), (390, 844)]

JS = """() => {
  const imgs = [...document.images].map(i => ({src: i.currentSrc || i.src, complete: i.complete, natural: i.naturalWidth}));
  const broken = imgs.filter(i => i.complete && i.natural === 0);
  const doc = document.documentElement;
  const body = document.body;
  const csLinks = [...document.querySelectorAll('link[rel=stylesheet]')].map(l=>l.getAttribute('href'));
  const h1 = document.querySelector('h1');
  const h1cs = h1 ? getComputedStyle(h1) : null;
  return {
    title: document.title,
    overflowPx: doc.scrollWidth - doc.clientWidth,
    pageH: doc.scrollHeight,
    brokenImgs: broken.length, brokenSrcs: broken.map(b => b.src).slice(0,3),
    imgCount: imgs.length,
    styleBlocks: document.querySelectorAll('style').length,
    cssLinks: csLinks,
    h1Count: document.querySelectorAll('h1').length,
    h1FontSize: h1cs ? h1cs.fontSize : null,
    h1Color: h1cs ? h1cs.color : null,
    bodyBg: getComputedStyle(body).backgroundColor,
    bodyFont: getComputedStyle(body).fontFamily.slice(0,60),
    stickyCta: !!document.getElementById('stickyCta'),
    menuToggle: !!document.getElementById('menuToggle'),
    lang: document.documentElement.lang,
  };
}"""

def main():
    results = []
    errors_all = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        for name, url in PAGES:
            for (w, h) in VIEWPORTS:
                page = browser.new_page(viewport={"width": w, "height": h})
                errs = []
                page.on("pageerror", lambda e: errs.append(str(e)[:200]))
                page.on("console", lambda m: errs.append(m.text[:200]) if m.type == "error" else None)
                try:
                    resp = page.goto(url, wait_until="load", timeout=30000)
                    page.wait_for_timeout(1200)
                    data = page.evaluate(JS)
                    shot = f"{OUT}/{name}-{w}.png"
                    page.screenshot(path=shot)
                    data["page"] = name; data["w"] = w; data["h"] = h
                    data["status"] = resp.status if resp else None
                    data["jsErrors"] = [e for e in errs if "favicon" not in e.lower()][:5]
                    results.append(data)
                    print(f"{name} {w}x{h} status={data['status']} overflow={data['overflowPx']} broken={data['brokenImgs']} styles={data['styleBlocks']} css={len(data['cssLinks'])} h1={data['h1Count']} err={len(data['jsErrors'])}")
                except Exception as e:
                    print(f"{name} {w}x{h} FAILED: {e}")
                    results.append({"page": name, "w": w, "h": h, "error": str(e)[:200]})
                page.close()
        browser.close()
    json.dump(results, open(f"{OUT}/results.json", "w"), indent=1, ensure_ascii=False)
    print("=== SUMMARY ===")
    fails = [r for r in results if r.get("error") or r.get("overflowPx", 1) > 0 or r.get("brokenImgs", 1) > 0 or r.get("status") != 200]
    print(f"total={len(results)} fails={len(fails)}")
    for r in fails[:12]:
        print(" FAIL", r.get("page"), r.get("w"), {k: r.get(k) for k in ("error","overflowPx","brokenImgs","status","jsErrors")})

if __name__ == "__main__":
    main()

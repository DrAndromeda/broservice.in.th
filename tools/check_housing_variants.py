#!/usr/bin/env python3
"""Live multi-viewport + interaction check for housing-rental v1/v2 previews."""
import json, os, sys

OUT = "/Users/andromeda/.openclaw/workspace/memory/tasks/sitewide-20261211/housing-variants-check"
os.makedirs(OUT, exist_ok=True)

PAGES = [
    ("v1", "https://broservice.in.th/info/housing-rental-v1/?v=fix2"),
    ("v2", "https://broservice.in.th/info/housing-rental-v2/?v=fix2"),
]
VIEWPORTS = [(2560, 1080), (1920, 1080), (1440, 900), (1280, 800), (1024, 768), (768, 1024), (390, 844)]

GEO_JS = """() => {
  const doc = document.documentElement;
  const body = document.body;
  const cs = getComputedStyle(body);
  const hero = document.querySelector('.hero');
  return {
    scrollW: doc.scrollWidth, clientW: doc.clientWidth,
    overflowPx: doc.scrollWidth - doc.clientWidth,
    pageH: doc.scrollHeight,
    bodyBg: cs.backgroundColor, bodyColor: cs.color,
    heroBg: hero ? getComputedStyle(hero).backgroundImage.slice(0, 40) : null,
    h1: document.querySelectorAll('h1').length,
    h1Text: (document.querySelector('h1')||{}).innerText || '',
    tables: document.querySelectorAll('table').length,
    selects: document.querySelectorAll('select').length,
    svgs: document.querySelectorAll('svg.chart').length,
    details: document.querySelectorAll('details').length,
  };
}"""

def main():
    from playwright.sync_api import sync_playwright
    results = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for name, url in PAGES:
            for w, h in VIEWPORTS:
                page = browser.new_page(viewport={"width": w, "height": h})
                errors = []
                page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
                page.on("pageerror", lambda e: errors.append(str(e)))
                try:
                    page.goto(url, wait_until="networkidle", timeout=30000)
                    page.wait_for_timeout(500)
                    geo = page.evaluate(GEO_JS)
                    # interaction test only at desktop width to save time
                    interact = None
                    if w == 1440:
                        if name == "v1":
                            before = page.inner_text("#e-out")[:120]
                            page.select_option("#e-type", "poolvilla")
                            page.select_option("#e-dur", "year")
                            page.wait_for_timeout(300)
                            after = page.inner_text("#e-out")[:160]
                            interact = {"before": before, "after": after, "changed": before != after}
                            page.screenshot(path=f"{OUT}/{name}-{w}x{h}-interacted.png")
                        else:
                            before = page.inner_text("#v-out")[:120]
                            page.select_option("#v-type", "studio")
                            page.select_option("#v-month", "8")
                            page.wait_for_timeout(300)
                            after = page.inner_text("#v-out")[:160]
                            circ = page.locator("svg.chart circle").count()
                            interact = {"before": before, "after": after, "changed": before != after, "chartPoints": circ}
                            page.screenshot(path=f"{OUT}/{name}-{w}x{h}-interacted.png")
                    shot = f"{OUT}/{name}-{w}x{h}.png"
                    page.screenshot(path=shot, full_page=False)
                    rec = {"page": name, "w": w, "h": h, **geo, "errors": errors[:5], "interact": interact, "shot": shot}
                except Exception as e:
                    rec = {"page": name, "w": w, "h": h, "error": str(e)[:300]}
                results.append(rec)
                print(name, w, "overflow=", rec.get("overflowPx"), "bg=", rec.get("bodyBg"), "errors=", len(rec.get("errors", [])), rec.get("error", ""))
                page.close()
        browser.close()
    with open(f"{OUT}/results.json", "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=1)
    bad = [r for r in results if r.get("overflowPx", 99) > 1 or r.get("errors") or "error" in r]
    print(f"TOTAL {len(results)} BAD {len(bad)}")
    for r in bad:
        print(" BAD:", r.get("page"), r.get("w"), r.get("overflowPx"), r.get("errors"), r.get("error", ""))

if __name__ == "__main__":
    main()

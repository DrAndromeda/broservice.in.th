#!/usr/bin/env python3
"""Live multi-viewport verification: HTTP codes + Playwright geometry + screenshots."""
import subprocess, json, os, sys

OUT = "/Users/andromeda/.openclaw/workspace/memory/tasks/sitewide-20261211/live-check-20261211"
os.makedirs(OUT, exist_ok=True)

PAGES = [
    ("home", "https://broservice.in.th/"),
    ("about", "https://broservice.in.th/about/"),
    ("district-baan-tai", "https://broservice.in.th/baan-tai-koh-phangan/"),
    ("district-he", "https://broservice.in.th/he/baan-tai-koh-phangan/"),
    ("service-water", "https://broservice.in.th/water-delivery-koh-phangan/"),
    ("service-ac-he", "https://broservice.in.th/he/ac-service-koh-phangan/"),
    ("info-party-he", "https://broservice.in.th/he/info/party-schedule/"),
    ("info-hub-ru", "https://broservice.in.th/ru/info/"),
    ("info-cameras", "https://broservice.in.th/info/cameras/"),
    ("flower-faq", "https://broservice.in.th/flower-delivery-koh-phangan/"),
]
VIEWPORTS = [(2560, 1080), (1920, 1080), (1440, 900), (1280, 800), (1024, 768), (768, 1024), (390, 844)]

JS = """() => {
  const imgs = [...document.images].map(i => ({src: i.currentSrc || i.src, complete: i.complete, natural: i.naturalWidth}));
  const broken = imgs.filter(i => i.complete && i.natural === 0);
  const doc = document.documentElement;
  return {
    scrollW: doc.scrollWidth, clientW: doc.clientWidth,
    overflowPx: doc.scrollWidth - doc.clientWidth,
    pageH: doc.scrollHeight,
    brokenImgs: broken.length, brokenSrcs: broken.map(b => b.src).slice(0, 5),
    imgCount: imgs.length,
    faqDetails: document.querySelectorAll('details.faq-details').length,
    tables: document.querySelectorAll('table').length,
    h1: document.querySelectorAll('h1').length,
  };
}"""

def main():
    # HTTP checks first (curl)
    http = {}
    for name, url in PAGES:
        code = subprocess.run(["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", url],
                              capture_output=True, text=True).stdout.strip()
        http[name] = code
    print("HTTP:", json.dumps(http))

    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("PLAYWRIGHT_MISSING")
        return

    results = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for name, url in PAGES:
            for w, h in VIEWPORTS:
                page = browser.new_page(viewport={"width": w, "height": h})
                errors = []
                page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
                try:
                    page.goto(url, wait_until="networkidle", timeout=30000)
                    page.wait_for_timeout(400)
                    geo = page.evaluate(JS)
                    shot = f"{OUT}/{name}-{w}x{h}.png"
                    page.screenshot(path=shot, full_page=False)
                    rec = {"page": name, "url": url, "w": w, "h": h, **geo, "consoleErrors": len(errors), "shot": shot}
                except Exception as e:
                    rec = {"page": name, "url": url, "w": w, "h": h, "error": str(e)[:200]}
                results.append(rec)
                page.close()
        browser.close()

    with open(f"{OUT}/results.json", "w", encoding="utf-8") as f:
        json.dump({"http": http, "results": results}, f, ensure_ascii=False, indent=1)

    bad = [r for r in results if r.get("overflowPx", 0) > 1 or r.get("brokenImgs", 0) > 0 or "error" in r]
    print(f"checks: {len(results)} bad: {len(bad)}")
    for r in bad[:20]:
        print(" BAD:", r.get("page"), r.get("w"), "overflow=", r.get("overflowPx"), "broken=", r.get("brokenImgs"), r.get("error", ""))
    ok = [r for r in results if "error" not in r]
    if ok:
        print(f"max overflow: {max(r['overflowPx'] for r in ok)}px")
        print(f"pages checked with 0 broken imgs: {sum(1 for r in ok if r['brokenImgs']==0)}/{len(ok)}")

if __name__ == "__main__":
    main()

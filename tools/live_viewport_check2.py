#!/usr/bin/env python3
"""Live multi-viewport check, batched, incremental JSONL output. Resumable."""
import json, os, subprocess, sys

OUT = "/Users/andromeda/.openclaw/workspace/memory/tasks/sitewide-20261211/live-check-20261211"
os.makedirs(OUT, exist_ok=True)
RESULTS = f"{OUT}/results.jsonl"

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
    overflowPx: doc.scrollWidth - doc.clientWidth,
    pageH: doc.scrollHeight,
    brokenImgs: broken.length, brokenSrcs: broken.map(b => b.src).slice(0, 5),
    imgCount: imgs.length,
    faqDetails: document.querySelectorAll('details.faq-details').length,
    tables: document.querySelectorAll('table').length,
    h1: document.querySelectorAll('h1').length,
  };
}"""

def done_keys():
    keys = set()
    if os.path.exists(RESULTS):
        for line in open(RESULTS, encoding="utf-8"):
            try:
                r = json.loads(line)
                keys.add((r["page"], r["w"]))
            except Exception:
                pass
    return keys

def main():
    done = done_keys()
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for name, url in PAGES:
            for w, h in VIEWPORTS:
                if (name, w) in done:
                    continue
                page = browser.new_page(viewport={"width": w, "height": h})
                errors = []
                page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
                try:
                    page.goto(url, wait_until="domcontentloaded", timeout=30000)
                    page.wait_for_timeout(600)
                    geo = page.evaluate(JS)
                    shot = f"{OUT}/{name}-{w}x{h}.png"
                    page.screenshot(path=shot, full_page=False)
                    rec = {"page": name, "url": url, "w": w, "h": h, **geo, "consoleErrors": len(errors)}
                except Exception as e:
                    rec = {"page": name, "url": url, "w": w, "h": h, "error": str(e)[:160]}
                with open(RESULTS, "a", encoding="utf-8") as f:
                    f.write(json.dumps(rec, ensure_ascii=False) + "\n")
                page.close()
                print(f"done {name} {w}x{h}", flush=True)
        browser.close()
    # HTTP summary
    http = {}
    for name, url in PAGES:
        http[name] = subprocess.run(["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", url],
                                    capture_output=True, text=True).stdout.strip()
    print("HTTP:", json.dumps(http))

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
import json, re, sys, os
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import build_dj_page as B

def main():
    fails = []
    for lang in ["en", "ru", "th", "he"]:
        p = ROOT / B.rel_page(lang)
        if not p.exists(): fails.append(f"{lang}: missing"); continue
        h = p.read_text(encoding="utf-8")
        canon = B.DOMAIN + B.url_path(lang)
        if f'<link rel="canonical" href="{canon}">' not in h: fails.append(f"{lang}: canonical")
        for l in B.LANGS:
            if f'hreflang="{l}" href="{B.DOMAIN + B.url_path(l)}"' not in h: fails.append(f"{lang}: hreflang {l}")
        if h.count("<h1") != 1: fails.append(f"{lang}: h1 {h.count('<h1')}")
        lds = re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)
        types = []
        for x in lds:
            try: types.append(json.loads(x).get("@type"))
            except Exception as e: fails.append(f"{lang}: ld {e}")
        for t in ["Service", "WebPage", "BreadcrumbList", "FAQPage", "Organization"]:
            if t not in types: fails.append(f"{lang}: missing ld {t}")
        fc = h.count('yg-faq')
        if fc != 16: fails.append(lang + ": faq count " + str(fc))
        if 'id="djForm"' not in h: fails.append(f"{lang}: form")
        base = os.path.dirname(B.rel_page(lang))
        for m in re.finditer(r'(?:href|src)="([^"#]+)"', h):
            u = m.group(1)
            if u.startswith(("http", "mailto:", "tel:", "javascript:", "data:", "//")): continue
            t = os.path.normpath(os.path.join(base, u.split("?")[0]))
            if not (os.path.exists(ROOT / t) or os.path.exists(ROOT / t / "index.html")):
                fails.append(f"{lang}: broken {u}")
        for im in re.finditer(r'<img[^>]+>', h):
            tag = im.group(0)
            if 'alt=""' in tag or 'alt=' not in tag: fails.append(f"{lang}: empty alt"); break
        cf = ROOT / "tools" / "dj_content" / f"{lang}.json"
        if cf.exists():
            t = json.dumps(json.loads(cf.read_text(encoding="utf-8")), ensure_ascii=False)
            print(lang, "words~", len(re.findall(r"[\w'’-]+", t)))
    if fails:
        print("FAILURES", len(fails)); print("\n".join(fails[:60])); sys.exit(1)
    print("OK dj page checks")
if __name__ == "__main__":
    main()

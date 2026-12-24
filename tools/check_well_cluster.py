#!/usr/bin/env python3
"""QA checks for the BroService Water Well Drilling cluster pages."""
import json, re, sys, os
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import build_well_cluster as B

def main():
    langs = sys.argv[1:] or B.LANGS
    fails = []
    for lang in langs:
        for slug in B.ALL_SLUGS:
            rel = B.rel_page(lang, slug)
            p = ROOT / rel
            if not p.exists():
                fails.append(f"{lang}/{slug}: missing file"); continue
            html = p.read_text(encoding="utf-8")
            # basic head checks
            canon = B.DOMAIN + B.url_path(lang, slug)
            if f'<link rel="canonical" href="{canon}">' not in html:
                fails.append(f"{lang}/{slug}: canonical mismatch")
            for l in B.LANGS:
                alt = B.DOMAIN + B.url_path(l, slug)
                if f'hreflang="{l}" href="{alt}"' not in html:
                    fails.append(f"{lang}/{slug}: hreflang {l} missing")
            if html.count("<h1") != 1:
                fails.append(f"{lang}/{slug}: h1 count {html.count('<h1')}")
            if lang == "he" and 'dir="rtl"' not in html.split(">", 2)[1]:
                fails.append(f"{lang}/{slug}: rtl missing")
            # JSON-LD parse
            lds = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
            types = []
            for x in lds:
                try:
                    types.append(json.loads(x).get("@type"))
                except Exception as e:
                    fails.append(f"{lang}/{slug}: JSON-LD parse error {e}")
            for t in ("Organization", "Service", "WebPage", "BreadcrumbList", "FAQPage"):
                if t not in types:
                    fails.append(f"{lang}/{slug}: missing JSON-LD {t}")
            # visible FAQ details vs JSON-LD
            if html.count('class="wc-faq-item"') == 0:
                fails.append(f"{lang}/{slug}: no visible FAQ")
            # price table
            if 'class="wc-table' not in html:
                fails.append(f"{lang}/{slug}: no price table")
            # relative links exist
            base = os.path.dirname(rel)
            bad = []
            for m in re.finditer(r'(?:href|src)="([^"#]+)"', html):
                u = m.group(1)
                if u.startswith(("http", "mailto:", "tel:", "javascript:", "data:", "//")):
                    continue
                t = os.path.normpath(os.path.join(base, u.split("?")[0]))
                if not (os.path.exists(ROOT / t) or os.path.exists(ROOT / t / "index.html")):
                    bad.append(u)
            if bad:
                fails.append(f"{lang}/{slug}: broken rel links {bad[:4]}")
            # content word count
            cf = ROOT / "tools" / "well_content" / lang / f"{slug}.json"
            if cf.exists():
                data = json.loads(cf.read_text(encoding="utf-8"))
                wc = B.content_word_count(data, lang)
                if wc < 1500:
                    fails.append(f"{lang}/{slug}: words {wc} < 1500")
            # placeholder images
            if "services.webp" in html:
                fails.append(f"{lang}/{slug}: placeholder services.webp present")
            # empty alt
            for m in re.finditer(r'<img[^>]+>', html):
                tag = m.group(0)
                if 'alt=""' in tag or 'alt=' not in tag:
                    fails.append(f"{lang}/{slug}: missing/empty alt: {tag[:90]}")
                    break
    if fails:
        print("FAILURES:", len(fails))
        print("\n".join(fails[:80]))
        sys.exit(1)
    print("OK: all", len(langs) * 10, "pages passed checks")

if __name__ == "__main__":
    main()

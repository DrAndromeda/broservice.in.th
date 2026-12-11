#!/usr/bin/env python3
"""Fix broken relative asset paths in localized info pages (../../assets/ -> ../../../assets/)
and district photos on info hubs (../assets/ -> /assets/). Idempotent."""
import os, re

ROOT = "/Users/andromeda/.openclaw/workspace/broservice-site"
changed = []

for lang in ("ru", "th", "he"):
    base = os.path.join(ROOT, lang, "info")
    for slug in os.listdir(base):
        p = os.path.join(base, slug, "index.html")
        if not os.path.exists(p):
            continue
        html = open(p, encoding="utf-8").read()
        new = re.sub(r'((?:src|srcset)=")(\.\./\.\./assets/)', r'\1../../../assets/', html)
        if new != html:
            open(p, "w", encoding="utf-8").write(new)
            changed.append(os.path.relpath(p, ROOT))

for lang in ("ru", "th", "he"):
    p = os.path.join(ROOT, lang, "info", "index.html")
    html = open(p, encoding="utf-8").read()
    new = (html.replace("../assets/images/thong-sala-loc.webp", "/assets/images/thong-sala-loc.webp")
               .replace("../assets/images/haad-rin-loc.webp", "/assets/images/haad-rin-loc.webp"))
    if new != html:
        open(p, "w", encoding="utf-8").write(new)
        changed.append(os.path.relpath(p, ROOT))

print(f"changed: {len(changed)}")
for c in changed: print(" ", c)

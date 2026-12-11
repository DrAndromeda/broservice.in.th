#!/usr/bin/env python3
"""Replace stray blue accents and gradients with BroService brand orange/amber palette across all HTML files."""
import os, re

ROOT = "/Users/andromeda/.openclaw/workspace/broservice-site"
changed = 0

for dirpath, dirs, files in os.walk(ROOT):
    if any(x in dirpath for x in (".git", "tools", "research", "memory", "deploy")):
        dirs[:] = []
        continue
    for fn in files:
        if not fn.endswith(".html"): continue
        p = os.path.join(dirpath, fn)
        html = open(p, encoding="utf-8").read()
        new = html
        # 1) stats badge gradient: from-blue-600 to-indigo-700 -> from-amber-600 to-orange-700
        new = new.replace("from-blue-600 to-indigo-700", "from-amber-600 to-orange-700")
        new = new.replace("from-blue-500 to-indigo-600", "from-amber-500 to-orange-600")
        # 2) text-blue-100 / text-blue-200 inside stats card -> text-orange-100 / text-orange-200
        # only when preceding context has amber/orange card
        new = re.sub(r'(from-amber-\d+ to-orange-\d+[^<]*?<div class="text-3xl font-black mb-1">#1</div>\s*<div class=")text-blue-100', r'\1text-orange-100', new, flags=re.S)
        new = re.sub(r'(from-amber-\d+ to-orange-\d+[^<]*?<div class="text-3xl font-black mb-1">#1</div>\s*<div class="[^"]+">\s*<p class="text-xs mt-3 )text-blue-200', r'\1text-orange-200', new, flags=re.S)
        
        if new != html:
            open(p, "w", encoding="utf-8").write(new)
            changed += 1

print(f"brand color patch applied to {changed} files")

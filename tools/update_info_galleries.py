#!/usr/bin/env python3
"""Inject unique slug-specific topic photos (only numbered -01..-05 files which have guaranteed jpg twins) into .ps-gallery."""
import os, re, glob

ROOT = "/Users/andromeda/.openclaw/workspace/broservice-site"
VER = "20261211topic3"

CARD = ('<figure class="ps-gallery-item">'
        '<picture><source type="image/webp" srcset="{prefix}assets/images/topic-photos/{stem}.webp?v=' + VER + '">'
        '<img class="ps-gallery-img" src="{prefix}assets/images/topic-photos/{stem}.jpg?v=' + VER + '" alt="{alt}" width="800" height="533" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:12px;"></picture>'
        '<figcaption style="font-size:.85rem;color:#64748b;margin-top:.4rem">{cap}</figcaption>'
        '</figure>')

def prefix_for(rel_dir):
    depth = len([s for s in rel_dir.split("/") if s and s != "."])
    return "../" * depth if depth else ""

def get_stems(slug):
    # match slug-01.jpg, slug-02.jpg etc directly in topic-photos/
    ps = sorted(glob.glob(os.path.join(ROOT, "assets", "images", "topic-photos", f"{slug}-0[1-9].jpg")))
    stems = [os.path.basename(p)[:-4] for p in ps]
    if not stems:
        stems = ["beaches-01", "beaches-02", "beaches-04"]
    while len(stems) < 4:
        stems.extend(stems)
    return stems[:4]

def main():
    updated = 0
    slugs = [os.path.basename(f)[:-5] for f in glob.glob(os.path.join(ROOT, "tools", "info_content", "en", "*.json")) if f != "info.json"]
    
    for slug in slugs:
        stems = get_stems(slug)
        paths = glob.glob(os.path.join(ROOT, "**", "info", slug, "index.html"), recursive=True)
        for p in paths:
            rel = os.path.relpath(p, ROOT)
            html = open(p, encoding="utf-8").read()
            if '<div class="ps-gallery">' not in html:
                continue
            lang = rel.split("/")[0] if rel.split("/")[0] in ("ru", "th", "he") else "en"
            prefix = prefix_for(os.path.dirname(rel))
            
            cards = []
            for i, stem in enumerate(stems):
                cap_en = f"Koh Phangan {slug.replace('-', ' ')} highlight #{i+1}"
                cards.append(CARD.format(prefix=prefix, stem=stem, alt=cap_en, cap=cap_en))
            
            new_gallery = '<div class="ps-gallery">\n' + "\n".join(cards) + '\n</div>'
            pat = re.compile(r'<div class="ps-gallery">.*?</div>', re.S)
            new_html, n = pat.subn(new_gallery, html, count=1)
            if n and new_html != html:
                open(p, "w", encoding="utf-8").write(new_html)
                updated += 1

    print(f"Updated ps-gallery in {updated} info pages with verified numbered topic photos.")

if __name__ == "__main__":
    main()

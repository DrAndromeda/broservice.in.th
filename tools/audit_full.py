#!/usr/bin/env python3
"""Full element + image audit for all BroService pages. Local only, no network."""
import os, re, json, hashlib, posixpath
from urllib.parse import urlparse, unquote
from PIL import Image

ROOT = "/Users/andromeda/.openclaw/workspace/broservice-site"
REPORT = os.path.join(ROOT, "tools", "audit_full_report.json")

def collect_html():
    out = []
    for dirpath, dirs, files in os.walk(ROOT):
        rel = os.path.relpath(dirpath, ROOT)
        if rel.split(os.sep)[0] in (".git", "tools", "research", "memory", "deploy"):
            dirs[:] = []
            continue
        if ".git" in dirs: dirs.remove(".git")
        for f in files:
            if f.endswith(".html"):
                out.append(os.path.join(dirpath, f))
    return sorted(out)

IMG_RE = re.compile(r'<img\b[^>]*>', re.I)
SRC_RE = re.compile(r'\bsrc="([^"]+)"')
ALT_RE = re.compile(r'\balt="([^"]*)"')
PIC_RE = re.compile(r'<picture\b[^>]*>(.*?)</picture>', re.I | re.S)

def resolve(page_rel_dir, url):
    """Resolve img url (relative to page dir or site-absolute) to a path under ROOT. Returns (path, exists)."""
    if url.startswith("data:") or url.startswith("http://") or url.startswith("https://"):
        return None, None
    u = unquote(url.split("?")[0].split("#")[0])
    if u.startswith("/"):
        p = os.path.join(ROOT, u.lstrip("/"))
    else:
        p = os.path.normpath(os.path.join(ROOT, page_rel_dir, u))
    return p, os.path.exists(p)

def img_stats(path):
    try:
        with Image.open(path) as im:
            w, h = im.size
            fmt = im.format
        sz = os.path.getsize(path)
        with open(path, "rb") as fh:
            md5 = hashlib.md5(fh.read()).hexdigest()
        return {"w": w, "h": h, "fmt": fmt, "bytes": sz, "md5": md5}
    except Exception as e:
        return {"error": str(e)}

def main():
    pages = collect_html()
    issues = []          # per-page element issues
    img_refs = {}        # abs path -> {"urls": set, "pages": n}
    broken = []          # (page, url)
    page_img_info = []
    dup_content = {}     # md5 -> [paths]

    for p in pages:
        rel = os.path.relpath(p, ROOT)
        rel_dir = os.path.dirname(rel)
        html = open(p, encoding="utf-8", errors="ignore").read()
        pi = {"page": rel}

        title = re.search(r"<title>(.*?)</title>", html, re.I | re.S)
        pi["title_len"] = len(title.group(1).strip()) if title else 0
        if not title: issues.append([rel, "no <title>"])
        h1s = re.findall(r"<h1\b", html, re.I)
        pi["h1"] = len(h1s)
        if len(h1s) != 1: issues.append([rel, f"h1 count = {len(h1s)}"])
        meta = re.search(r'<meta name="description" content="([^"]*)"', html)
        pi["meta_len"] = len(meta.group(1)) if meta else 0
        if not meta: issues.append([rel, "no meta description"])
        if not re.search(r'rel="canonical"', html): issues.append([rel, "no canonical"])
        if html.count("application/ld+json") == 0: issues.append([rel, "no JSON-LD"])
        if "t.me/BroService_kpg_bot" not in html: issues.append([rel, "no Telegram CTA"])
        if "wa.me/+66808705704" not in html: issues.append([rel, "no WhatsApp CTA"])
        words = len(re.findall(r"[A-Za-zА-Яа-яЁё\u0E00-\u0E7F\u0590-\u05FF]{2,}", re.sub(r"<script.*?</script>|<style.*?</style>", " ", html, flags=re.S | re.I)))
        pi["words_approx"] = words
        if words < 400: issues.append([rel, f"thin page: ~{words} words"])
        if "<table" not in html: issues.append([rel, "no <table>"])
        if "<details" not in html and "faq" in html.lower(): issues.append([rel, "FAQ present but no <details> accordion"])

        imgs = IMG_RE.findall(html)
        pi["imgs"] = len(imgs)
        for tag in imgs:
            m = SRC_RE.search(tag)
            if not m: continue
            url = m.group(1)
            alt = ALT_RE.search(tag)
            if not alt or not alt.group(1).strip():
                issues.append([rel, f"img without alt: {url[:80]}"])
            path, exists = resolve(rel_dir, url)
            if exists is False:
                broken.append([rel, url])
            elif path:
                img_refs.setdefault(path, {"urls": set(), "pages": 0})
                img_refs[path]["urls"].add(url)
                img_refs[path]["pages"] += 1
        page_img_info.append(pi)

    # image file audit over referenced images
    img_audit = []
    for path, ref in sorted(img_refs.items()):
        st = img_stats(path)
        st["path"] = os.path.relpath(path, ROOT)
        st["pages"] = ref["pages"]
        img_audit.append(st)
        if "md5" in st:
            dup_content.setdefault(st["md5"], []).append(st["path"])

    dups = {k: v for k, v in dup_content.items() if len(v) > 1}
    lowres = [i for i in img_audit if i.get("w", 9999) < 800 and i.get("fmt") != "SVG"]
    tiny = [i for i in img_audit if i.get("bytes", 10**9) < 8000]

    report = {
        "pages_total": len(pages),
        "element_issues": issues,
        "element_issue_pages": len(set(i[0] for i in issues)),
        "broken_img_refs": broken,
        "unique_referenced_images": len(img_audit),
        "duplicate_content_groups": {k: v for k, v in dups.items()},
        "lowres_lt800w": lowres,
        "tiny_lt8kb": tiny,
        "top_reused_images": sorted(img_audit, key=lambda x: -x.get("pages", 0))[:15],
        "page_info_sample": page_img_info[:5],
    }
    with open(REPORT, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=1)

    print(f"pages: {len(pages)}")
    print(f"element issues: {len(issues)} on {report['element_issue_pages']} pages")
    from collections import Counter
    print(" issue kinds:", Counter(i[1].split(':')[0] for i in issues).most_common(12))
    print(f"broken img refs: {len(broken)}")
    for b in broken[:15]: print("  BROKEN:", b)
    print(f"unique referenced images: {len(img_audit)}")
    print(f"duplicate-content groups: {len(dups)}")
    for k, v in list(dups.items())[:10]: print("  DUP:", v)
    print(f"lowres (<800w) referenced: {len(lowres)}")
    for i in lowres[:15]: print(f"  LOW {i.get('bytes')}B {i.get('w')}x{i.get('h')} {i['path']} pages={i['pages']}")
    print(f"tiny (<8KB) referenced: {len(tiny)}")
    for i in tiny[:15]: print(f"  TINY {i.get('bytes')}B {i.get('w')}x{i.get('h')} {i['path']} pages={i['pages']}")
    print("most reused:")
    for i in report["top_reused_images"][:10]: print(f"  {i['pages']}x {i['path']} {i.get('w')}x{i.get('h')} {i.get('bytes')}B")

if __name__ == "__main__":
    main()

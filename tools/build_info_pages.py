#!/usr/bin/env python3
"""Info-category page builder.

Rebuilds /info/ pages from structured per-page data (tools/info_content/*.json)
while preserving the existing site chrome:
  - the page's own <head> prelude up to (but excluding) the JSON-LD block,
    with title/description/canonical/hreflang normalised,
  - the existing <header>...</header> and <footer>...</body> block verbatim,
and replacing only the <main>...</main> content with a unique article:
  H1 -> Direct Answer -> H2 sections with H3 subsections -> comparison table
  -> visible FAQ (matching FAQPage JSON-LD) -> CTA -> related links.

Usage:
  python3 tools/build_info_pages.py --check          # audit only (no writes)
  python3 tools/build_info_pages.py --pages info/shops/index.html [--pages ...]
  python3 tools/build_info_pages.py --all             # every page that has data

Data file format (tools/info_content/<lang>/<slug>.json):
{
  "title": "...", "description": "...", "h1": "...",
  "direct_answer": ["para1", "para2"],          # 50-90 words for snippets
  "sections": [                                  # >=5 sections, H2 -> H3 -> <p>/<ul>
     {"h2": "...", "paras": ["...", ...], "h3s": [{"h3": "...", "paras": [...], "bullets": [...]}]}
  ],
  "table": {"caption": "...", "head": ["A","B"], "rows": [["..",".."]]},
  "faq": [{"q": "...", "a": "..."}],              # exactly what is rendered + JSON-LD
  "related": [{"href": "../ferries/", "label": "..."}],   # internal links (checked)
  "images": [{"src": "../../assets/images/x.webp", "alt": "...", "caption": "..."}]
}
Words target: >=1500 in <main> for articles, >=800 minimum accepted by audit
but flagged here as thin. The builder refuses to write pages whose <main>
word count is below 800 (or below 1200 when --strict-min 1200 is passed).
"""
import argparse, html, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOMAIN = "https://broservice.in.th"
LANGS = ["en", "ru", "th", "he"]
GENERIC = [
    "Welcome to the comprehensive guide", "What You Need to Know",
    "Advanced Local Perspectives & Practical Guidance", "Need Immediate Assistance?",
    "BroService 2026 Process & Workflow", "Comprehensive Deep-Dive",
    "Everything you need to know about this topic on Koh Phangan updated for 2026",
]
CTA = {
    "en": ("Need help with this?", "Message BroService on Telegram — we answer in English/Russian and help with bookings, urgent requests and local advice on Koh Phangan.", "Open Telegram"),
    "ru": ("Нужна помощь по этой теме?", "Напишите BroService в Telegram — отвечаем по-русски и по-английски, помогаем с бронированием, срочными вопросами и местными советами на Ко Пангане.", "Открыть Telegram"),
    "th": ("ต้องการความช่วยเหลือเรื่องนี้ไหม?", "ส่งข้อความถึง BroService ทาง Telegram — เราตอบเป็นภาษาอังกฤษและรัสเซีย ช่วยจองบริการ คำขอเร่งด่วน และให้คำแนะนำในท้องถิ่นบนเกาะพะงัน", "เปิด Telegram"),
    "he": ("צריכים עזרה בנושא?", "שלחו הודעה ל-BroService בטלגרם — אנו עונים באנגלית וברוסית ועוזרים בהזמנות, בקשות דחופות וייעוץ מקומי בקו פנגן.", "פתח טלגרם"),
}
UI = {
    "en": dict(hub="Info Hub", direct="Quick Answer", faq="Frequently Asked Questions", table="Comparison", related="Related guides", toc="On this page"),
    "ru": dict(hub="Инфо-хаб", direct="Краткий ответ", faq="Частые вопросы", table="Сравнение", related="Связанные руководства", toc="На этой странице"),
    "th": dict(hub="ศูนย์ข้อมูล", direct="คำตอบโดยย่อ", faq="คำถามที่พบบ่อย", table="การเปรียบเทียบ", related="คู่มือที่เกี่ยวข้อง", toc="ในหน้านี้"),
    "he": dict(hub="מרכז מידע", direct="תשובה קצרה", faq="שאלות נפוצות", table="השוואה", related="מדריכים קשורים", toc="בעמוד זה"),
}


def esc(s):
    return html.escape(str(s), quote=True)


def slug_of(rel):
    p = rel.replace("\\", "/")
    parts = [x for x in p.split("/") if x]
    if parts[-1] == "index.html":
        parts = parts[:-1]
    return parts[-1] if parts else ""


def lang_of(rel):
    parts = rel.replace("\\", "/").split("/")
    return parts[0] if parts and parts[0] in ("ru", "th", "he") else "en"


def url_path(rel):
    p = rel.replace("\\", "/")
    if p.endswith("/index.html"):
        p = p[: -len("/index.html")] + "/"
    elif p == "index.html":
        p = "/"
    else:
        p = "/" + p
    if not p.startswith("/"):
        p = "/" + p
    return p


def main_words(doc):
    m = re.search(r"<main\b[^>]*>(.*?)</main>", doc, re.S | re.I)
    body = m.group(1) if m else ""
    body = re.sub(r"<script.*?</script>|<style.*?</style>", " ", body, flags=re.S | re.I)
    return len(html.unescape(re.sub(r"<[^>]+>", " ", body)).split())


def render_article(data, lang, rel):
    ui = UI[lang]
    out = ['<div class="wrap" style="padding: 30px 15px; text-align: left;">']
    if slug_of(rel) != "info":
        out.append('<div class="mb-6"><a href="../" class="text-xs font-bold text-emerald-600 hover:underline">← ' + esc(ui["hub"]) + "</a></div>")
    out.append('<article class="bg-white rounded-3xl border border-slate-200 shadow-sm p-8 sm:p-12 mb-10">')
    out.append(f'<h1 class="text-3xl sm:text-4xl font-black text-slate-900 tracking-tight mb-4">{esc(data["h1"])}</h1>')
    out.append('<div class="bg-emerald-50 border-l-4 border-emerald-600 p-6 rounded-2xl mb-8 shadow-sm">')
    out.append(f'<h2 style="font-size:1.15rem" class="text-lg font-bold text-emerald-900 mb-2">⚡ {esc(ui["direct"])}</h2>')
    for para in data.get("direct_answer", []):
        out.append(f'<p class="text-emerald-800 text-base leading-relaxed mb-2">{esc(para)}</p>')
    out.append("</div>")
    # TOC
    if data.get("sections"):
        out.append(f'<nav class="toc" aria-label="{esc(ui["toc"])}"><h2 style="font-size:1.1rem">{esc(ui["toc"])}</h2><ul class="list-disc pl-5 space-y-1">')
        for i, s in enumerate(data["sections"], 1):
            out.append(f'<li><a href="#s{i}">{esc(s["h2"])}</a></li>')
        out.append("</ul></nav>")
    img_i = 0
    images = data.get("images", [])
    for i, s in enumerate(data["sections"], 1):
        out.append(f'<section id="s{i}"><h2 class="text-xl font-bold text-slate-900 mt-8 mb-3">{esc(s["h2"])}</h2>')
        for para in s.get("paras", []):
            out.append(f'<p class="text-slate-700 leading-relaxed mb-4">{esc(para)}</p>')
        for sub in s.get("h3s", []):
            out.append(f'<h3 class="text-lg font-bold text-slate-900 mt-6 mb-2">{esc(sub["h3"])}</h3>')
            for para in sub.get("paras", []):
                out.append(f'<p class="text-slate-700 leading-relaxed mb-4">{esc(para)}</p>')
            if sub.get("bullets"):
                out.append('<ul class="list-disc pl-5 space-y-2 mb-4">')
                for b in sub["bullets"]:
                    out.append(f"<li>{esc(b)}</li>")
                out.append("</ul>")
        if img_i < len(images):
            im = images[img_i]; img_i += 1
            out.append(f'<figure class="my-6"><img src="{esc(im["src"])}" alt="{esc(im.get("alt",""))}" loading="lazy" style="width:100%;height:auto;border-radius:12px;">')
            if im.get("caption"):
                out.append(f'<figcaption style="font-size:.85rem;color:#64748b;margin-top:.4rem">{esc(im["caption"])}</figcaption>')
            out.append("</figure>")
        out.append("</section>")
    table = data.get("table")
    if table:
        out.append(f'<h2 class="text-xl font-bold text-slate-900 mt-10 mb-3">{esc(table.get("caption") or ui["table"])}</h2>')
        out.append('<div style="overflow-x:auto"><table style="width:100%;border-collapse:collapse;background:#fff;border-radius:8px;overflow:hidden;box-shadow:0 1px 3px rgba(0,0,0,.1)">')
        out.append('<thead><tr style="background:#e88800;color:#fff">')
        for h in table["head"]:
            out.append(f'<th style="padding:10px;text-align:left">{esc(h)}</th>')
        out.append("</tr></thead><tbody>")
        for row in table["rows"]:
            out.append("<tr>" + "".join(f'<td style="padding:9px 10px;border-top:1px solid #f1f5f9">{esc(c)}</td>' for c in row) + "</tr>")
        out.append("</tbody></table></div>")
    faq = data.get("faq", [])
    if faq:
        out.append('<section class="faq">')
        out.append(f'<h2 class="text-xl font-bold text-slate-900 mt-10 mb-3">{esc(ui["faq"])}</h2>')
        for item in faq:
            out.append(f'<details><summary>{esc(item["q"])}</summary><div class="faq-answer"><p>{esc(item["a"])}</p></div></details>')
        out.append("</section>")
    # CTA
    cta_t, cta_b, cta_btn = CTA[lang]
    out.append('<div class="my-10 p-6 bg-slate-50 rounded-2xl border border-slate-200">')
    out.append(f'<h2 style="font-size:1.2rem" class="text-xl font-bold text-slate-900 mb-2">{esc(cta_t)}</h2>')
    out.append(f'<p class="text-slate-700 mb-4">{esc(cta_b)}</p>')
    out.append(f'<a href="https://t.me/BroService_kpg_bot" target="_blank" rel="noopener" class="inline-flex items-center gap-2 bg-[#e88800] text-white font-bold px-6 py-3 rounded-full shadow hover:bg-[#c47000] transition">✈️ {esc(cta_btn)} @BroService_kpg_bot</a>')
    out.append(f' <a href="https://wa.me/+66808705704" target="_blank" rel="noopener" class="inline-flex items-center gap-2 bg-white text-slate-800 font-bold px-6 py-3 rounded-full border border-slate-300 shadow-sm hover:bg-slate-50 transition">WhatsApp</a>')
    out.append("</div>")
    related = data.get("related", [])
    if related:
        out.append(f'<h2 style="font-size:1.15rem" class="text-lg font-bold text-slate-900 mt-8 mb-3">{esc(ui["related"])}</h2><ul class="list-disc pl-5 space-y-2">')
        for r in related:
            out.append(f'<li><a href="{esc(r["href"])}">{esc(r["label"])}</a></li>')
        out.append("</ul>")
    out.append("</article></div>")
    return "\n".join(out)


def faq_jsonld(faq):
    if not faq:
        return ""
    entities = []
    for item in faq:
        entities.append({"@type": "Question", "name": item["q"], "acceptedAnswer": {"@type": "Answer", "text": item["a"]}})
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": entities}, ensure_ascii=False) + "</script>\n"


def article_jsonld(data, rel, lang):
    canon = DOMAIN + url_path(rel)
    obj = {"@context": "https://schema.org", "@type": "Article", "headline": data["h1"], "description": data.get("description", ""), "inLanguage": lang, "mainEntityOfPage": {"@type": "WebPage", "@id": canon}, "author": {"@type": "Organization", "name": "BroService", "url": DOMAIN + "/"}}
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>\n"


def normalize_relative_links(html_text, rel):
    """Fix relative links in the preserved root-authored chrome.

    The header/footer were authored for site-root pages, so links such as
    ``ac-service-koh-phangan/`` and ``./info/`` resolve incorrectly from
    ``info/<slug>/`` (they need two more ``../``) or from ``ru/info/<slug>/``
    (three).  Links inside the freshly rendered article (related guides such as
    ``../visa-assistance/``, hub back-link ``../``, TOC anchors, images) are
    already correct relative to the page and must NOT be re-anchored.  So this
    rewrites hrefs only inside <header> and <footer>, prefixing the missing
    number of ``../`` segments, and leaves everything else untouched.
    """
    page_dir = str(Path(rel).parent)  # e.g. info/visas or info
    depth = len([x for x in page_dir.split("/") if x and x != "."])
    if depth == 0:
        return html_text
    pad = "../" * depth

    def repl(m):
        quote, href = m.group(1), m.group(2)
        if href.startswith(("http", "//", "mailto:", "tel:", "data:", "javascript:", "#")):
            return m.group(0)
        clean = href
        while clean.startswith("../"):
            clean = clean[3:]
        if clean == ".":
            clean = ""
        elif clean.startswith("./"):
            clean = clean[2:]
        if clean.startswith("/"):
            return m.group(0)
        new_href = "./" if href == "./" else pad + clean
        return f'href={quote}{new_href}{quote}'

    def fix_block(block):
        return re.sub(r"href=([\"'])(.*?)\1", repl, block)

    html_text = re.sub(r"(<header\b.*?</header>)", lambda m: fix_block(m.group(1)), html_text, flags=re.S | re.I)
    html_text = re.sub(r"(<footer\b.*?</body>)", lambda m: fix_block(m.group(1)), html_text, flags=re.S | re.I)
    return html_text

def rebuild(rel, data):
    path = ROOT / rel
    src = path.read_text(encoding="utf-8")
    lang = lang_of(rel)
    direction = ' dir="rtl"' if lang == "he" else ""
    # header + footer from the current file (verbatim chrome)
    hm = re.search(r"<header\b.*?</header>", src, re.S | re.I)
    fm = re.search(r"<footer\b.*?</body>", src, re.S | re.I)
    if not hm or not fm:
        raise ValueError(f"{rel}: chrome header/footer not found")
    header, footer = hm.group(0), fm.group(0)
    slug = slug_of(rel)
    prefix = "" if lang == "en" else "/" + lang
    hub_rel = "index.html" if slug == "info" else f"{'' if lang=='en' else lang+'/' }info/{slug}/index.html"
    canon_path = url_path(hub_rel)
    canon = DOMAIN + canon_path
    alt_links = []
    for l in LANGS:
        p = "" if l == "en" else "/" + l
        dest = "/info/" if slug == "info" else f"/info/{slug}/"
        alt_links.append(f'<link rel="alternate" hreflang="{l}" href="{DOMAIN}{p}{dest}">')
    alt_links.append(f'<link rel="alternate" hreflang="x-default" href="{DOMAIN}{"/info/" if slug=="info" else f"/info/{slug}/"}">')
    # css assets are referenced relatively in the old files (e.g. ../../assets/...).
    # Keep them by reusing the first stylesheet <link>s / <style> already in head:
    head_old = re.search(r"<head>(.*?)</head>", src, re.S | re.I).group(1)
    style_match = re.search(r"<style>.*?</style>", head_old, re.S | re.I)
    style_block = style_match.group(0) if style_match else ""
    css_links = "".join(re.findall(r'<link[^>]+rel="stylesheet"[^>]*>', head_old))
    icon_link = "".join(re.findall(r'<link[^>]+rel="icon"[^>]*>', head_old))
    # Assets in the old <head> are relative to a different depth; re-anchor them.
    _depth = len([x for x in str(Path(rel).parent).split("/") if x and x != "."])
    _pad = "../" * _depth
    def _fix_asset(m):
        href = m.group(2)
        if href.startswith(("http", "//", "data:")):
            return m.group(0)
        clean = href
        while clean.startswith("../"):
            clean = clean[3:]
        if clean.startswith("./"):
            clean = clean[2:]
        return m.group(0).replace(href, _pad + clean, 1)
    css_links = re.sub(r"href=([\"\'])(.*?)\1", _fix_asset, css_links)
    icon_link = re.sub(r"href=([\"\'])(.*?)\1", _fix_asset, icon_link)
    generic_css = css_links or f'<link rel="stylesheet" href="{_pad}assets/css/common.css">'
    hub_path = "/ru/info/" if lang == "ru" else "/th/info/" if lang == "th" else "/he/info/" if lang == "he" else "/info/"
    head = f"""<!DOCTYPE html>
<html lang="{lang}"{direction}>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=5.0">
<title>{esc(data['title'])}</title>
<meta name="description" content="{esc(data.get('description',''))}">
<meta name="robots" content="index,follow">
{icon_link}
{style_block}
{generic_css}
<link rel="canonical" href="{canon}">
{chr(10).join(alt_links)}
{article_jsonld(data, hub_rel, lang)}{faq_jsonld(data.get("faq", []))}</head>
<body>
"""
    # normalise language switch inside header: keep as-is (chrome has its own links)
    doc = head + header + "\n<main id=\"content\">\n" + render_article(data, lang, rel) + "\n</main>\n" + footer
    doc = normalize_relative_links(doc, rel)
    if not doc.rstrip().endswith("</html>"):
        doc = doc.rstrip() + "\n</html>\n"
    return doc


def load_data(rel):
    lang, slug = lang_of(rel), slug_of(rel)
    f = ROOT / "tools" / "info_content" / lang / f"{slug}.json"
    if not f.exists():
        return None
    return json.loads(f.read_text(encoding="utf-8"))


def check_page(rel, doc, data):
    problems = []
    w = main_words(doc)
    body = re.sub(r"<script.*?</script>|<style.*?</style>", "", doc, flags=re.S)
    if len(re.findall(r"<h1\b", body)) != 1:
        problems.append("h1 count != 1")
    if 'id="s1"' not in doc and data.get("sections"):
        problems.append("missing section anchors")
    for g in GENERIC:
        if g.lower() in html.unescape(re.sub(r"<[^>]+>", " ", body)).lower():
            problems.append(f"generic phrase present: {g[:40]}")
    # heading skips inside main
    m = re.search(r"<main\b[^>]*>(.*?)</main>", doc, re.S | re.I)
    lv = [int(x) for x in re.findall(r"<h([1-6])\b", m.group(1) if m else "")]
    if any(b - a > 1 for a, b in zip(lv, lv[1:])):
        problems.append(f"heading skip {lv[:12]}")
    return problems, w


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pages", nargs="*", default=[])
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--strict-min", type=int, default=1200)
    args = ap.parse_args()

    if args.all:
        pages = []
        for lang in LANGS:
            d = ROOT / "tools" / "info_content" / lang
            if d.exists():
                for f in sorted(d.glob("*.json")):
                    slug = f.stem
                    rel = f"info/{slug}/index.html" if lang == "en" else f"{lang}/info/{slug}/index.html"
                    if slug == "info":
                        rel = "info/index.html" if lang == "en" else f"{lang}/info/index.html"
                    pages.append(rel)
    else:
        pages = args.pages

    failures = 0
    for rel in pages:
        data = load_data(rel)
        if data is None:
            print(f"SKIP(no data) {rel}")
            failures += 1
            continue
        path = ROOT / rel
        if not path.exists():
            print(f"MISSING FILE {rel}")
            failures += 1
            continue
        doc = rebuild(rel, data)
        problems, words = check_page(rel, doc, data)
        status = "OK " if not problems and words >= args.strict_min else "FAIL"
        if problems or words < args.strict_min:
            failures += 1
        print(f"{status} {rel} words={words} problems={problems or '-'}")
        # link existence for related + images
        for r in data.get("related", []):
            href = r["href"]
            if href.startswith(("http", "mailto:", "tel:", "#")):
                continue
            target = (path.parent / href)
            fs = target / "index.html" if target.is_dir() or str(target).endswith(("/", "\\")) else target
            if not fs.exists():
                print(f"  BROKEN related {href} -> {fs}")
                failures += 1
        for im in data.get("images", []):
            src = im["src"]
            if src.startswith("http"):
                continue
            if not (ROOT / src.replace("../../", "", 1) if src.startswith("../../") else path.parent / src).exists() and not (ROOT / re.sub(r"^(\.\./)+", "", src)).exists():
                print(f"  IMAGE not found under root: {src}")
        if not args.check and not problems and words >= args.strict_min:
            path.write_text(doc, encoding="utf-8")
            print(f"  wrote {rel}")
    print("done, failures =", failures)
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()

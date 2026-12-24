#!/usr/bin/env python3
"""Build BroService Info page: DJ Equipment Rental Koh Phangan (4 languages)."""
import json, html, re, os, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOMAIN = "https://broservice.in.th"
LANGS = ["en", "ru", "th", "he"]
SLUG = "dj-equipment-rental-koh-phangan"
ASSET_V = "20261225a"
CHROME_SLUG = "4-20-project"

T = {
 "en": dict(home="Home", hub="Info Hub", quote="Check Availability", whatsapp="WhatsApp",
   form_name="Name", form_wa="WhatsApp", form_date="Event date", form_loc="Event location", form_dur="Rental duration",
   form_eq="Equipment required", form_spk="Number of speakers", form_type="Event type", form_del="Delivery required",
   form_notes="Additional requirements", submit="Check Availability / Request a Quote",
   form_note="The form prepares your request and opens WhatsApp with the details by default — or copy the text to Telegram.",
   sent="Request ready — press Send in WhatsApp, or copy the text to Telegram.",
   delivery_yes="Yes, delivery needed", delivery_no="No, pickup", event_placeholder="Party, villa, wedding...",
   template="DJ equipment request — Name: {name}; WhatsApp: {whatsapp}; Event date: {event_date}; Location: {event_location}; Rental duration: {rental_duration}; Equipment: {equipment}; Speakers: {speakers}; Event type: {event_type}; Delivery: {delivery}; Notes: {notes}"),
 "ru": dict(home="Главная", hub="Инфо-хаб", quote="Проверить доступность", whatsapp="WhatsApp",
   form_name="Имя", form_wa="WhatsApp", form_date="Дата мероприятия", form_loc="Место мероприятия", form_dur="Срок аренды",
   form_eq="Нужное оборудование", form_spk="Количество колонок", form_type="Тип мероприятия", form_del="Нужна доставка",
   form_notes="Дополнительные пожелания", submit="Проверить доступность / запросить смету",
   form_note="Форма подготовит заявку и откроет WhatsApp с деталями — или скопируйте текст в Telegram.",
   sent="Заявка готова — нажмите «Отправить» в WhatsApp или скопируйте текст в Telegram.",
   delivery_yes="Да, нужна доставка", delivery_no="Нет, самовывоз", event_placeholder="Вечеринка, вилла, свадьба...",
   template="Заявка на аренду DJ-оборудования — Имя: {name}; WhatsApp: {whatsapp}; Дата: {event_date}; Место: {event_location}; Срок: {rental_duration}; Оборудование: {equipment}; Колонок: {speakers}; Тип мероприятия: {event_type}; Доставка: {delivery}; Пожелания: {notes}"),
 "th": dict(home="หน้าหลัก", hub="ศูนย์ข้อมูล", quote="ตรวจสอบคิวว่าง", whatsapp="WhatsApp",
   form_name="ชื่อ", form_wa="WhatsApp", form_date="วันที่จัดงาน", form_loc="สถานที่จัดงาน", form_dur="ระยะเวลาเช่า",
   form_eq="อุปกรณ์ที่ต้องการ", form_spk="จำนวนลำโพง", form_type="ประเภทงาน", form_del="ต้องการจัดส่ง",
   form_notes="ความต้องการเพิ่มเติม", submit="ตรวจสอบคิวว่าง / ขอใบเสนอราคา",
   form_note="ฟอร์มจะเตรียมคำขอและเปิด WhatsApp พร้อมรายละเอียด หรือคัดลอกข้อความไปที่ Telegram",
   sent="คำขอพร้อมแล้ว — กดส่งใน WhatsApp หรือคัดลอกข้อความไปที่ Telegram",
   delivery_yes="ใช่ ต้องการจัดส่ง", delivery_no="ไม่รับเอง", event_placeholder="ปาร์ตี้ วิลล่า งานแต่ง...",
   template="คำขอเช่าอุปกรณ์ DJ — ชื่อ: {name}; WhatsApp: {whatsapp}; วันที่: {event_date}; สถานที่: {event_location}; ระยะเวลา: {rental_duration}; อุปกรณ์: {equipment}; ลำโพง: {speakers}; ประเภทงาน: {event_type}; จัดส่ง: {delivery}; หมายเหตุ: {notes}"),
 "he": dict(home="דף הבית", hub="מרכז מידע", quote="בדקו זמינות", whatsapp="WhatsApp",
   form_name="שם", form_wa="WhatsApp", form_date="תאריך האירוע", form_loc="מקום האירוע", form_dur="משך השכרה",
   form_eq="ציוד נדרש", form_spk="מספר רמקולים", form_type="סוג אירוע", form_del="נדרש משלוח",
   form_notes="דרישות נוספות", submit="בדקו זמינות / בקשו הצעת מחיר",
   form_note="הטופס מכין את הבקשה ופותח WhatsApp עם הפרטים — או העתיקו את הטקסט לטלגרם.",
   sent="הבקשה מוכנה — לחצו שלח ב-WhatsApp, או העתיקו את הטקסט לטלגרם.",
   delivery_yes="כן, נדרש משלוח", delivery_no="לא, איסוף עצמי", event_placeholder="מסיבה, וילה, חתונה...",
   template="בקשת השכרת ציוד DJ — שם: {name}; WhatsApp: {whatsapp}; תאריך: {event_date}; מקום: {event_location}; משך: {rental_duration}; ציוד: {equipment}; רמקולים: {speakers}; סוג אירוע: {event_type}; משלוח: {delivery}; הערות: {notes}"),
}

def esc(s): return html.escape(str(s), quote=True)
def rel_page(lang): return f"info/{SLUG}/index.html" if lang == "en" else f"{lang}/info/{SLUG}/index.html"
def url_path(lang): return f"/info/{SLUG}/" if lang == "en" else f"/{lang}/info/{SLUG}/"
def pre(lang): return "../../" if lang == "en" else "../../../"

def lang_url(lang, to_lang):
    from_dir = f"info/{SLUG}" if lang == "en" else f"{lang}/info/{SLUG}"
    to_dir = f"info/{SLUG}" if to_lang == "en" else f"{to_lang}/info/{SLUG}"
    r = os.path.relpath(to_dir, from_dir).replace(os.sep, "/")
    return "./" if r == "." else r + "/"

def link_to(lang, kind, slug):
    base = "" if lang == "en" else f"{lang}/"
    if kind == "root": target = f"{base}{slug}"
    elif kind == "info" and slug: target = f"{base}info/{slug}"
    elif kind == "info": target = f"{base}info"
    else: target = f"{base}{slug}"
    from_dir = f"info/{SLUG}" if lang == "en" else f"{lang}/info/{SLUG}"
    r = os.path.relpath(target, from_dir).replace(os.sep, "/")
    return "./" if r == "." else r + "/"

def chrome(lang):
    rel = f"info/{CHROME_SLUG}/index.html" if lang == "en" else f"{lang}/info/{CHROME_SLUG}/index.html"
    try:
        src = subprocess.check_output(["git", "show", f"HEAD:{rel}"], cwd=str(ROOT)).decode("utf-8")
    except Exception:
        src = (ROOT / rel).read_text(encoding="utf-8")
    header = re.search(r"<header\b.*?</header>", src, re.S).group(0)
    footer = re.search(r"<footer\b.*?</footer>", src, re.S).group(0)
    styles = re.findall(r"<style[^>]*>.*?</style>", src, re.S)
    return header, footer, "\n".join(styles)

def adapt_header(header, lang):
    def mk(active_cls):
        return " ".join(f'<a href="{lang_url(lang,l)}"' + (f' class="{active_cls}"' if l == lang else "") + f'>{l.upper()}</a>' for l in LANGS)
    header = re.sub(r'(<div class="drawer-lang"[^>]*>).*?(</div>)', lambda m: m.group(1)+mk("active-lang")+m.group(2), header, count=1, flags=re.S)
    header = re.sub(r'(<div class="lang-switch"[^>]*>).*?(</div>)', lambda m: m.group(1)+mk("active")+m.group(2), header, count=1, flags=re.S)
    # active item in this template points to "./" (self) — point it to the site home instead
    home = pre(lang) if lang != "en" else "../../"
    # robust: compute rel to root
    h = header
    def fix_active(m):
        return m.group(0).replace('href="./"', f'href="{home}"')
    h = re.sub(r'<li[^>]*class="active"[^>]*>.*?</li>', fix_active, h, flags=re.S)
    return h

def head(data, lang):
    t = T[lang]; canon = DOMAIN + url_path(lang)
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{DOMAIN + url_path(l)}">' for l in LANGS)
    og = DOMAIN + "/" + data["og_image"]
    ld = []
    ld.append({"@context": "https://schema.org", "@type": "Organization", "name": "BroService", "url": DOMAIN + "/"})
    ld.append({"@context": "https://schema.org", "@type": "Service", "name": data["h1"], "serviceType": data.get("service_type", data["h1"]),
               "description": data["description"], "url": canon,
               "areaServed": {"@type": "Place", "name": "Koh Phangan, Surat Thani, Thailand"},
               "provider": {"@type": "Organization", "name": "BroService", "url": DOMAIN + "/"}})
    ld.append({"@context": "https://schema.org", "@type": "WebPage", "name": data["title"], "description": data["description"], "url": canon, "inLanguage": lang})
    hub_url = DOMAIN + ("/info/" if lang == "en" else f"/{lang}/info/")
    ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": t["home"], "item": DOMAIN + "/"},
        {"@type": "ListItem", "position": 2, "name": t["hub"], "item": hub_url},
        {"@type": "ListItem", "position": 3, "name": data["h1"], "item": canon}]})
    faq = []
    for b in data.get("blocks", []):
        if b.get("type") == "faq": faq += b.get("items", [])
    if faq:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q["q"], "acceptedAnswer": {"@type": "Answer", "text": q["a"]}} for q in faq]})
    lds = "\n".join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + "</script>" for x in ld)
    css = (f'<link rel="stylesheet" href="{pre(lang)}assets/css/common-mobfix21.css?v=20261215singlerim1">'
           f'<link rel="stylesheet" href="{pre(lang)}assets/css/bs-agency4.css?v=20261213nosticky">'
           f'<link rel="stylesheet" href="{pre(lang)}assets/css/bs-420-features.css?v=20261214cta">'
           f'<link rel="stylesheet" href="{pre(lang)}assets/css/bs-container-fix.css">'
           f'<link rel="stylesheet" href="{pre(lang)}assets/css/bs-mainbg.css">'
           f'<link rel="stylesheet" href="{pre(lang)}assets/css/bs-typography-polish.css">'
           f'<link rel="stylesheet" href="{pre(lang)}assets/css/bs-yoga-page.css?v=20261225d">'
           f'<link rel="stylesheet" href="{pre(lang)}assets/css/bs-dj-page.css?v={ASSET_V}">')
    return f'''<!DOCTYPE html>
<html lang="{lang}"{' dir="rtl"' if lang == "he" else ""}>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=5.0">
<title>{esc(data["title"])}</title>
<meta name="description" content="{esc(data["description"])}">
<meta name="robots" content="index,follow">
<link rel="icon" href="{pre(lang)}assets/images/favicon.ico">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Open+Sans:wght@300;400;600;700&display=swap" rel="stylesheet">
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{esc(data["title"])}">
<meta property="og:description" content="{esc(data["description"])}">
<meta property="og:type" content="article">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{og}">
<meta property="og:site_name" content="BroService.in.th">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(data["title"])}">
<meta name="twitter:description" content="{esc(data["description"])}">
<meta name="twitter:image" content="{og}">
{alts}
{lds}
{css}
</head>'''

def pic(src, alt, lang, cls="", eager=False):
    p = pre(lang)
    if src.endswith(".svg"):
        return f'<img class="{cls}" src="{p}{src}?v={ASSET_V}" alt="{esc(alt)}" title="{esc(alt)}" loading="{"eager" if eager else "lazy"}" decoding="async">'
    return f'<picture><source srcset="{p}{src.rsplit(".",1)[0]}.webp?v={ASSET_V}" type="image/webp"><img class="{cls}" src="{p}{src}?v={ASSET_V}" alt="{esc(alt)}" title="{esc(alt)}" loading="{"eager" if eager else "lazy"}" decoding="async"></picture>'

def render_block(b, lang, t):
    p = pre(lang); typ = b.get("type"); out = []
    if typ == "section":
        out.append(f'<section class="yg-section" id="{esc(b.get("id",""))}"><h2>{esc(b["h2"])}</h2>')
        out += [f"<p>{esc(x)}</p>" for x in b.get("paras", [])]
        if b.get("bullets"):
            out.append('<ul class="yg-list">' + "".join(f"<li>{esc(x)}</li>" for x in b["bullets"]) + "</ul>")
        out.append("</section>")
    elif typ == "cards":
        cols = "yg-grid-styles" if b.get("cols") == 2 else ""
        out.append(f'<section class="yg-section" id="{esc(b.get("id",""))}"><h2>{esc(b["h2"])}</h2>')
        if b.get("intro"): out.append(f'<p>{esc(b["intro"])}</p>')
        out.append(f'<div class="yg-grid {cols}">')
        for it in b.get("items", []):
            img = it.get("img")
            im = f'<div class="yg-style-img">{pic(img, it.get("img_alt", it["title"]), lang)}</div>' if img else ""
            out.append(f'<article class="yg-card yg-style">{im}<h3>{esc(it["title"])}</h3><p>{esc(it.get("desc",""))}</p>' +
                       (f'<p class="yg-meta">{esc(it["meta"])}</p>' if it.get("meta") else "") + "</article>")
        out.append("</div></section>")
    elif typ == "steps":
        out.append(f'<section class="yg-section" id="{esc(b.get("id",""))}"><h2>{esc(b["h2"])}</h2>')
        if b.get("intro"): out.append(f'<p>{esc(b["intro"])}</p>')
        out.append('<ol class="yg-steps">' + "".join(
            f'<li class="yg-step"><span class="yg-step-n">{i}</span><h3>{esc(x["t"])}</h3><p>{esc(x["d"])}</p></li>'
            for i, x in enumerate(b.get("items", []), 1)) + "</ol></section>")
    elif typ == "table":
        out.append(f'<section class="yg-section" id="{esc(b.get("id",""))}"><h2>{esc(b["h2"])}</h2><div class="yg-table-wrap"><table class="yg-table"><thead><tr>')
        out.append("".join(f"<th>{esc(h)}</th>" for h in b["head"]) + "</tr></thead><tbody>")
        for row in b["rows"]:
            out.append("<tr>" + "".join(f'<td data-label="{esc(b["head"][j])}">{esc(c)}</td>' for j, c in enumerate(row)) + "</tr>")
        out.append(f'</tbody></table></div><p class="yg-note">{esc(b.get("note",""))}</p></section>')
    elif typ == "faq":
        out.append(f'<section class="yg-section" id="{esc(b.get("id",""))}"><h2>{esc(b["h2"])}</h2>')
        out += [f'<details class="yg-faq"><summary>{esc(x["q"])}</summary><div><p>{esc(x["a"])}</p></div></details>' for x in b.get("items", [])]
        out.append("</section>")
    elif typ == "form":
        out.append(f'''<section class="yg-section" id="{esc(b.get("id","booking"))}"><h2>{esc(b.get("h2","Contact & Booking"))}</h2>
<form class="yg-form" id="djForm" data-template="{esc(t["template"])}" data-sent="{esc(t["sent"])}" novalidate>
  <label>{esc(t["form_name"])}<input name="name" type="text" required></label>
  <label>{esc(t["form_wa"])}<input name="whatsapp" type="text" required></label>
  <label>{esc(t["form_date"])}<input name="event_date" type="date"></label>
  <label>{esc(t["form_loc"])}<input name="event_location" type="text" placeholder="{esc(t["event_placeholder"])}"></label>
  <label>{esc(t["form_dur"])}<input name="rental_duration" type="text" placeholder="1 day, weekend, 1 week..."></label>
  <label>{esc(t["form_eq"])}<input name="equipment" type="text" placeholder="Controller, mixer, PA..."></label>
  <label>{esc(t["form_spk"])}<input name="speakers" type="number" min="0" value="2"></label>
  <label>{esc(t["form_type"])}<select name="event_type"><option value="">—</option><option>Private party</option><option>Villa party</option><option>Beach event</option><option>Bar / restaurant</option><option>Club / nightlife</option><option>Wedding</option><option>Corporate event</option><option>Retreat / festival</option></select></label>
  <label>{esc(t["form_del"])}<select name="delivery"><option value="">—</option><option>{esc(t["delivery_yes"])}</option><option>{esc(t["delivery_no"])}</option></select></label>
  <label class="yg-full">{esc(t["form_notes"])}<textarea name="notes" rows="3"></textarea></label>
  <div class="yg-full"><button type="submit" class="yg-btn yg-btn-primary">{esc(t["submit"])}</button></div>
</form>
<p class="yg-note">{esc(t["form_note"])}</p><div class="yg-form-result" id="djResult" hidden></div></section>''')
    elif typ == "related":
        items = "".join(f'<li><a href="{esc(link_to(lang, r["kind"], r.get("slug","")))}">{esc(r["label"])}</a></li>' for r in b.get("items", []))
        out.append(f'<section class="yg-section" id="{esc(b.get("id","related"))}"><h2>{esc(b["h2"])}</h2><ul class="yg-list">{items}</ul></section>')
    return "".join(out)

def render(data, lang):
    t = T[lang]; d = data
    hi = d["hero_image"]
    crumb = f'<a href="{pre(lang)}">{esc(t["home"])}</a> › <a href="../">{esc(t["hub"])}</a> › <span aria-current="page">{esc(d["h1"])}</span>'
    stats = "".join(f'<div class="yg-stat"><div class="yg-stat-v">{esc(s["v"])}</div><div class="yg-stat-k">{esc(s["k"])}</div></div>' for s in d.get("stats", []))
    blocks = "".join(render_block(b, lang, t) for b in d.get("blocks", []))
    return f'''
<nav class="breadcrumbs" aria-label="Breadcrumb"><div class="container">{crumb}</div></nav>
<main id="content"><div class="container yg-wrap">
<section class="yg-hero">
  <div class="yg-hero-media">{pic(hi["src"], hi.get("alt",""), lang, "yg-hero-img", eager=True)}<div class="yg-cap">{esc(hi.get("caption",""))}</div></div>
  <div class="yg-hero-copy"><div class="hero-pill"><span class="pulse-dot"></span> {esc(t["hub"])}</div>
    <h1 class="gradient-h1">{esc(d["h1"])}</h1><p class="yg-lead">{esc(d["lead"])}</p>
    <div class="yg-cta-row"><a class="yg-btn yg-btn-primary" href="#booking">{esc(t["quote"])}</a>
      <a class="yg-btn yg-btn-wa" href="https://wa.me/66808705704" target="_blank" rel="noopener">{esc(t["whatsapp"])}</a></div>
  </div>
</section>
<div class="direct-answer-box"><p>{esc(d.get("direct",""))}</p></div>
<div class="yg-stats">{stats}</div>
{blocks}
</div></main>'''

def main():
    only = sys.argv[1] if len(sys.argv) > 1 else None
    for lang in LANGS:
        if only and lang != only: continue
        f = ROOT / "tools" / "dj_content" / f"{lang}.json"
        if not f.exists(): print("missing", f); continue
        d = json.loads(f.read_text(encoding="utf-8"))
        h, ft, st = chrome(lang)
        h = adapt_header(h, lang)
        doc = head(d, lang) + f"\n<body>\n{h}\n" + render(d, lang) + f'\n{ft}\n<script src="{pre(lang)}assets/js/bs-dj-form.js?v={ASSET_V}" defer></script>\n</body>\n</html>'
        if st and st not in doc: doc = doc.replace("</head>", st + "\n</head>", 1)
        out = ROOT / rel_page(lang); out.parent.mkdir(parents=True, exist_ok=True); out.write_text(doc, encoding="utf-8")
        print("wrote", rel_page(lang), len(doc))

if __name__ == "__main__":
    main()

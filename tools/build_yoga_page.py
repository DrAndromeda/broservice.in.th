#!/usr/bin/env python3
"""Build the BroService Private Yoga Koh Phangan page (4 languages).
Content: tools/yoga_content/<lang>.json. Chrome: git HEAD of the current page.
"""
import json, html, re, os, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOMAIN = "https://broservice.in.th"
LANGS = ["en", "ru", "th", "he"]
SLUG = "private-yoga-koh-phangan"
ASSET_V = "20261225d"

T = {
 "en": dict(home="Home", quote="Book a Private Yoga Session", whatsapp="WhatsApp", explore="Explore Yoga Styles",
   styles_t="Yoga Styles", styles_intro="Choose a direction — or tell us your goal and we will suggest the closest match. Availability of each style depends on the instructor and is confirmed before booking.",
   locations_t="Private Yoga Locations", audiences_t="Who Is It For", how_t="How It Works",
   instructors_t="Yoga Instructors", prices_t="Prices & Packages", faq_t="FAQ", booking_t="Book a Private Yoga Session",
   form_name="Name", form_wa="WhatsApp / contact", form_date="Preferred date", form_time="Preferred time",
   form_people="Number of participants", form_style="Yoga style", form_loc="Preferred location", form_level="Experience level",
   form_notes="Additional requests", submit="Check Availability", form_note="The form prepares your request and opens WhatsApp with the details filled in. You can also send the same text via Telegram.",
   sent="Request ready — press Send in WhatsApp, or copy the text to Telegram.",
   selected_style="Not sure / advise me",
   level_beginner="Beginner", level_some="Some experience", level_regular="Regular practice",
   related_t="Related services", page="Private Yoga Koh Phangan", service_type="Private yoga sessions",
   areas_t="Areas we cover on Koh Phangan",
   template="Private Yoga request — Name: {name}; Contact: {contact}; Date: {date}; Time: {time}; Participants: {people}; Style: {style}; Location: {location}; Level: {level}; Notes: {notes}"),
 "ru": dict(home="Главная", quote="Забронировать приватную сессию", whatsapp="WhatsApp", explore="Направления йоги",
   styles_t="Направления йоги", styles_intro="Выберите направление — или расскажите о цели, и мы предложим ближайший вариант. Доступность каждого стиля зависит от инструктора и подтверждается до бронирования.",
   locations_t="Где проходят занятия", audiences_t="Кому подойдёт", how_t="Как это работает",
   instructors_t="Инструкторы", prices_t="Цены и пакеты", faq_t="Частые вопросы", booking_t="Забронировать приватную сессию",
   form_name="Имя", form_wa="WhatsApp / контакт", form_date="Желаемая дата", form_time="Желаемое время",
   form_people="Количество участников", form_style="Направление йоги", form_loc="Где хотите заниматься", form_level="Уровень подготовки",
   form_notes="Дополнительные пожелания", submit="Проверить доступность", form_note="Форма подготовит заявку и откроет WhatsApp с заполненными деталями. Тот же текст можно отправить в Telegram.",
   sent="Заявка готова — нажмите «Отправить» в WhatsApp или скопируйте текст в Telegram.",
   selected_style="Не уверен(а) / подскажите", level_beginner="Новичок", level_some="Немного практики", level_regular="Регулярная практика",
   related_t="Связанные услуги", page="Индивидуальная йога на Ко Пхангане", service_type="Приватные занятия йогой",
   areas_t="Районы обслуживания на Ко Пхангане",
   template="Заявка на приватную йогу — Имя: {name}; Контакт: {contact}; Дата: {date}; Время: {time}; Участников: {people}; Стиль: {style}; Место: {location}; Уровень: {level}; Пожелания: {notes}"),
 "th": dict(home="หน้าหลัก", quote="จองคลาสโยคะส่วนตัว", whatsapp="WhatsApp", explore="สไตล์โยคะ",
   styles_t="สไตล์โยคะ", styles_intro="เลือกสไตล์ หรือบอกเป้าหมายของคุณ แล้วเราจะแนะนำสไตล์ที่ใกล้ที่สุด ความพร้อมของแต่ละสไตล์ขึ้นกับครูผู้สอนและยืนยันก่อนจอง",
   locations_t="สถานที่เรียนโยคะส่วนตัว", audiences_t="เหมาะกับใคร", how_t="ขั้นตอนการจอง",
   instructors_t="ครูสอนโยคะ", prices_t="ราคาและแพ็กเกจ", faq_t="คำถามที่พบบ่อย", booking_t="จองคลาสโยคะส่วนตัว",
   form_name="ชื่อ", form_wa="WhatsApp / ช่องทางติดต่อ", form_date="วันที่ต้องการ", form_time="เวลาที่ต้องการ",
   form_people="จำนวนผู้เข้าร่วม", form_style="สไตล์โยคะ", form_loc="สถานที่ที่ต้องการ", form_level="ระดับประสบการณ์",
   form_notes="ความต้องการเพิ่มเติม", submit="ตรวจสอบคิวว่าง", form_note="ฟอร์มจะเตรียมคำขอและเปิด WhatsApp พร้อมรายละเอียด หรือส่งข้อความเดียวกันทาง Telegram ได้",
   sent="คำขอพร้อมแล้ว — กดส่งใน WhatsApp หรือคัดลอกข้อความไปที่ Telegram",
   selected_style="ไม่แน่ใจ / ช่วยแนะนำ", level_beginner="เริ่มต้น", level_some="มีพื้นฐานบ้าง", level_regular="ฝึกเป็นประจำ",
   related_t="บริการที่เกี่ยวข้อง", page="โยคะส่วนตัวบนเกาะพะงัน", service_type="คลาสโยคะส่วนตัว",
   areas_t="พื้นที่ให้บริการบนเกาะพะงัน",
   template="คำขอคลาสโยคะส่วนตัว — ชื่อ: {name}; ติดต่อ: {contact}; วันที่: {date}; เวลา: {time}; จำนวน: {people}; สไตล์: {style}; สถานที่: {location}; ระดับ: {level}; หมายเหตุ: {notes}"),
 "he": dict(home="דף הבית", quote="הזמינו שיעור יוגה פרטי", whatsapp="WhatsApp", explore="סגנונות יוגה",
   styles_t="סגנונות יוגה", styles_intro="בחרו סגנון — או ספרו לנו על המטרה ונציע את ההתאמה הקרובה. זמינות כל סגנון תלויה במורה ומאושרת לפני ההזמנה.",
   locations_t="מקומות לתרגול יוגה פרטי", audiences_t="למי זה מתאים", how_t="איך זה עובד",
   instructors_t="מורי יוגה", prices_t="מחירים וחבילות", faq_t="שאלות נפוצות", booking_t="הזמינו שיעור יוגה פרטי",
   form_name="שם", form_wa="WhatsApp / יצירת קשר", form_date="תאריך מועדף", form_time="שעה מועדפת",
   form_people="מספר משתתפים", form_style="סגנון יוגה", form_loc="מקום מועדף", form_level="רמת ניסיון",
   form_notes="בקשות נוספות", submit="בדקו זמינות", form_note="הטופס מכין את הבקשה ופותח WhatsApp עם הפרטים. אפשר גם לשלוח את אותו טקסט בטלגרם.",
   sent="הבקשה מוכנה — לחצו שלח ב-WhatsApp, או העתיקו את הטקסט לטלגרם.",
   selected_style="לא בטוח/ה / יעוץ", level_beginner="מתחילים", level_some="ניסיון מסוים", level_regular="תרגול קבוע",
   related_t="שירותים קשורים", page="יוגה פרטית בקו פנגן", service_type="שיעורי יוגה פרטיים",
   areas_t="אזורי שירות בקו פנגן",
   template="בקשת יוגה פרטית — שם: {name}; יצירת קשר: {contact}; תאריך: {date}; שעה: {time}; משתתפים: {people}; סגנון: {style}; מקום: {location}; רמה: {level}; הערות: {notes}"),
}

def esc(s): return html.escape(str(s), quote=True)

def rel_page(lang):
    return f"{SLUG}/index.html" if lang == "en" else f"{lang}/{SLUG}/index.html"
def url_path(lang):
    return f"/{SLUG}/" if lang == "en" else f"/{lang}/{SLUG}/"
def pre(lang):
    return "../" if lang == "en" else "../../"

def lang_url(lang, to_lang):
    from_dir = SLUG if lang == "en" else f"{lang}/{SLUG}"
    to_dir = SLUG if to_lang == "en" else f"{to_lang}/{SLUG}"
    r = os.path.relpath(to_dir, from_dir).replace(os.sep, "/")
    return "./" if r == "." else r + "/"

def link_to(lang, kind, slug):
    """Relative link to root-kind or info-kind page, staying in the same language."""
    base = "" if lang == "en" else f"{lang}/"
    if kind == "root":
        target = f"{base}{slug}"
    elif slug:
        target = f"{base}info/{slug}"
    else:
        target = f"{base}info"
    from_dir = SLUG if lang == "en" else f"{lang}/{SLUG}"
    r = os.path.relpath(target, from_dir).replace(os.sep, "/")
    return r + "/" if r != "." else "./"

def chrome(lang):
    rel = rel_page(lang)
    try:
        src = subprocess.check_output(["git", "show", f"HEAD:{rel}"], cwd=str(ROOT)).decode("utf-8")
    except Exception:
        src = (ROOT / rel).read_text(encoding="utf-8")
    header = re.search(r"<header\b.*?</header>", src, re.S).group(0)
    footer = re.search(r"<footer\b.*?</footer>", src, re.S).group(0)
    styles = re.findall(r"<style[^>]*>.*?</style>", src, re.S)
    return header, footer, "\n".join(styles), src

def adapt_header(header, lang):
    def mk(active_cls):
        return " ".join(
            f'<a href="{lang_url(lang, l)}"' + (f' class="{active_cls}"' if l == lang else "") + f'>{l.upper()}</a>'
            for l in LANGS)
    header = re.sub(r'(<div class="drawer-lang"[^>]*>).*?(</div>)', lambda m: m.group(1) + mk("active-lang") + m.group(2), header, count=1, flags=re.S)
    header = re.sub(r'(<div class="lang-switch"[^>]*>).*?(</div>)', lambda m: m.group(1) + mk("active") + m.group(2), header, count=1, flags=re.S)
    return header

def head(data, lang):
    t = T[lang]; canon = DOMAIN + url_path(lang)
    title = esc(data["title"]); desc = esc(data["description"])
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{DOMAIN + url_path(l)}">' for l in LANGS)
    og = DOMAIN + "/" + data["og_image"].replace("assets/images/", "assets/images/")
    ld = []
    ld.append({"@context": "https://schema.org", "@type": "Organization", "name": "BroService", "url": DOMAIN + "/"})
    ld.append({"@context": "https://schema.org", "@type": "Service", "name": data["h1"], "serviceType": t["service_type"],
               "description": data["description"], "url": canon,
               "areaServed": {"@type": "Place", "name": "Koh Phangan, Surat Thani, Thailand"},
               "provider": {"@type": "Organization", "name": "BroService", "url": DOMAIN + "/"}})
    ld.append({"@context": "https://schema.org", "@type": "WebPage", "name": data["title"], "description": data["description"], "url": canon, "inLanguage": lang})
    crumbs = [(t["home"], DOMAIN + "/"), (data["h1"], canon)]
    ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList",
               "itemListElement": [{"@type": "ListItem", "position": i+1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]})
    ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q["q"], "acceptedAnswer": {"@type": "Answer", "text": q["a"]}} for q in data.get("faq", [])]})
    lds = "\n".join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + "</script>" for x in ld)
    css = (f'<link rel="stylesheet" href="{pre(lang)}assets/css/common-mobfix21.css?v=20261215singlerim1">'
           f'<link rel="stylesheet" href="{pre(lang)}assets/css/bs-agency4.css?v=20261213nosticky">'
           f'<link rel="stylesheet" href="{pre(lang)}assets/css/bs-420-features.css?v=20261214cta">'
           f'<link rel="stylesheet" href="{pre(lang)}assets/css/bs-container-fix.css">'
           f'<link rel="stylesheet" href="{pre(lang)}assets/css/bs-mainbg.css">'
           f'<link rel="stylesheet" href="{pre(lang)}assets/css/bs-typography-polish.css">'
           f'<link rel="stylesheet" href="{pre(lang)}assets/css/bs-yoga-page.css?v={ASSET_V}">')
    return f'''<!DOCTYPE html>
<html lang="{lang}"{' dir="rtl"' if lang == "he" else ""}>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=5.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="index,follow">
<link rel="icon" href="{pre(lang)}assets/images/favicon.ico">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Open+Sans:wght@300;400;600;700&display=swap" rel="stylesheet">
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="article">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{og}">
<meta property="og:site_name" content="BroService.in.th">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{og}">
{alts}
{lds}
{css}
</head>'''

def pic(src, alt, lang, cls="", eager=False):
    p = pre(lang)
    if src.endswith(".svg"):
        return f'<img class="{cls}" src="{p}{src}?v={ASSET_V}" alt="{esc(alt)}" title="{esc(alt)}" width="800" height="533" loading="{"eager" if eager else "lazy"}" decoding="async">'
    return (f'<picture><source srcset="{p}{src}?v={ASSET_V}" type="image/webp">'
            f'<img class="{cls}" src="{p}{src.rsplit(".",1)[0]}.jpg?v={ASSET_V}" alt="{esc(alt)}" title="{esc(alt)}" width="800" height="533" loading="{"eager" if eager else "lazy"}" decoding="async"></picture>')

def render(data, lang):
    t = T[lang]; p = pre(lang); d = data
    hi = d["hero_image"]
    # breadcrumb
    crumb = f'<a href="{p}">{esc(t["home"])}</a> › <span aria-current="page">{esc(d["h1"])}</span>'
    stats = "".join(f'<div class="yg-stat"><div class="yg-stat-v">{esc(s["v"])}</div><div class="yg-stat-k">{esc(s["k"])}</div></div>' for s in d.get("stats", []))
    styles = []
    for i, s in enumerate(d.get("styles", []), 1):
        feats = "".join(f"<li>{esc(f)}</li>" for f in s.get("features", []))
        img = s.get("img") or f"assets/images/yoga/style-{i}.svg"
        styles.append(f'<article class="yg-card yg-style"><div class="yg-style-img">{pic(img, s.get("img_alt", s["name"]), lang)}</div>'
                      f'<h3>{esc(s["name"])}</h3><p>{esc(s["desc"])}</p><p class="yg-meta"><b>{esc(s.get("for_whom",""))}</b></p>'
                      f'<ul class="yg-list">{feats}</ul></article>')
    locs = "".join(f'<article class="yg-card yg-loc"><h3>{esc(x["name"])}</h3><p>{esc(x["desc"])}</p></article>' for x in d.get("locations", []))
    auds = "".join(f'<article class="yg-card yg-aud"><h3>{esc(x["name"])}</h3><p>{esc(x["desc"])}</p></article>' for x in d.get("audiences", []))
    steps = "".join(f'<li class="yg-step"><span class="yg-step-n">{i}</span><h3>{esc(x["t"])}</h3><p>{esc(x["d"])}</p></li>' for i, x in enumerate(d.get("steps", []), 1))
    inst = []
    for x in d.get("instructors", []):
        ph = pic(x["photo"], x.get("photo_alt", x["name"]), lang) if x.get("photo") else ""
        inst.append(f'<article class="yg-instructor"><div class="yg-instructor-photo">{ph}</div><div><h3>{esc(x["name"])}</h3>'
                    f'<p class="yg-role">{esc(x.get("role",""))}</p><p>{esc(x.get("bio",""))}</p>'
                    f'<p class="yg-meta">{esc(x.get("langs",""))}</p><p class="yg-meta">{esc(x.get("styles",""))}</p>'
                    f'<p class="yg-meta">{esc(x.get("note",""))}</p></div></article>')
    secs = []
    for s in d.get("sections", []):
        secs.append(f'<section class="yg-section" id="{esc(s.get("id","sec"))}"><h2>{esc(s["h2"])}</h2>' +
                    "".join(f"<p>{esc(x)}</p>" for x in s.get("paras", [])) +
                    ('<ul class="yg-list">' + "".join(f"<li>{esc(b)}</li>" for b in s["bullets"]) + "</ul>" if s.get("bullets") else "") +
                    "</section>")
    pr = d.get("price") or {}
    price = ""
    if pr:
        price = f'<section class="yg-section" id="prices"><h2>{esc(t["prices_t"])}</h2><h3>{esc(pr.get("caption",""))}</h3><div class="yg-table-wrap"><table class="yg-table">'
        price += "<thead><tr>" + "".join(f"<th>{esc(h)}</th>" for h in pr.get("head", [])) + "</tr></thead><tbody>"
        for row in pr.get("rows", []):
            price += "<tr>" + "".join(f'<td data-label="{esc(pr["head"][j])}">{esc(c)}</td>' for j, c in enumerate(row)) + "</tr>"
        price += f'</tbody></table></div><p class="yg-note">{esc(pr.get("note",""))}</p></section>'
    faq = ""
    if d.get("faq"):
        faq = f'<section class="yg-section" id="faq"><h2>{esc(t["faq_t"])}</h2>' + "".join(
            f'<details class="yg-faq"><summary>{esc(x["q"])}</summary><div><p>{esc(x["a"])}</p></div></details>' for x in d["faq"]) + "</section>"
    rel = "".join(f'<li><a href="{esc(link_to(lang, r["kind"], r["slug"]))}">{esc(r["label"])}</a></li>' for r in d.get("related", []))
    style_opts = "".join(f'<option value="{esc(s["name"])}">{esc(s["name"])}</option>' for s in d.get("styles", []))
    form = f'''
<section class="yg-section" id="booking"><h2>{esc(t["booking_t"])}</h2>
<form class="yg-form" id="yogaForm" data-template="{esc(t["template"])}" data-sent="{esc(t["sent"])}" novalidate>
  <label>{esc(t["form_name"])}<input name="name" type="text" required></label>
  <label>{esc(t["form_wa"])}<input name="contact" type="text" required></label>
  <label>{esc(t["form_date"])}<input name="date" type="date"></label>
  <label>{esc(t["form_time"])}<input name="time" type="time"></label>
  <label>{esc(t["form_people"])}<input name="people" type="number" min="1" value="1"></label>
  <label>{esc(t["form_style"])}<select name="style"><option value="">{esc(t["selected_style"])}</option>{style_opts}</select></label>
  <label>{esc(t["form_loc"])}<input name="location" type="text" placeholder="Villa, beach, studio..."></label>
  <label>{esc(t["form_level"])}<select name="level"><option value="">—</option><option>{esc(t["level_beginner"])}</option><option>{esc(t["level_some"])}</option><option>{esc(t["level_regular"])}</option></select></label>
  <label class="yg-full">{esc(t["form_notes"])}<textarea name="notes" rows="3"></textarea></label>
  <div class="yg-full"><button type="submit" class="yg-btn yg-btn-primary">{esc(t["submit"])}</button></div>
</form>
<p class="yg-note">{esc(t["form_note"])}</p>
<div class="yg-form-result" id="yogaResult" hidden></div>
</section>'''
    return f'''
<nav class="breadcrumbs" aria-label="Breadcrumb"><div class="container">{crumb}</div></nav>
<main id="content"><div class="container yg-wrap">
<section class="yg-hero">
  <div class="yg-hero-media">{pic(hi["src"], hi.get("alt",""), lang, "yg-hero-img", eager=True)}<div class="yg-cap">{esc(hi.get("caption",""))}</div></div>
  <div class="yg-hero-copy">
    <div class="hero-pill"><span class="pulse-dot"></span> {esc(t["page"])}</div>
    <h1 class="gradient-h1">{esc(d["h1"])}</h1>
    <p class="yg-lead">{esc(d["lead"])}</p>
    <div class="yg-cta-row">
      <a class="yg-btn yg-btn-primary" href="#booking">{esc(t["quote"])}</a>
      <a class="yg-btn yg-btn-wa" href="https://wa.me/+66808705704" target="_blank" rel="noopener">{esc(t["whatsapp"])}</a>
      <a class="yg-btn yg-btn-ghost" href="#styles">{esc(t["explore"])}</a>
    </div>
  </div>
</section>
<div class="direct-answer-box"><p>{esc(d.get("direct",""))}</p></div>
<div class="yg-stats">{stats}</div>
<section class="yg-section" id="styles"><h2>{esc(t["styles_t"])}</h2><p>{esc(t["styles_intro"])}</p><div class="yg-grid yg-grid-styles">{''.join(styles)}</div></section>
<section class="yg-section" id="locations"><h2>{esc(t["locations_t"])}</h2><div class="yg-grid">{locs}</div></section>
<section class="yg-section" id="audiences"><h2>{esc(t["audiences_t"])}</h2><div class="yg-grid">{auds}</div></section>
<section class="yg-section" id="how"><h2>{esc(t["how_t"])}</h2><ol class="yg-steps">{steps}</ol></section>
<section class="yg-section" id="instructors"><h2>{esc(t["instructors_t"])}</h2>{''.join(inst)}</section>
{''.join(secs)}
{price}
{faq}
{form}
<section class="yg-section" id="related"><h2>{esc(t["related_t"])}</h2><ul class="yg-list">{rel}</ul></section>
</div></main>'''

def main():
    only = sys.argv[1] if len(sys.argv) > 1 else None
    for lang in LANGS:
        if only and lang != only: continue
        f = ROOT / "tools" / "yoga_content" / f"{lang}.json"
        if not f.exists():
            print("missing", f); continue
        d = json.loads(f.read_text(encoding="utf-8"))
        h, ft, st, src = chrome(lang)
        if lang != "en":
            # original translated pages used one extra ../ in their chrome
            h = h.replace("../../../", "../../")
            ft = ft.replace("../../../", "../../")
        h = adapt_header(h, lang)
        doc = head(d, lang) + f"\n<body>\n{h}\n" + render(d, lang) + f"\n{ft}\n" + f'<script src="{pre(lang)}assets/js/bs-yoga-form.js?v={ASSET_V}" defer></script>\n</body>\n</html>'
        if st and st not in doc:
            doc = doc.replace("</head>", st + "\n</head>", 1)
        out = ROOT / rel_page(lang)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(doc, encoding="utf-8")
        print("wrote", rel_page(lang), len(doc))

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 12 service pages (well-drilling / sound-healing / private-yoga x ru/th/he)
on the BroService chrom (taken from each locale's water-delivery page) with honest,
informational content: no invented prices/performers; BroService = coordination hub.

EN pages are built from the EN water template separately (same content in EN).
"""
import re, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SERVICES = {
    "well-drilling-koh-phangan": {
        "emoji": "💧",
        "en": {
            "title": "Well Drilling on Koh Phangan — Borehole Water for Your Property | BroService",
            "desc": "Well drilling and borehole installation on Koh Phangan: site assessment, drilling depth, water quality and pump setup. BroService coordinates trusted local drillers and checks the result.",
            "h1": "💧 Well Drilling on Koh Phangan",
            "direct": "Borehole drilling for villas and land plots on Koh Phangan. BroService coordinates local drilling teams: site assessment, permits advice, drilling, casing, pump installation and water testing.",
        },
        "ru": {
            "title": "Бурение скважины на Ко Пхангане — вода на вашем участке | BroService",
            "desc": "Бурение скважин на Ко Пхангане: оценка участка, глубина, качество воды, установка насоса. BroService координирует проверенные местные бригады и проверяет результат.",
            "h1": "💧 Бурение скважины на Ко Пхангане",
            "direct": "Бурение скважины для виллы или участка на Ко Пхангане. BroService координирует местные бригады: оценка участка, консультация по разрешениям, бурение, обсадная труба, насос и проверка воды.",
        },
        "th": {
            "title": "เจาะบ่อน้ำบนเกาะพะงัน — น้ำบาดาลสำหรับที่ดินของคุณ | BroService",
            "desc": "เจาะบ่อน้ำบนเกาะพะงัน: ประเมินหน้างาน ความลึก คุณภาพน้ำ ติดตั้งปั๊ม BroService ประสานทีมเจาะท้องถิ่นและตรวจผลงาน",
            "h1": "💧 เจาะบ่อน้ำบนเกาะพะงัน",
            "direct": "เจาะบ่อน้ำบาดาลสำหรับวิลล่าหรือแปลงที่ดินบนเกาะพะงัน BroService ประสานทีมเจาะท้องถิ่น: ประเมินหน้างาน คำแนะนำเรื่องใบอนุญาต การเจาะ ท่อคอนกรีต ปั๊มน้ำ และการตรวจน้ำ",
        },
        "he": {
            "title": "קידוח באר מים בקו פנגן — מי תהום לנכס שלכם | BroService",
            "desc": "קידוח באר מים בקו פנגן: הערכת אתר, עומק, איכות מים והתקנת משאבה. BroService מתאם צוותי קידוח מקומיים ובודק את התוצאה.",
            "h1": "💧 קידוח באר מים בקו פנגן",
            "direct": "קידוח באר לווילה או למגרש בקו פנגן. BroService מתאם צוותים מקומיים: הערכת אתר, ייעוץ היתרים, קידוח, צינור עוטף, משאבה ובדיקת מים.",
        },
    },
    "sound-healing-koh-phangan": {
        "emoji": "🔔",
        "en": {
            "title": "Sound Healing on Koh Phangan — Sound Bath Sessions | BroService",
            "desc": "Sound healing and sound bath sessions on Koh Phangan: singing bowls, gongs and guided relaxation for individuals and groups. Book through BroService.",
            "h1": "🔔 Sound Healing on Koh Phangan",
            "direct": "Sound bath and sound healing sessions on Koh Phangan — individual or group, at your villa or a studio. BroService books vetted local practitioners for your schedule.",
        },
        "ru": {
            "title": "Звукотерапия на Ко Пхангане — саунд-бат и сеансы | BroService",
            "desc": "Звукотерапия на Ко Пхангане: поющие чаши, гонги и направляемая релаксация, индивидуально и в группах. Бронирование через BroService.",
            "h1": "🔔 Звукотерапия на Ко Пхангане",
            "direct": "Сеансы звукотерапии и саунд-бата на Ко Пхангане — индивидуальные или групповые, на вилле или в студии. BroService бронирует проверенных практиков под ваш график.",
        },
        "th": {
            "title": "เสียงรักษาบนเกาะพะงัน — ซาวด์บาธและเซสชัน | BroService",
            "desc": "เสียงรักษาบนเกาะพะงัน: ชามร้อง ฆ้อง และการผ่อนคลายแบบมีผู้นำ ทั้งรายบุคคลและกลุ่ม จองผ่าน BroService",
            "h1": "🔔 เสียงรักษาบนเกาะพะงัน",
            "direct": "เซสชันซาวด์บาธและเสียงรักษาบนเกาะพะงัน — รายบุคคลหรือกลุ่ม ที่วิลล่าของคุณหรือในสตูดิโอ BroService จองผู้ปฏิบัติท้องถิ่นที่ตรวจสอบแล้วตามตารางของคุณ",
        },
        "he": {
            "title": "ריפוי בצלילים בקו פנגן — סאונד-באת' ומפגשים | BroService",
            "desc": "ריפוי בצלילים בקו פנגן: קערות זמר, גונגים והרפיה מונחית, אישית ובקבוצות. הזמנה דרך BroService.",
            "h1": "🔔 ריפוי בצלילים בקו פנגן",
            "direct": "מפגשי סאונד-באת' וריפוי בצלילים בקו פנגן — אישיים או קבוצתיים, בווילה שלכם או בסטודיו. BroService מזמין מטפלים מקומיים מאומתים לפי הלוח שלכם.",
        },
    },
    "private-yoga-koh-phangan": {
        "emoji": "🧘",
        "en": {
            "title": "Private Yoga Classes on Koh Phangan — Personal Instructor | BroService",
            "desc": "Private yoga on Koh Phangan: one-on-one and small-group classes with vetted instructors at your villa, on the beach or in a studio. Book through BroService.",
            "h1": "🧘 Private Yoga on Koh Phangan",
            "direct": "Private yoga classes on Koh Phangan — one-on-one or small groups, at your villa, beach or a studio. BroService books vetted local instructors for your level and schedule.",
        },
        "ru": {
            "title": "Индивидуальная йога на Ко Пхангане — личный инструктор | BroService",
            "desc": "Частная йога на Ко Пхангане: индивидуальные и малые группы с проверенными инструкторами — на вилле, на пляже или в студии. Бронирование через BroService.",
            "h1": "🧘 Индивидуальная йога на Ко Пхангане",
            "direct": "Частные занятия йогой на Ко Пхангане — индивидуально или малыми группами, на вилле, на пляже или в студии. BroService бронирует проверенных инструкторов под ваш уровень и график.",
        },
        "th": {
            "title": "โยคะส่วนตัวบนเกาะพะงัน — ครูส่วนตัว | BroService",
            "desc": "โยคะส่วนตัวบนเกาะพะงัน: ตัวต่อตัวและกลุ่มเล็กกับครูที่ตรวจสอบแล้ว ที่วิลล่า ชายหาด หรือสตูดิโอ จองผ่าน BroService",
            "h1": "🧘 โยคะส่วนตัวบนเกาะพะงัน",
            "direct": "คลาสโยคะส่วนตัวบนเกาะพะงัน — ตัวต่อตัวหรือกลุ่มเล็ก ที่วิลล่าของคุณ ชายหาด หรือสตูดิโอ BroService จองครูท้องถิ่นที่ตรวจสอบแล้วตามระดับและตารางของคุณ",
        },
        "he": {
            "title": "יוגה פרטית בקו פנגן — מדריך אישי | BroService",
            "desc": "יוגה פרטית בקו פנגן: איש-איש וקבוצות קטנות עם מדריכים מאומתים — בווילה, בחוף או בסטודיו. הזמנה דרך BroService.",
            "h1": "🧘 יוגה פרטית בקו פנגן",
            "direct": "שיעורי יוגה פרטיים בקו פנגן — איש-איש או בקבוצות קטנות, בווילה שלכם, בחוף או בסטודיו. BroService מזמין מדריכים מקומיים מאומתים לפי הרמה והלוח שלכם.",
        },
    },
}

LANG_DIR = {"en": "", "ru": "ru/", "th": "th/", "he": "he/"}
ASSET_DEPTH = {"en": "../", "ru": "../../", "th": "../../", "he": "../../"}
HOME = {"en": "../", "ru": "../../../ru/", "th": "../../../th/", "he": "../../../he/"}
INFO = {"en": "../info/", "ru": "../../ru/info/", "th": "../../th/info/", "he": "../../he/info/"}
LANG_SWITCH_BASE = {"en": "./", "ru": "./", "th": "./", "he": "./"}


def rel_home(lang): return HOME[lang]
def rel_info(lang): return INFO[lang]
def rel_assets(lang): return ASSET_DEPTH[lang] + "assets/"
def rel_service(lang, slug):
    if lang == "en":
        return f"../{slug}/"
    return f"../../{lang}/{slug}/"


LOCALE_LABELS = {
    "en": {"services": "Services", "info": "Info", "contacts": "Contacts", "home": "Services"},
    "ru": {"services": "Услуги", "info": "Инфо", "contacts": "Контакты", "home": "Услуги"},
    "th": {"services": "บริการ", "info": "ข้อมูล", "contacts": "ติดต่อ", "home": "บริการ"},
    "he": {"services": "שירותים", "info": "מידע", "contacts": "יצירת קשר", "home": "שירותים"},
}


def build_nav(lang, slug, labels):
    """Nav row mirroring water template: services, info, ACTIVE page, contacts."""
    act = ' class="active"'
    home = rel_home(lang)
    info = rel_info(lang)
    contacts = f"{home}contacts/".replace("//", "/")
    if lang == "en":
        contacts = "../contacts/"
    # for ru/th/he pages at <lang>/<slug>/ : home = ../../../<lang>/, contacts ../../../<lang>/contacts/
    row = (
        f'<li><a href="{home}">🏠 {labels["services"]}</a></li>'
        f'<li><a href="{info}" title="📖 {labels["info"]}">📖 {labels["info"]}</a></li>'
        f'<li{act}><a href="./">{SLUG_ICON[slug]} {SLUG_NAV[slug][lang]}</a></li>'
        f'<li><a href="{contacts}">✉️ {labels["contacts"]}</a></li>'
    )
    return row


SLUG_ICON = {
    "well-drilling-koh-phangan": "💧",
    "sound-healing-koh-phangan": "🔔",
    "private-yoga-koh-phangan": "🧘",
}
SLUG_NAV = {
    "well-drilling-koh-phangan": {"en": "Well", "ru": "Скважина", "th": "บ่อน้ำ", "he": "באר"},
    "sound-healing-koh-phangan": {"en": "Sound", "ru": "Звук", "th": "เสียงรักษา", "he": "צלילים"},
    "private-yoga-koh-phangan": {"en": "Yoga", "ru": "Йога", "th": "โยคะ", "he": "יוגה"},
}


def lang_switch(lang, slug):
    """Language switcher with links to all four versions."""
    def u(l):
        if l == "en":
            return f"../../{slug}/" if lang != "en" else "./"
        return f"../../{l}/{slug}/"
    return (
        f'<a href="{u("en")}">EN</a> <a href="{u("ru")}">RU</a> '
        f'<a href="{u("th")}">TH</a> <a href="{u("he")}">HE</a>'
    )


def main_block(lang, slug):
    """Full localized <main> content for the service page."""
    d = SERVICES[slug][lang]
    L = CONTENT[slug][lang]
    home = rel_home(lang)
    info = rel_info(lang)
    assets = rel_assets(lang)
    pic = IMG[slug]

    out = []
    out.append('<main id="content"><div class="container">')
    out.append('<div class="hero-pill"><span class="pulse-dot"></span> Koh Phangan Verified Service</div>')
    out.append(f'<h1 class="gradient-h1">{d["h1"]}</h1>')
    out.append(f'<div class="direct-answer-box"><p>{d["direct"]}</p></div>')
    out.append(L["intro_box"])
    for para in L["paras_intro"]:
        out.append(f'<p class="justifyfull">{para}</p>')
    out.append(f'<h2>{L["services_h2"]}</h2><ul>')
    for li in L["services_list"]:
        out.append(f'<li>{li}</li>')
    out.append('</ul>')
    out.append(f'<h2>{L["how_h2"]}</h2>')
    out.append('<ol style="max-width:600px;margin:10px auto 16px;text-align:left;padding-left:20px;">')
    for i, step in enumerate(L["how_steps"], 1):
        out.append(f'<li style="margin:5px 0;"><strong>{step}</strong></li>')
    out.append('</ol>')
    for para in L["paras_mid"]:
        out.append(f'<p class="justifyfull">{para}</p>')
    # honest no-price note
    out.append(f'<h2>{L["pricing_h2"]}</h2>')
    out.append(f'<div class="direct-answer-box" style="text-align:left;">{L["pricing_note"]}</div>')
    out.append(f'<h2>{L["why_h2"]}</h2><ul>')
    for li in L["why_list"]:
        out.append(f'<li>{li}</li>')
    out.append('</ul>')
    out.append(f'<h3>📍 {L["areas_h3"]}</h3>')
    out.append(f'<p class="justifyfull">{L["areas_p"]}</p>')
    out.append(f'<div class="cta-block"><h2>📞 {L["cta_h2"]}</h2><div class="phone"><a href="https://t.me/BroService_kpg_bot">✈️ @BroService_kpg_bot</a></div><div class="hours">{L["cta_hours"]}</div><div style="margin-top:10px;"><a href="https://wa.me/+66808705704" style="color:#fff;background:#25D366;padding:10px 24px;border-radius:6px;display:inline-block;font-weight:600;text-decoration:none;" aria-label="WhatsApp">💬 WhatsApp</a></div></div>')
    # FAQ
    out.append(f'<section class="faq-section" style="--bs-content-width:930px;max-width:930px;width:100%" aria-label="FAQ"><h2>{L["faq_h2"]}</h2>')
    for q, a in L["faq"]:
        out.append(f'<details class="faq-details"><summary>{q}</summary><div class="faq-answer"><p>{a}</p></div></details>')
    out.append('</section>')
    out.append('</div></main>')
    return "\n".join(out)


def hreflang_links(slug):
    return (
        f'<link rel="alternate" hreflang="en" href="https://broservice.in.th/{slug}/">\n'
        f'    <link rel="alternate" hreflang="ru" href="https://broservice.in.th/ru/{slug}/">\n'
        f'    <link rel="alternate" hreflang="th" href="https://broservice.in.th/th/{slug}/">\n'
        f'    <link rel="alternate" hreflang="he" href="https://broservice.in.th/he/{slug}/">\n'
        f'    <link rel="alternate" hreflang="x-default" href="https://broservice.in.th/{slug}/">'
    )


def build_page(lang, slug):
    """Assemble the page from the locale's water template chrom."""
    tpl_path = os.path.join(ROOT, f"{LANG_DIR[lang] or ''}water-delivery-koh-phangan/index.html")
    if lang == "en":
        tpl_path = os.path.join(ROOT, "water-delivery-koh-phangan/index.html")
    s = open(tpl_path, encoding="utf-8").read()
    d = SERVICES[slug][lang]
    L = CONTENT[slug][lang]
    labels = LOCALE_LABELS[lang]

    base = f"https://broservice.in.th/{LANG_DIR[lang]}{slug}/"
    en_base = f"https://broservice.in.th/{slug}/"

    # --- head replacements ---
    s = re.sub(r'<title>.*?</title>', f'<title>{d["title"]}</title>', s, flags=re.S)
    s = re.sub(r'<meta name="description" content="[^"]*">',
               f'<meta name="description" content="{d["desc"]}">', s)
    s = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{base}">', s)
    # OG/twitter
    s = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{d["h1"]} | BroService">', s)
    s = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{d["desc"]}">', s)
    s = re.sub(r'<meta property="og:url" content="[^"]*"', f'<meta property="og:url" content="{base}"', s)
    s = re.sub(r'<meta property="og:image" content="[^"]*">',
               f'<meta property="og:image" content="https://broservice.in.th/assets/images/{IMG[slug]}.jpg">', s)
    s = re.sub(r'<meta property="og:image:alt" content="[^"]*">',
               f'<meta property="og:image:alt" content="{d["h1"]}">', s)
    s = re.sub(r'<meta name="twitter:title" content="[^"]*">', f'<meta name="twitter:title" content="{d["h1"]} | BroService">', s)
    s = re.sub(r'<meta name="twitter:description" content="[^"]*">', f'<meta name="twitter:description" content="{d["desc"]}">', s)
    s = re.sub(r'<meta name="twitter:image" content="[^"]*">',
               f'<meta name="twitter:image" content="https://broservice.in.th/assets/images/{IMG[slug]}.jpg">', s)
    # hreflang block: replace 5 lines
    s = re.sub(r'<link rel="alternate" hreflang="en" href="[^"]*">\s*<link rel="alternate" hreflang="ru" href="[^"]*">\s*<link rel="alternate" hreflang="th" href="[^"]*">\s*<link rel="alternate" hreflang="he" href="[^"]*">\s*<link rel="alternate" hreflang="x-default" href="[^"]*">',
               hreflang_links(slug), s)

    # --- JSON-LD: replace FAQPage questions and BreadcrumbList ---
    ms = list(re.finditer(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', s, re.S))
    if len(ms) >= 3:
        # FAQ (index 1)
        faq_ld = {"@context": "https://schema.org", "@type": "FAQPage",
                  "mainEntity": [{"@type": "Question", "name": q,
                                  "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in L["faq"]]}
        s = s[:ms[1].start()] + '<script type="application/ld+json">' + json.dumps(faq_ld, ensure_ascii=False) + '</script>' + s[ms[1].end():]
        # recompute positions after replacement
        ms = list(re.finditer(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', s, re.S))
        bc_name = L["bc_name"]
        bc_ld = {"@context": "https://schema.org", "@type": "BreadcrumbList",
                 "itemListElement": [
                     {"@type": "ListItem", "position": 1, "name": labels["services"],
                      "item": f"https://broservice.in.th/{LANG_DIR[lang] if lang!='en' else ''}"},
                     {"@type": "ListItem", "position": 2, "name": bc_name, "item": base}]}
        s = s[:ms[2].start()] + '<script type="application/ld+json">' + json.dumps(bc_ld, ensure_ascii=False) + '</script>' + s[ms[2].end():]

    # --- nav/drawer: point active item at "./" for the new slug ---
    # The water template marks the water item active; replace its href+label with our slug at "./"
    water_pat = r'(<li class="active">)<a href="[^"]*water-delivery-koh-phangan[^"]*">[^<]*</a>(</li>)'
    s = re.sub(water_pat, rf'\g<1><a href="./">{SLUG_ICON[slug]} {SLUG_NAV[slug][lang]}</a>\g<2>', s)
    # non-active water links in nav/drawer/footer -> new slug (relative correct per locale)
    # ru/th/he templates link ../../../<lang>/water-delivery-koh-phangan/ ; en links ../water-delivery-koh-phangan/
    old = "water-delivery-koh-phangan/"
    if lang == "en":
        s = s.replace("../water-delivery-koh-phangan/", "./")
    else:
        s = s.replace(f"../../../{lang}/water-delivery-koh-phangan/", "./")
        s = s.replace(f"../../{lang}/water-delivery-koh-phangan/", f"../../{lang}/{slug}/")
    # lang-switch row
    s = re.sub(r'<div class="lang-switch"[^>]*>.*?</div>',
               f'<div class="lang-switch" style="text-align:center;padding:5px;font-size:12px;">{lang_switch(lang, slug)}</div>',
               s, flags=re.S)
    # drawer-lang row
    s = re.sub(r'<div class="drawer-lang">.*?</div>',
               f'<div class="drawer-lang">{lang_switch(lang, slug)}</div>', s, flags=re.S)

    # --- breadcrumbs ---
    s = re.sub(r'(<div class="breadcrumbs">\s*<div class="container">).*?(</div>\s*</div>)',
               rf'\g<1><a href="{rel_home(lang)}">🏠 {labels["home"]}</a> <span>›</span> <span>{L["bc_name"]}</span>\g<2>', s, flags=re.S)

    # --- hero image ---
    s = re.sub(r'(<div class="service-hero">).*?(</div>\s*</div>)',
               f'<div class="service-hero"><div class="container"><picture><source srcset="{rel_assets(lang)}images/{IMG[slug]}.webp" type="image/webp"><img loading="lazy" width="800" height="533" src="{rel_assets(lang)}images/{IMG[slug]}.jpg" alt="{L["img_alt"]}"></picture></div></div>', s, flags=re.S)

    # --- replace main content ---
    m = re.search(r'<main\b[^>]*>.*?</main>', s, re.S)
    s = s[:m.start()] + main_block(lang, slug) + s[m.end():]

    return s


IMG = {
    "well-drilling-koh-phangan": "well-drilling-koh-phangan",
    "sound-healing-koh-phangan": "sound-healing-koh-phangan",
    "private-yoga-koh-phangan": "private-yoga-koh-phangan",
}

# ---------------------------------------------------------------------------
# Localized long-form content per service. Honest, informational, no prices,
# BroService = coordination/booking hub.
# ---------------------------------------------------------------------------
CONTENT = json.load(open(os.path.join(ROOT, "tools/services_content_20261222.json"), encoding="utf-8"))

if __name__ == "__main__":
    made = 0
    for slug in SERVICES:
        for lang in ["en", "ru", "th", "he"]:
            html = build_page(lang, slug)
            if lang == "en":
                out_dir = os.path.join(ROOT, slug)
            else:
                out_dir = os.path.join(ROOT, LANG_DIR[lang].rstrip("/"), slug)
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8") as f:
                f.write(html)
            made += 1
            print(f"wrote {out_dir}/index.html ({len(html)} bytes)")
    print("done:", made)

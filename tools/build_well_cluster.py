#!/usr/bin/env python3
"""Build BroService Water Well Drilling cluster pages (parent + 9 children, 4 languages).

Content lives in tools/well_content/<lang>/<slug>.json.
Chrome (header/footer) is taken from the current parent page per language so all
40 pages share the site navigation and footer.

Usage:
  python3 tools/build_well_cluster.py            # build all pages
  python3 tools/build_well_cluster.py --check    # audit word counts / files only
  python3 tools/build_well_cluster.py --slug deep-well-drilling --lang en
"""
import argparse, html, json, os, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOMAIN = "https://broservice.in.th"
LANGS = ["en", "ru", "th", "he"]
PARENT = "well-drilling-koh-phangan"
CHILDREN = [
    "site-survey-groundwater",
    "deep-well-drilling",
    "borehole-installation-casing",
    "pump-installation",
    "water-tanks-storage",
    "water-filtration-treatment",
    "well-maintenance-repair",
    "water-delivery",
    "villa-hotel-water-systems",
]
ALL_SLUGS = [PARENT] + CHILDREN
CONTENT_DIR = ROOT / "tools" / "well_content"
ASSET_V = "20261225b"

T = {
    "en": dict(pill="Koh Phangan Verified Service", home="Home", hub="Info Hub", quick="Quick answer", onpage="On this page",
               quote="Request a Quote", getaquote="Get a Quote", whatsapp="WhatsApp",
               timeline="How the process works",
               price_note="All prices in THB. Final cost is confirmed after a site assessment — depth, rock, access and equipment determine the total.",
               faq="Frequently Asked Questions", related="Related services",
               cta_title="Request a site assessment", cta_text="Send your plot location and water needs to BroService. We reply with next steps, a site-visit plan and a clear scope.",
               usp=["⚡ Same-day response", "🛡️ Warranty on all work", "🌴 Island-wide coverage", "🗣️ EN / RU / TH speaking"],
               parent="Water Well Drilling Koh Phangan", services="Water well services on Koh Phangan",
               process_heading="From survey to running water: the drilling process",
               process_intro="Watch the five stages of a typical borehole project. Tap or hover a stage, or wait and the animation advances by itself.",
               stages=[("Site survey", "Access, elevation, nearby wells and groundwater conditions are checked before any rig arrives."),
                       ("Drilling", "The rig drills a borehole through soil and rock to the agreed depth."),
                       ("Casing", "PVC or steel casing and screen protect the hole and keep out surface water."),
                       ("Pump", "A submersible pump is lowered and connected to the pipe and power."),
                       ("Running water", "Pressure, tank and filtration complete the system and the tap runs.")]),
    "ru": dict(pill="Проверено на Ко Пхангане", home="Главная", hub="Инфо-хаб", quick="Краткий ответ", onpage="На этой странице",
               quote="Запросить смету", getaquote="Запросить стоимость", whatsapp="WhatsApp",
               timeline="Как проходит процесс",
               price_note="Цены в THB. Итоговая стоимость подтверждается после осмотра участка — на неё влияют глубина, порода, доступ и оборудование.",
               faq="Частые вопросы", related="Смежные услуги",
               cta_title="Запросить оценку участка", cta_text="Отправьте BroService место участка и ваши задачи по воде. Ответим с дальнейшими шагами, планом осмотра и понятным объёмом работ.",
               usp=["⚡ Реакция в день обращения", "🛡️ Гарантия на работы", "🌴 Весь Ко Пханган", "🗣️ EN / RU / TH"],
               parent="Бурение скважин на воду на Ко Пхангане", services="Услуги по воде и скважинам на Ко Пхангане",
               process_heading="От обследования до воды в кране: как проходит бурение",
               process_intro="Пять типовых этапов проекта скважины. Нажмите или наведите на этап — или подождите, анимация идёт сама.",
               stages=[("Обследование участка", "До приезда техники проверяются доступ, рельеф, соседние скважины и условия подземных вод."),
                       ("Бурение", "Установка проходит грунт и породу до согласованной глубины."),
                       ("Обсадка", "ПВХ- или стальная труба и фильтр защищают ствол и не пускают поверхностную воду."),
                       ("Насос", "Погружной насос опускают в скважину и подключают к трубе и питанию."),
                       ("Вода в доме", "Гидроаккумулятор, резервуар и фильтрация завершают систему — в кране появляется вода.")]),
    "th": dict(pill="บริการยืนยันแล้วที่เกาะพะงัน", home="หน้าหลัก", hub="ศูนย์ข้อมูล", quick="คำตอบโดยย่อ", onpage="ในหน้านี้",
               quote="ขอใบเสนอราคา", getaquote="ขอราคา", whatsapp="WhatsApp",
               timeline="ขั้นตอนการทำงาน",
               price_note="ราคาเป็นบาท (THB) ราคาสุดท้ายยืนยันหลังสำรวจหน้างาน — ขึ้นกับความลึก ชั้นหิน การเข้าถึง และอุปกรณ์",
               faq="คำถามที่พบบ่อย", related="บริการที่เกี่ยวข้อง",
               cta_title="ขอประเมินพื้นที่", cta_text="ส่งตำแหน่งที่ดินและความต้องการเรื่องน้ำให้ BroService เราจะตอบพร้อมขั้นตอนถัดไป แผนเข้าสำรวจ และขอบเขตงานที่ชัดเจน",
               usp=["⚡ ตอบกลับภายในวันเดียวกัน", "🛡️ รับประกันงาน", "🌴 ครอบคลุมทั้งเกาะพะงัน", "🗣️ EN / RU / TH"],
               parent="เจาะบ่อน้ำบาดาล เกาะพะงัน", services="บริการน้ำและบ่อบาดาลบนเกาะพะงัน",
               process_heading="จากการสำรวจถึงน้ำใช้ได้: ขั้นตอนการเจาะบ่อ",
               process_intro="ห้าขั้นตอนของโครงการเจาะบ่อน้ำทั่วไป แตะหรือชี้ที่ขั้นตอน หรือปล่อยให้แอนิเมชันเล่นเอง",
               stages=[("สำรวจพื้นที่", "ตรวจการเข้าถึง ระดับความสูง บ่อข้างเคียง และสภาพน้ำใต้ดินก่อนเครื่องมือหนักเข้าพื้นที่"),
                       ("เจาะ", "แท่นเจาะเจาะผ่านดินและชั้นหินจนถึงความลึกที่ตกลง"),
                       ("กรุบ่อ", "ท่อกรุ PVC หรือเหล็กและกรองทรายช่วยปกป้องบ่อและกันน้ำผิวดินไหลเข้า"),
                       ("ติดตั้งปั๊ม", "หย่อนปั๊มจุ่มลงบ่อและต่อกับท่อและไฟ"),
                       ("น้ำไหลใช้ได้", "ถังแรงดัน ถังเก็บน้ำ และระบบกรองทำให้ระบบสมบูรณ์ น้ำไหลจากก๊อก")]),
    "he": dict(pill="שירות מאומת בקו פנגן", home="דף הבית", hub="מרכז מידע", quick="תשובה קצרה", onpage="בעמוד זה",
               quote="בקשו הצעת מחיר", getaquote="קבלו הצעת מחיר", whatsapp="WhatsApp",
               timeline="איך התהליך עובד",
               price_note="המחירים בשקלים ניסחו ב-THB. המחיר הסופי נקבע לאחר סקר באתר — עומק, סלע, גישה וציוד קובעים את הסכום.",
               faq="שאלות נפוצות", related="שירותים קשורים",
               cta_title="בקשו הערכת שטח", cta_text="שלחו ל-BroService את מיקום החלקה ואת צורכי המים. נשיב עם הצעדים הבאים, תוכנית ביקור ושטח עבודה ברור.",
               usp=["⚡ מענה באותו יום", "🛡️ אחריות על העבודות", "🌴 כיסוי בכל האי", "🗣️ EN / RU / TH"],
               parent="קידוח בארות מים בקו פנגן", services="שירותי מים ובארות בקו פנגן",
               process_heading="מסקר ועד מים בזרם: תהליך קידוח הבאר",
               process_intro="חמשת שלבי פרויקט באר טיפוסי. הקישו או רחפו על שלב, או המתינו והאנימציה תתקדם לבד.",
               stages=[("סקר שטח", "בודקים גישה, גובה, בארות שכנות ותנאי מי התהום לפני שהמקדח מגיע."),
                       ("קידוח", "המקדח חודר אדמה וסלע עד לעומק המוסכם."),
                       ("ציפוי", "צינור PVC או פלדה ומסננת מגנים על הקידוח ומונעים חדירת מים עיליים."),
                       ("משאבה", "משאבה טבולה מורדת לבאר ומחוברת לצנרת ולחשמל."),
                       ("מים זורמים", "מיכל לחץ, מיכל אגירה וסינון משלימים את המערכת והברז זורם.")]),
}

# ---------------------------------------------------------------------------
def esc(s):
    return html.escape(str(s), quote=True)

def rel_page(lang, slug):
    return f"info/{slug}/index.html" if lang == "en" else f"{lang}/info/{slug}/index.html"

def url_path(lang, slug):
    return f"/info/{slug}/" if lang == "en" else f"/{lang}/info/{slug}/"

def depth_prefix(lang):
    return "../../" if lang == "en" else "../../../"

def rel_between(from_lang, from_slug, to_lang, to_slug):
    """Relative URL from one cluster page to another (posix, trailing slash)."""
    from_dir = f"info/{from_slug}"
    if from_lang != "en":
        from_dir = f"{from_lang}/{from_dir}"
    to_dir = f"info/{to_slug}"
    if to_lang != "en":
        to_dir = f"{to_lang}/{to_dir}"
    r = os.path.relpath(to_dir, from_dir).replace(os.sep, "/")
    return "./" if r == "." else r + "/"

def la(lang):
    return "en" if lang == "en" else lang

def chrome_from_parent(lang):
    src = None
    try:
        import subprocess
        src = subprocess.check_output(["git", "show", f"HEAD:{rel_page(lang, PARENT)}"], cwd=str(ROOT)).decode("utf-8")
    except Exception:
        src = None
    if not src:
        src = (ROOT / rel_page(lang, PARENT)).read_text(encoding="utf-8")
    header = re.search(r"<header\b.*?</header>", src, re.S).group(0)
    footer = re.search(r"<footer\b.*?</footer>", src, re.S).group(0)
    styles = re.findall(r"<style[^>]*>.*?</style>", src, re.S)
    style = styles[0] if styles else ""
    # trailing markup after footer up to </body> (sticky CTA + scripts) if any
    tail = src[src.find("</footer>") + len("</footer>"):]
    m = re.search(r"<script\b.*?</script>", tail, re.S)
    tail_scripts = "".join(re.findall(r"<script\b.*?</script>", tail, re.S))
    return header, footer, style, tail_scripts

def adapt_header(header, lang, slug):
    # language switchers — rebuild with correct relative URLs
    def mk_links(active_cls):
        return " ".join(
            f'<a href="{rel_between(lang, slug, l, slug)}"'
            + (f' class="{active_cls}"' if l == lang else "")
            + f'>{l.upper()}</a>'
            for l in LANGS
        )
    links = mk_links("active")
    drawer_links = mk_links("active-lang")
    header = re.sub(r'(<div class="drawer-lang"[^>]*>).*?(</div>)',
                    lambda m: m.group(1) + drawer_links + m.group(2), header, count=1, flags=re.S)
    header = re.sub(r'(<div class="lang-switch"[^>]*>).*?(</div>)',
                    lambda m: m.group(1) + links + m.group(2), header, count=1, flags=re.S)
    # "Well" menu item points to the parent page for all cluster pages
    target = rel_between(lang, slug, lang, PARENT)
    header = re.sub(r'(<li[^>]*class="active"[^>]*>\s*<a href=")[^"]+(")', lambda m: m.group(1) + target + m.group(2), header)
    return header

def adapt_footer(footer, lang):
    pre = depth_prefix(lang)
    footer = footer.replace('<a href="./">🚰', f'<a href="{pre}water-delivery-koh-phangan/">🚰')
    return footer

# ---------------------------------------------------------------------------
def build_head(data, lang, slug):
    t = T[lang]
    pre = depth_prefix(lang)
    canon = DOMAIN + url_path(lang, slug)
    alts = []
    for l in LANGS:
        alts.append(f'<link rel="alternate" hreflang="{l}" href="{DOMAIN + url_path(l, slug)}">')
    alts.append(f'<link rel="alternate" hreflang="x-default" href="{DOMAIN + url_path("en", slug)}">')
    ogimage = DOMAIN + "/assets/images/" + data["og_image"].replace("assets/images/", "")
    title = esc(data["title"]); desc = esc(data["description"]); h1 = data["h1"]

    ld = []
    org = {"@context": "https://schema.org", "@type": "Organization", "name": "BroService",
           "url": DOMAIN + "/", "areaServed": "Koh Phangan, Surat Thani, Thailand",
           "contactPoint": {"@type": "ContactPoint", "contactType": "customer service",
                            "telephone": "+66808705704", "url": "https://t.me/BroService_kpg_bot",
                            "availableLanguage": ["English", "Russian", "Thai"]}}
    if data.get("skip_org") is None:
        ld.append(org)
    svc = {"@context": "https://schema.org", "@type": "Service",
           "name": h1, "serviceType": data.get("service_type", h1),
           "description": data["description"], "url": canon,
           "areaServed": {"@type": "Place", "name": "Koh Phangan, Surat Thani, Thailand"},
           "provider": {"@type": "Organization", "name": "BroService", "url": DOMAIN + "/"}}
    if data.get("child_slugs"):
        svc["hasOfferCatalog"] = {"@type": "OfferCatalog", "name": data.get("service_type", h1),
                                  "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": ch, "url": DOMAIN + url_path(lang, ch)}} for ch in data["child_slugs"]]}
    ld.append(svc)
    web = {"@context": "https://schema.org", "@type": "WebPage", "name": data["title"],
           "description": data["description"], "url": canon, "inLanguage": lang,
           "isPartOf": {"@type": "WebSite", "name": "BroService.in.th", "url": DOMAIN + "/"}}
    ld.append(web)
    crumbs = [("Home" if lang == "en" else t["home"], DOMAIN + "/"),
              (t["hub"], DOMAIN + ("/info/" if lang == "en" else f"/{lang}/info/")),
              (h1 if slug == PARENT else t["parent"], DOMAIN + url_path(lang, PARENT))]
    if slug != PARENT:
        crumbs.append((h1, canon))
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList",
          "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]}
    ld.append(bc)
    faq = data.get("faq") or []
    if faq:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage",
                   "mainEntity": [{"@type": "Question", "name": q["q"],
                                   "acceptedAnswer": {"@type": "Answer", "text": q["a"]}} for q in faq]})
    ld_scripts = "\n".join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + "</script>" for x in ld)

    _tpl = {"en": "", "ru": "assets/css/tpl-1449763b.css", "th": "assets/css/tpl-1449763b.css", "he": "assets/css/tpl-c699d54e.css"}[lang]
    _tpl_link = f'<link rel="stylesheet" href="{pre}{_tpl}">' if _tpl else ""
    css_chain = (
        f'{_tpl_link}'
        f'<link rel="stylesheet" href="{pre}assets/css/common-mobfix21.css?v=20261215singlerim1">'
        f'<link rel="stylesheet" href="{pre}assets/css/bs-agency4.css?v=20261213nosticky">'
        f'<link rel="stylesheet" href="{pre}assets/css/bs-420-features.css?v=20261214cta">'
        f'<link rel="stylesheet" href="{pre}assets/css/bs-container-fix.css">'
        f'<link rel="stylesheet" href="{pre}assets/css/bs-mainbg.css">'
        f'<link rel="stylesheet" href="{pre}assets/css/bs-typography-polish.css">'
        f'<link rel="stylesheet" href="{pre}assets/css/bs-well-cluster.css?v={ASSET_V}">'
    )
    head = f'''<!DOCTYPE html>
<html lang="{lang}"{' dir="rtl"' if lang == "he" else ""}>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=5.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="index,follow">
<link rel="icon" href="{pre}assets/images/favicon.ico">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Open+Sans:wght@300;400;600;700&display=swap" rel="stylesheet">
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="article">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{ogimage}">
<meta property="og:site_name" content="BroService.in.th">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{ogimage}">
{chr(10).join(alts)}
{ld_scripts}
{css_chain}
</head>'''
    return head

# ---------------------------------------------------------------------------
def render_process(data, lang):
    t = T[lang]
    steps = t["stages"]
    lis = []
    for i, (title, desc) in enumerate(steps, 1):
        lis.append(f'<li class="wc-flow-step" data-step="{i}"><span class="wc-flow-num">{i}</span>'
                   f'<h3>{esc(title)}</h3><p>{esc(desc)}</p></li>')
    return f'''
<section class="wc-process" id="process" data-wc-flow>
  <h2>{esc(t["process_heading"])}</h2>
  <p class="wc-centered-lead">{esc(t["process_intro"])}</p>
  <div class="wc-process-grid">
    <div class="wc-flow-svg" aria-hidden="true">
      <svg viewBox="0 0 220 300" role="img" aria-label="Diagram: stages of a water well">
        <rect class="wc-sky" x="0" y="0" width="220" height="66"/>
        <rect class="wc-soil" x="0" y="66" width="220" height="70"/>
        <rect class="wc-rock" x="0" y="136" width="220" height="164"/>
        <path class="wc-ground" d="M0 66 H220"/>
        <g class="wc-anim wc-anim-1">
          <line x1="52" y1="40" x2="110" y2="155" stroke-dasharray="4 4" class="wc-survey"/>
          <line x1="168" y1="40" x2="110" y2="155" stroke-dasharray="4 4" class="wc-survey"/>
          <circle cx="110" cy="46" r="7" class="wc-pin"/>
        </g>
        <g class="wc-anim wc-anim-2">
          <line x1="110" y1="20" x2="110" y2="250" class="wc-drill"/>
          <polygon points="102,250 118,250 110,268" class="wc-bit"/>
        </g>
        <g class="wc-anim wc-anim-3">
          <rect x="96" y="66" width="12" height="205" class="wc-casing"/>
          <rect x="110" y="66" width="12" height="205" class="wc-casing"/>
          <rect x="104" y="220" width="10" height="48" class="wc-screen"/>
        </g>
        <g class="wc-anim wc-anim-4">
          <circle cx="112" cy="230" r="9" class="wc-pump"/>
          <line x1="112" y1="66" x2="112" y2="230" class="wc-riser"/>
        </g>
        <g class="wc-anim wc-anim-5">
          <path class="wc-pipe" d="M112 70 H190 V30"/>
          <rect x="182" y="30" width="16" height="10" rx="2" class="wc-tap"/>
          <circle cx="190" cy="46" r="3" class="wc-drop"/>
          <circle cx="190" cy="55" r="2" class="wc-drop wc-drop2"/>
        </g>
        <text x="110" y="292" text-anchor="middle" class="wc-svg-cap">Koh Phangan granite / limestone</text>
      </svg>
    </div>
    <ol class="wc-flow">{''.join(lis)}</ol>
  </div>
</section>'''

def render_section(sec, i, lang, data):
    out = [f'<section class="wc-section" id="s{i}"><h2>{esc(sec["h2"])}</h2>']
    for p in sec.get("paras", []):
        out.append(f'<p>{esc(p)}</p>')
    for sub in sec.get("h3s", []):
        out.append(f'<h3>{esc(sub["h3"])}</h3>')
        for p in sub.get("paras", []):
            out.append(f'<p>{esc(p)}</p>')
        if sub.get("bullets"):
            out.append("<ul class=\"wc-list\">" + "".join(f"<li>{esc(b)}</li>" for b in sub["bullets"]) + "</ul>")
    # image after this section if defined
    for im in data.get("images", []):
        if im.get("after_section") == i:
            pre = depth_prefix(lang)
            if im["src"].endswith(".svg"):
                out.append(f'<figure class="wc-fig"><img src="{pre}{im["src"]}?v={ASSET_V}" alt="{esc(im.get("alt",""))}" title="{esc(im.get("alt",""))}" width="800" height="533" loading="lazy" decoding="async" style="background:#fff;border:1px solid #ece4d9;border-radius:12px;">'
                           f'<figcaption>{esc(im.get("caption",""))}</figcaption></figure>')
            else:
                out.append(f'<figure class="wc-fig"><picture>'
                           f'<source srcset="{pre}{im["src"]}?v={ASSET_V}" type="image/webp">'
                           f'<img src="{pre}{im["src"].rsplit(".",1)[0]}.jpg?v={ASSET_V}" alt="{esc(im.get("alt",""))}" title="{esc(im.get("alt",""))}" width="800" height="533" loading="lazy" decoding="async">'
                           f'</picture><figcaption>{esc(im.get("caption",""))}</figcaption></figure>')
    out.append("</section>")
    return "".join(out)

def render_price(price, lang):
    if not price:
        return ""
    t = T[lang]
    head = "".join(f"<th>{esc(h)}</th>" for h in price["head"])
    rows = "".join("<tr>" + "".join(f'<td data-label="{esc(price["head"][j])}">{esc(c)}</td>' for j, c in enumerate(r)) + "</tr>" for r in price["rows"])
    note = price.get("note") or t["price_note"]
    return f'''
<section class="wc-price" id="prices">
  <h2>{esc(price.get("caption",""))}</h2>
  <div class="wc-table-wrap"><table class="wc-table bs-cards"><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>
  <p class="wc-note">{esc(note)}</p>
  <div class="wc-center"><a class="wc-btn wc-btn-primary" href="https://t.me/BroService_kpg_bot">{esc(t["getaquote"])}</a>
  <a class="wc-btn wc-btn-wa" href="https://wa.me/+66808705704" target="_blank" rel="noopener">{esc(t["whatsapp"])}</a></div>
</section>'''

def render_faq(faq, lang):
    if not faq:
        return ""
    t = T[lang]
    items = "".join(f'<details class="wc-faq-item"><summary>{esc(x["q"])}</summary><div class="wc-faq-a"><p>{esc(x["a"])}</p></div></details>' for x in faq)
    return f'<section class="wc-faq" id="faq"><h2>{esc(t["faq"])}</h2>{items}</section>'

def render_services(data, lang):
    cards = data.get("services") or []
    if not cards:
        return ""
    t = T[lang]
    pre = depth_prefix(lang)
    out = [f'<section class="wc-services" id="services"><h2>{esc(t["services"])}</h2><div class="wc-grid">']
    for c in cards:
        href = rel_between(lang, data["slug"], lang, c["slug"])
        out.append(
            f'<a class="wc-card" href="{href}">'
            f'<img src="{pre}assets/images/{c["img"]}?v={ASSET_V}" alt="{esc(c.get("alt", c["title"]))}" title="{esc(c.get("alt", c["title"]))}" width="400" height="240" loading="lazy" decoding="async">'
            f'<h3>{esc(c["title"])}</h3><p>{esc(c["desc"])}</p><span class="wc-card-go">{esc(c.get("go", "Open service →"))}</span></a>')
    out.append("</div></section>")
    return "".join(out)

def render_related(related, lang):
    if not related:
        return ""
    t = T[lang]
    items = "".join(f'<li><a href="{esc(r["href"])}">{esc(r["label"])}</a></li>' for r in related)
    return f'<section class="wc-related" id="related"><h2>{esc(t["related"])}</h2><ul>{items}</ul></section>'

def render_page(data, lang, header, footer, style, tail_scripts):
    t = T[lang]
    slug = data["slug"]
    pre = depth_prefix(lang)
    h1 = esc(data["h1"])
    # breadcrumbs visible
    if slug == PARENT:
        crumbs = [(t["home"], pre), (t["hub"], "../"), (h1, None)]
    else:
        crumbs = [(t["home"], pre), (t["hub"], "../"),
                  (esc(t.get("parent") or T[lang]["parent"]), rel_between(lang, slug, lang, PARENT)), (h1, None)]
    crumb_html = ' › '.join(f'<a href="{u}">{n}</a>' if u else f'<span aria-current="page">{n}</span>' for n, u in crumbs)

    direct = data.get("direct_answer") or []
    stats = data.get("stats") or []
    stats_html = ""
    if stats:
        stats_html = '<div class="wc-stats">' + "".join(
            f'<div class="wc-stat"><div class="wc-stat-v">{esc(s["v"])}</div><div class="wc-stat-k">{esc(s["k"])}</div></div>' for s in stats) + "</div>"

    toc = []
    if data.get("services"): toc.append(("services", t["services"]))
    toc.append(("process", t["timeline"]))
    for i, sec in enumerate(data.get("sections", []), 1): toc.append((f"s{i}", sec["h2"]))
    if data.get("price"): toc.append(("prices", data["price"].get("caption", "")))
    toc.append(("faq", t["faq"]))
    toc_html = '<nav class="wc-toc" aria-label="' + esc(t["onpage"]) + '"><span class="wc-toc-label">' + esc(t["onpage"]) + '</span>' + "".join(
        f'<a href="#{a}">{esc(b)}</a>' for a, b in toc) + '</nav>'

    sections = "".join(render_section(s, i, lang, data) for i, s in enumerate(data.get("sections", []), 1))
    hero_img = data["hero_image"]
    hero_alt = esc(hero_img.get("alt", ""))
    if hero_img["src"].endswith(".svg"):
        _hero_img_html = f'<img src="{pre}{hero_img["src"]}?v={ASSET_V}" alt="{hero_alt}" title="{hero_alt}" width="1200" height="675" fetchpriority="high" decoding="async" style="background:#fff;">'
    else:
        _hero_img_html = (f'<picture><source srcset="{pre}{hero_img["src"]}?v={ASSET_V}" type="image/webp">'
                          f'<img src="{pre}{hero_img["src"].rsplit(".",1)[0]}.jpg?v={ASSET_V}" alt="{hero_alt}" title="{hero_alt}" width="1200" height="675" fetchpriority="high" decoding="async"></picture>')
    hero = f'''
<section class="wc-hero">
  <figure class="wc-hero-media">{_hero_img_html}<figcaption>{esc(hero_img.get("caption",""))}</figcaption></figure>
  <div class="wc-hero-copy">
    <div class="hero-pill"><span class="pulse-dot"></span> {esc(t["pill"])}</div>
    <h1 class="gradient-h1">{h1}</h1>
    <p class="wc-lead">{esc(data.get("lead",""))}</p>
    <div class="wc-cta-row">
      <a class="wc-btn wc-btn-primary" href="https://t.me/BroService_kpg_bot">{esc(t["quote"])}</a>
      <a class="wc-btn wc-btn-wa" href="https://wa.me/+66808705704" target="_blank" rel="noopener">{esc(t["whatsapp"])}</a>
    </div>
  </div>
</section>'''

    body = f'''
{header}
<div class="usp-bar">{''.join(f'<span>{esc(x)}</span>' for x in t["usp"])}</div>
<nav class="breadcrumbs" aria-label="Breadcrumb"><div class="container">{crumb_html}</div></nav>
<main id="content"><div class="container wc-wrap">
{hero}
<div class="direct-answer-box"><h2 class="wc-da-title">⚡ {esc(t["quick"])}</h2>{''.join(f'<p>{esc(p)}</p>' for p in direct)}</div>
{stats_html}
{toc_html}
{render_services(data, lang)}
{render_process(data, lang)}
{sections}
{render_price(data.get("price"), lang)}
{render_faq(data.get("faq"), lang)}
<section class="wc-cta" id="contact"><h2>{esc(data.get("cta_title", t["cta_title"]))}</h2><p>{esc(data.get("cta_text", t["cta_text"]))}</p>
<div class="wc-cta-row"><a class="wc-btn wc-btn-primary" href="https://t.me/BroService_kpg_bot">✈️ @BroService_kpg_bot</a><a class="wc-btn wc-btn-wa" href="https://wa.me/+66808705704" target="_blank" rel="noopener">💬 WhatsApp</a></div>
<p class="wc-hours">8:00–20:00, 7 days a week · {esc(data.get("phone_note", "Thong Sala · Srithanu · Baan Tai · Chaloklum · Haad Rin"))}</p></section>
{render_related(data.get("related"), lang)}
</div></main>
{footer}
<script>
(function(){{var b=document.getElementById('menuToggle'),d=document.getElementById('mobileDrawer'),o=document.getElementById('drawerOverlay'),c=document.getElementById('drawerClose');if(!b||!d||!o)return;function op(){{d.classList.add('open');o.classList.add('open');}}function cl(){{d.classList.remove('open');o.classList.remove('open');}}b.addEventListener('click',op);o.addEventListener('click',cl);if(c)c.addEventListener('click',cl);d.querySelectorAll('a').forEach(function(a){{a.addEventListener('click',cl);}});}})();
</script>
<script src="{pre}assets/js/bs-well-process.js?v={ASSET_V}" defer></script>
</body>
</html>'''

    return build_head(data, lang, slug) + body

# ---------------------------------------------------------------------------
def word_count(text):
    return len(re.findall(r"[\w\u0590-\u05FF\u0E00-\u0E7F]+(?:['-][\w\u0590-\u05FF\u0E00-\u0E7F]+)*", text))

def content_word_count(data, lang):
    parts = [data.get("lead",""), data.get("cta_text","")]
    parts += data.get("direct_answer", [])
    parts += [s["v"] + " " + s["k"] for s in data.get("stats", [])]
    parts += [a + " " + b for a, b in data.get("process", [])]
    for s in data.get("sections", []):
        parts.append(s["h2"]); parts += s.get("paras", [])
        for h in s.get("h3s", []):
            parts.append(h["h3"]); parts += h.get("paras", []); parts += h.get("bullets", [])
    for row in (data.get("price") or {}).get("rows", []):
        parts += row
    for x in data.get("faq", []):
        parts += [x["q"], x["a"]]
    text = " ".join(parts)
    if lang == "th":
        try:
            from pythainlp.tokenize import word_tokenize
            toks = [w for w in word_tokenize(text, keep_whitespace=False) if w.strip()]
            return len([w for w in toks if any(ch.isalnum() or "\u0e00" <= ch <= "\u0e7f" for ch in w)])
        except Exception:
            pass
    return word_count(text)

def load_content():
    out = {}
    for lang in LANGS:
        for slug in ALL_SLUGS:
            p = CONTENT_DIR / lang / f"{slug}.json"
            if p.exists():
                out[(lang, slug)] = json.loads(p.read_text(encoding="utf-8"))
            elif lang == "en":
                print(f"MISSING content: {p}")
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--slug")
    ap.add_argument("--lang")
    ap.add_argument("--min-words", type=int, default=1500)
    args = ap.parse_args()
    content = load_content()
    missing = [f"{l}/{s}" for l in LANGS for s in ALL_SLUGS if (l, s) not in content]
    if missing and not args.check and not args.slug and not args.lang:
        print("Missing content files:", missing[:20])
        sys.exit(2)
    chrome = {l: chrome_from_parent(l) for l in LANGS}
    failures = 0
    for lang in LANGS:
        for slug in ALL_SLUGS:
            if args.lang and lang != args.lang: continue
            if args.slug and slug != args.slug: continue
            data = content.get((lang, slug))
            if data is None:
                continue
            wc = content_word_count(data, lang)
            flag = "" if wc >= args.min_words else f"  <-- under {args.min_words}"
            if args.check:
                print(f"{lang:2} {slug:32} words={wc:5}{flag}")
                continue
            if wc < args.min_words:
                failures += 1
            header, footer, style, tail = chrome[lang]
            header = adapt_header(header, lang, slug)
            footer = adapt_footer(footer, lang)
            doc = render_page(data, lang, header, footer, style, tail)
            # inject base style block that came from the parent page
            if style and style not in doc:
                doc = doc.replace("</head>", style + "\n</head>", 1)
            rel = rel_page(lang, slug)
            (ROOT / rel).parent.mkdir(parents=True, exist_ok=True)
            (ROOT / rel).write_text(doc, encoding="utf-8")
            print(f"wrote {rel} ({len(doc)} bytes, words={wc}{flag})")
    if failures:
        print(f"failures (under {args.min_words} words): {failures}")
        sys.exit(1)

if __name__ == "__main__":
    main()

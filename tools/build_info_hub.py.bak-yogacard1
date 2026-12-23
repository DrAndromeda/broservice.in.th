#!/usr/bin/env python3
"""Build the /info/ hub pages (EN/RU/TH/HE) as a visual Info Hub.

Reuses the chrome/head normalisation of tools/build_info_pages.py
(header/footer verbatim, lang+dir, canonical, hreflang, JSON-LD) but
replaces the article body with:
  hero -> search + category filters -> card grid (44 pages) ->
  bottom explanatory block -> FAQ cards.

Data: tools/info_content/<lang>/<slug>.json (title/description/h1...),
card tiles: assets/images/info-cards/<slug>.webp (800x450).

Usage:
  python3 tools/build_info_hub.py --check      # audit only
  python3 tools/build_info_hub.py --lang en    # build one language
  python3 tools/build_info_hub.py --all        # all languages that have data
"""
import argparse, html, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import build_info_pages as bip  # reuse esc/url_path/lang_of/main_words/chrome

DOMAIN = bip.DOMAIN
LANGS = bip.LANGS

# Approved category map (Appendix C): slug -> category index (0-9)
CATEGORIES = [
    ["emergency", "visas", "visa-assistance", "ferries", "sim-cards", "currency-exchange", "money-exchange"],
    ["bike-rental", "car-rental", "taxi"],
    ["housing-rental", "real-estate"],
    ["telegram-chats", "useful", "services", "shops", "cafes"],
    ["places", "beaches", "interesting", "cameras"],
    ["water-activities", "sports-games", "parties", "party-schedule", "calendar", "massage-spa"],
    ["kids", "insurance"],
    ["studio-rental"],
    ["blog", "faq", "pangan-dictionary", "save-equipment", "important", "investments"],
    ["whats-new", "contacts", "advertising", "donation", "4-20-project", "forma-architecture", "creativelab-agency"],
]

# Service cards in the hub: pages that live OUTSIDE /info/ (site-root service
# pages). Rendered from SERVICE_CARDS data (h1/description per lang), linked
# with a ../<slug>/ prefix, image from assets/images/<slug>.webp.
# key: (category index, target page slug relative to locale root)
SERVICE_CARDS = {
    "well-drilling-koh-phangan": {
        "cat": 3,  # Island Life & Community
        "h1": {
            "en": "Well Drilling on Koh Phangan",
            "ru": "Бурение скважины на Ко Пхангане",
            "th": "เจาะบ่อน้ำบนเกาะพะงัน",
            "he": "קידוח באר מים בקו פנגן",
        },
        "description": {
            "en": "Well drilling and borehole installation on Koh Phangan: site assessment, drilling depth, water quality and pump setup. BroService coordinates trusted local drillers and checks the result.",
            "ru": "Бурение скважин на Ко Пхангане: оценка участка, глубина, качество воды, установка насоса. BroService координирует проверенные местные бригады и проверяет результат.",
            "th": "เจาะบ่อน้ำบนเกาะพะงัน: ประเมินหน้างาน ความลึก คุณภาพน้ำ ติดตั้งปั๊ม BroService ประสานทีมเจาะท้องถิ่นและตรวจผลงาน",
            "he": "קידוח באר מים בקו פנגן: הערכת אתר, עומק, איכות מים והתקנת משאבה. BroService מתאם צוותי קידוח מקומיים ובודק את התוצאה.",
        },
    },
    "sound-healing-koh-phangan": {
        "cat": 5,  # Activities & Entertainment
        "h1": {
            "en": "Sound Healing on Koh Phangan",
            "ru": "Звукотерапия на Ко Пхангане",
            "th": "เสียงรักษาบนเกาะพะงัน",
            "he": "ריפוי בצלילים בקו פנגן",
        },
        "description": {
            "en": "Sound healing and sound bath sessions on Koh Phangan: singing bowls, gongs and guided relaxation for individuals and groups. Book through BroService.",
            "ru": "Звукотерапия на Ко Пхангане: поющие чаши, гонги и направляемая релаксация, индивидуально и в группах. Бронирование через BroService.",
            "th": "เสียงรักษาบนเกาะพะงัน: ชามร้อง ฆ้อง และการผ่อนคลายแบบมีผู้นำ ทั้งรายบุคคลและกลุ่ม จองผ่าน BroService",
            "he": "ריפוי בצלילים בקו פנגן: קערות זמר, גונגים והרפיה מונחית, אישית ובקבוצות. הזמנה דרך BroService.",
        },
    },
}
SERVICE_CARD_ORDER = {  # insert position within each category's card list
    "well-drilling-koh-phangan": (3, 3),  # (category, position) after 'services'
    "sound-healing-koh-phangan": (5, 5),  # after 'massage-spa'
}
SLUG_CAT = {}
for i, slugs in enumerate(CATEGORIES):
    for s in slugs:
        SLUG_CAT[s] = i
ALL_SLUGS = [s for slugs in CATEGORIES for s in slugs]

UI = {
    "en": dict(
        cat_names=["Essential Information", "Transport & Rentals", "Accommodation & Real Estate",
                   "Island Life & Community", "Places & Beaches", "Activities & Entertainment",
                   "Family & Health", "Business & Creative Spaces", "Guides & Articles", "About BroService"],
        hero_h1="Koh Phangan Info Hub",
        hero_sub="Everything you need to know about Koh Phangan — local services, island life, transportation, accommodation, events, useful guides and essential information.",
        search_ph="Search guides… e.g. ferry, visa, bike",
        all="All", guides="guides", no_results="No guides match your search. Try another word or category.",
        open_guide="Open guide",
        quick=["emergency", "visas", "ferries", "bike-rental"],
        quick_title="Start here",
        bottom_h2="What is the Koh Phangan Info Hub?",
        bottom_blocks=[
            ("One directory for island life",
             "The BroService Info Hub brings together the practical knowledge of Koh Phangan in one place: arrivals and ferries, visas and documents, money and SIM cards, housing, transport, beaches, events and everyday services. Instead of scattered chats and outdated posts, each topic is gathered into a single maintained guide."),
            ("Who it is for",
             "The hub serves tourists planning a trip, expats settling on the island, residents solving everyday questions, and anyone considering a longer stay or a move to Koh Phangan, Surat Thani, Thailand. Beginners get orientation; long-term residents get quick answers without digging through old threads."),
            ("How to use the guides",
             "Use search and the category filters above to jump straight to a topic, or browse the cards by theme. Each guide opens with a short direct answer, then practical sections, tables and FAQs. Always check the date-sensitive details — ferry times, visa rules and prices — against official sources before you rely on them."),
            ("More than information",
             "BroService is the local service team behind this hub: water and flower delivery, cleaning, plumbers, electricians, AC and bike service, and property help across Thong Sala, Srithanu, Haad Rin, Baan Tai and Chaloklum. If a guide does not cover your case, message us — we will point you to the right local solution."),
        ],
        faq_title="Frequently asked questions about the Info Hub",
    ),
    "ru": dict(
        cat_names=["Важная информация", "Транспорт и аренда", "Жильё и недвижимость",
                   "Жизнь на острове и сообщество", "Места и пляжи", "Активности и развлечения",
                   "Семья и здоровье", "Бизнес и творческие пространства", "Руководства и статьи", "О BroService"],
        hero_h1="Информационный центр Ко Пангана",
        hero_sub="Всё, что нужно знать о Ко Пангане: местные услуги, жизнь на острове, транспорт, жильё, события, полезные руководства и важная информация.",
        search_ph="Поиск по руководствам… например: паром, виза, байк",
        all="Все", guides="руководств", no_results="По вашему запросу ничего не нашлось. Попробуйте другое слово или категорию.",
        open_guide="Открыть руководство",
        quick=["emergency", "visas", "ferries", "bike-rental"],
        quick_title="Начните отсюда",
        bottom_h2="Что такое информационный центр Ко Пангана?",
        bottom_blocks=[
            ("Один справочник жизни на острове",
             "Info Hub от BroService собирает практические знания о Ко Пангане в одном месте: прибытие и паромы, визы и документы, деньги и SIM-карты, жильё, транспорт, пляжи, события и повседневные услуги. Вместо разрозненных чатов и устаревших постов каждая тема собрана в одно поддерживаемое руководство."),
            ("Для кого этот каталог",
             "Хаб полезен туристам, планирующим поездку, экспатам, обживающимся на острове, жителям, решающим повседневные вопросы, и тем, кто рассматривает длительное проживание или переезд на Ко Панган, Сураттхани, Таиланд. Новичкам он даёт ориентир, а давним жителям — быстрые ответы без рытья старых тем."),
            ("Как пользоваться руководствами",
             "Используйте поиск и фильтры категорий выше, чтобы сразу перейти к нужной теме, или листайте карточки по разделам. Каждое руководство начинается с краткого прямого ответа, затем идут практические разделы, таблицы и ответы на вопросы. Даты, расписания паромов, визовые требования и цены всегда сверяйте с официальными источниками."),
            ("Больше, чем информация",
             "BroService — местная сервисная команда, создавшая этот хаб: доставка воды и цветов, уборка, сантехники, электрики, кондиционеры и сервис байков, помощь с недвижимостью в Тхонгсале, Сритану, Хаадрине, Бантае и Чалоклуме. Если руководство не покрывает ваш случай — напишите нам, подскажем правильно."),
        ],
        faq_title="Частые вопросы об Info Hub",
    ),
    "th": dict(
        cat_names=["ข้อมูลสำคัญ", "การเดินทางและเช่ายานพาหนะ", "ที่พักและอสังหาริมทรัพย์",
                   "ชีวิตบนเกาะและชุมชน", "สถานที่และชายหาด", "กิจกรรมและความบันเทิง",
                   "ครอบครัวและสุขภาพ", "ธุรกิจและพื้นที่สร้างสรรค์", "คู่มือและบทความ", "เกี่ยวกับ BroService"],
        hero_h1="ศูนย์ข้อมูลเกาะพะงัน",
        hero_sub="ทุกสิ่งที่คุณต้องรู้เกี่ยวกับเกาะพะงัน — บริการในท้องถิ่น ชีวิตบนเกาะ การเดินทาง ที่พัก กิจกรรม คู่มือที่เป็นประโยชน์ และข้อมูลจำเป็น",
        search_ph="ค้นหาคู่มือ… เช่น เรือเฟอร์รี่ วีซ่า มอเตอร์ไซค์",
        all="ทั้งหมด", guides="คู่มือ", no_results="ไม่พบคู่มือที่ตรงกับคำค้นหา ลองคำอื่นหรือหมวดอื่น",
        open_guide="เปิดคู่มือ",
        quick=["emergency", "visas", "ferries", "bike-rental"],
        quick_title="เริ่มที่นี่",
        bottom_h2="ศูนย์ข้อมูลเกาะพะงันคืออะไร?",
        bottom_blocks=[
            ("สารบัญเดียวสำหรับชีวิตบนเกาะ",
             "Info Hub ของ BroService รวบรวมความรู้เชิงปฏิบัติเกี่ยวกับเกาะพะงันไว้ในที่เดียว: การเดินทางมาถึงและเรือเฟอร์รี่ วีซ่าและเอกสาร เงินและซิมการ์ด ที่พัก การเดินทาง ชายหาด กิจกรรม และบริการในชีวิตประจำวัน แทนแชทกระจัดกระจายและโพสต์เก่า ๆ แต่ละหัวข้อถูกรวบรวมเป็นคู่มือเดียวที่ดูแลอัปเดตอย่างต่อเนื่อง"),
            ("เหมาะสำหรับใคร",
             "ศูนย์ข้อมูลนี้ช่วยนักท่องเที่ยวที่วางแผนเดินทาง ชาวต่างชาติที่มาตั้งถิ่นฐาน ผู้อยู่อาศัยที่แก้ปัญหาในชีวิตประจำวัน และผู้ที่กำลังพิจารณาการพำนักระยะยาวหรือย้ายไปเกาะพะงัน จังหวัดสุราษฎร์ธานี ประเทศไทย มือใหม่ใช้เพื่อ orient ส่วนผู้อยู่มานานใช้หาคำตอบเร็วโดยไม่ต้องค้นกระทู้เก่า"),
            ("วิธีใช้คู่มือ",
             "ใช้ช่องค้นหาและตัวกรองหมวดด้านบนเพื่อข้ามไปยังหัวข้อโดยตรง หรือเรียกดูการ์ดตามธีม คู่มือแต่ละฉบับเปิดด้วยคำตอบสั้น ๆ ที่ตรงประเด็น ตามด้วยหัวข้อเชิงปฏิบัติ ตาราง และคำถามที่พบบ่อย ควรตรวจสอบรายละเอียดที่เปลี่ยนแปลงตามเวลา เช่น เวลาเรือเฟอร์รี่ กฎวีซ่า และราคา จากแหล่งทางการก่อนตัดสินใจเสมอ"),
            ("มากกว่าข้อมูล",
             "BroService คือทีมบริการท้องถิ่นผู้สร้างศูนย์ข้อมูลนี้: บริการส่งน้ำและดอกไม้ ทำความสะอาด ช่างประปา ช่างไฟฟ้า แอร์และซ่อมมอเตอร์ไซค์ รวมถึงความช่วยเหลือด้านที่พักในท้องศาลา ศรีธนู หาดริน บ้านใต้ และโฉลกหลำ หากคู่มือไม่ครอบคลุมกรณีของคุณ ส่งข้อความหาเราได้ เราจะแนะนำทางออกที่ถูกต้องในท้องถิ่นให้"),
        ],
        faq_title="คำถามที่พบบ่อยเกี่ยวกับศูนย์ข้อมูล",
    ),
    "he": dict(
        cat_names=["מידע חיוני", "תחבורה והשכרות", "מגורים ונדל״ן",
                   "חיים על האי וקהילה", "מקומות וחופים", "פעילויות ובידור",
                   "משפחה ובריאות", "עסקים וחללים יצירתיים", "מדריכים ומאמרים", "על BroService"],
        hero_h1="מרכז המידע של קו פנגן",
        hero_sub="כל מה שצריך לדעת על קו פנגן — שירותים מקומיים, חיי האי, תחבורה, מגורים, אירועים, מדריכים שימושיים ומידע חיוני.",
        search_ph="חיפוש במדריכים… למשל: מעבורת, ויזה, אופנוע",
        all="הכול", guides="מדריכים", no_results="לא נמצאו מדריכים התואמים את החיפוש. נסו מילה או קטגוריה אחרת.",
        open_guide="פתיחת המדריך",
        quick=["emergency", "visas", "ferries", "bike-rental"],
        quick_title="התחילו כאן",
        bottom_h2="מהו מרכז המידע של קו פנגן?",
        bottom_blocks=[
            ("מדריך אחד לחיי האי",
             "מרכז המידע של BroService מרכז את הידע המעשי על קו פנגן במקום אחד: הגעה ומעבורות, ויזות ומסמכים, כסף וכרטיסי SIM, מגורים, תחבורה, חופים, אירועים ושירותי יומיום. במקום צ׳אטים מפוזרים ופוסטים מיושנים, כל נושא מקובץ למדריך אחד מעודכן ומתוחזק."),
            ("למי הוא מיועד",
             "המרכז משרת תיירים המתכננים טיול, גולים המתיישבים באי, תושבים הפותרים שאלות יומיומיות וכל מי ששוקל שהות ארוכה או מעבר לקו פנגן, סוראט תאני, תאילנד. מתחילים מקבלים הכוונה, ותושבים ותיקים מוצאים תשובות מהירות בלי לחפור בשרשורים ישנים."),
            ("איך להשתמש במדריכים",
             "השתמשו בחיפוש ובמסנני הקטגוריות למעלה כדי להגיע ישירות לנושא, או דפדפו בכרטיסים לפי נושא. כל מדריך נפתח בתשובה קצרה וישירה, ואז בסעיפים מעשיים, טבלאות ושאלות נפוצות. פרטים רגישי־זמן — זמני מעבורות, כללי ויזה ומחירים — יש לאמת תמיד מול מקורות רשמיים."),
            ("יותר ממידע",
             "BroService היא צוות השירות המקומי שמאחורי המרכז הזה: משלוחי מים ופרחים, ניקיון, אינסטלציה, חשמל, מזגנים ושירות אופנועים, ועזרה בנכסים בתונג סאלה, סרי טאנו, האד רין, באן טאי וצ׳אלוקלום. אם מדריך לא מכסה את המקרה שלכם — שלחו לנו הודעה ונכוון לפתרון המקומי הנכון."),
        ],
        faq_title="שאלות נפוצות על מרכז המידע",
    ),
}

HUB_CSS = """
<style>
.infohub{max-width:1100px;margin:0 auto;padding:0 15px 10px;font-family:inherit}
.infohub-hero{background:linear-gradient(135deg,#e88800,#c47000);color:#fff;border-radius:24px;padding:36px 28px 28px;margin:18px 0 22px;box-shadow:0 8px 24px rgba(196,112,0,.35)}
.infohub-hero h1{font-size:clamp(28px,5vw,42px);font-weight:900;line-height:1.12;margin:0 0 10px;color:#fff}
.infohub-hero p{font-size:clamp(15px,2.4vw,18px);line-height:1.55;margin:0 0 18px;color:rgba(255,255,255,.96);max-width:760px}
.infohub-quick{display:flex;flex-wrap:wrap;gap:10px;align-items:center}
.infohub-quick .qlabel{font-size:13px;font-weight:700;text-transform:uppercase;letter-spacing:.06em;color:rgba(255,255,255,.85);width:100%}
.infohub-quick a{background:rgba(255,255,255,.16);border:1px solid rgba(255,255,255,.45);color:#fff;border-radius:999px;padding:9px 16px;font-size:14px;font-weight:700;text-decoration:none}
.infohub-quick a:hover{background:#fff;color:#9a3412}
.infohub-tools{position:sticky;top:8px;z-index:20;background:rgba(255,255,255,.96);backdrop-filter:blur(6px);border:1px solid #e7e5e4;border-radius:18px;padding:16px;box-shadow:0 4px 16px rgba(0,0,0,.07);margin:0 0 20px}
.infohub-tools label{font-size:13px;font-weight:700;color:#44403c;display:block;margin:0 0 6px}
.infohub-search{width:100%;box-sizing:border-box;border:2px solid #fdba74;border-radius:12px;padding:12px 14px;font-size:16px;background:#fffaf5;color:#1c1917}
.infohub-search:focus{outline:none;border-color:#e88800;background:#fff;box-shadow:0 0 0 3px rgba(232,136,0,.22)}
.infohub-filters{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}
.infohub-filters button{border:1.5px solid #e7e5e4;background:#fff;color:#44403c;border-radius:999px;padding:8px 14px;font-size:13.5px;font-weight:700;cursor:pointer;min-height:40px}
.infohub-filters button:hover{border-color:#e88800;color:#9a3412}
.infohub-filters button.active{background:#e88800;border-color:#e88800;color:#fff}
.infohub-count{font-size:13px;color:#78716c;margin-top:10px}
.infohub-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
@media (max-width:1000px){.infohub-grid{grid-template-columns:repeat(3,1fr)}}
@media (max-width:720px){.infohub-grid{grid-template-columns:repeat(2,1fr);gap:12px}}
@media (max-width:420px){.infohub-grid{grid-template-columns:1fr}}
.info-card{display:flex;flex-direction:column;background:#fff;border:1px solid #e7e5e4;border-radius:18px;overflow:hidden;text-decoration:none;color:inherit;box-shadow:0 2px 8px rgba(0,0,0,.05);transition:transform .18s ease,box-shadow .18s ease}
.info-card:hover{transform:translateY(-3px);box-shadow:0 10px 22px rgba(0,0,0,.12)}
.info-card img{width:100%;height:150px;object-fit:cover;display:block;background:#fed7aa}
@media (max-width:720px){.info-card img{height:118px}}
.info-card-body{padding:14px 16px 16px;display:flex;flex-direction:column;gap:7px;flex:1}
.info-card-cat{align-self:flex-start;font-size:11px;font-weight:800;text-transform:uppercase;letter-spacing:.05em;color:#9a3412;background:#fff7ed;border:1px solid #fed7aa;border-radius:999px;padding:3px 9px}
.info-card h2{font-size:16.5px;font-weight:800;line-height:1.3;margin:0;color:#1c1917}
.info-card p{font-size:13.5px;line-height:1.5;color:#57534e;margin:0;flex:1}
.info-card .go{font-size:13.5px;font-weight:800;color:#c47000}
.infohub-noresults{display:none;border:1.5px dashed #fdba74;background:#fffaf5;border-radius:16px;padding:26px;text-align:center;color:#9a3412;font-weight:700;margin:0 0 24px}
.infohub-bottom{background:#fff;border:1px solid #e7e5e4;border-radius:20px;padding:28px 24px;margin:30px 0 8px;box-shadow:0 2px 10px rgba(0,0,0,.05)}
.infohub-bottom h2{font-size:24px;font-weight:900;color:#1c1917;margin:0 0 16px}
.infohub-bottom h3{font-size:17px;font-weight:800;color:#9a3412;margin:18px 0 6px}
.infohub-bottom p{font-size:15px;line-height:1.65;color:#44403c;margin:0 0 10px}
.infohub-bottom a{color:#c47000;font-weight:700}
@media (max-width:720px){
.infohub-tools{padding:10px 12px}
.infohub-filters{flex-wrap:nowrap;overflow-x:auto;-webkit-overflow-scrolling:touch;scrollbar-width:none;padding-bottom:2px}
.infohub-filters::-webkit-scrollbar{display:none}
.infohub-filters button{flex:0 0 auto;white-space:nowrap}
}
[dir="rtl"] .infohub-hero,[dir="rtl"] .infohub-bottom{text-align:right}
[dir="rtl"] .info-card-cat{align-self:flex-start}
[dir="rtl"] .infohub-quick a{direction:rtl}
</style>
"""

HUB_JS = """
<script>
(function(){
  var grid=document.getElementById('infohub-grid');
  var search=document.getElementById('infohub-search');
  var count=document.getElementById('infohub-count');
  var nores=document.getElementById('infohub-noresults');
  var buttons=Array.prototype.slice.call(document.querySelectorAll('.infohub-filters button'));
  var cards=Array.prototype.slice.call(grid.querySelectorAll('.info-card'));
  var activeCat='all';
  function apply(){
    var q=(search.value||'').trim().toLowerCase();
    var shown=0;
    cards.forEach(function(card){
      var cat=card.getAttribute('data-cat');
      var hay=(card.getAttribute('data-search')||'').toLowerCase();
      var okCat=(activeCat==='all'||cat===activeCat);
      var okQ=(!q||hay.indexOf(q)!==-1);
      var show=okCat&&okQ;
      card.style.display=show?'':'none';
      if(show) shown++;
    });
    count.textContent=shown+' '+count.getAttribute('data-word');
    nores.style.display=shown===0?'block':'none';
  }
  buttons.forEach(function(btn){
    btn.addEventListener('click',function(){
      buttons.forEach(function(b){b.classList.remove('active');b.setAttribute('aria-pressed','false');});
      btn.classList.add('active');btn.setAttribute('aria-pressed','true');
      activeCat=btn.getAttribute('data-filter');apply();
    });
  });
  if (search) search.addEventListener('input',apply);
  apply();
})();
</script>
"""


def load(lang, slug):
    f = ROOT / "tools" / "info_content" / lang / f"{slug}.json"
    if not f.exists():
        return None
    return json.loads(f.read_text(encoding="utf-8"))


def rel_for(lang, slug="info"):
    if slug == "info":
        return "info/index.html" if lang == "en" else f"{lang}/info/index.html"
    return f"info/{slug}/index.html" if lang == "en" else f"{lang}/info/{slug}/index.html"


def depth_prefix(lang):
    return "../" if lang == "en" else "../../"


def render_service_card(slug, spec, lang, ui, asset_prefix):
    """Card for a service page living at the locale root (outside /info/).

    From EN hub (info/) the target is ../<slug>/; from RU/TH/HE hub
    (<lang>/info/) it is ../../<slug>/ which resolves to the localized service
    page in the same locale. Image: assets/images/<slug>.webp (site root)."""
    ci = spec["cat"]
    cat_name = ui["cat_names"][ci]
    h1 = spec["h1"][lang]
    desc = spec["description"][lang]
    if len(desc) > 170:
        desc = desc[:167].rsplit(" ", 1)[0] + "…"
    link = f"../{slug}/"  # resolves within the same locale from <lang>/info/ and from info/ to root
    img = f"{asset_prefix}assets/images/{slug}.webp?v=20261223hub1"
    search_blob = " ".join([slug.replace("-", " "), h1, spec["description"][lang], cat_name]).lower()
    return (
        f'<a class="info-card" href="{html.escape(link)}" data-cat="{ci}" data-search="{html.escape(search_blob, quote=True)}">'
        f'<img src="{img}" width="800" height="450" loading="lazy" decoding="async" alt="{html.escape(h1, quote=True)}">'
        f'<span class="info-card-body"><span class="info-card-cat">{html.escape(cat_name)}</span>'
        f'<h2>{html.escape(h1)}</h2><p>{html.escape(desc)}</p>'
        f'<span class="go">{html.escape(ui["open_guide"])} →</span></span></a>'
    )


def render_hub(lang):
    ui = UI[lang]
    datasets = {}
    for slug in ALL_SLUGS:
        d = load(lang, slug)
        if d is None:
            return None, f"missing dataset {lang}/{slug}.json"
        datasets[slug] = d
    hub = load(lang, "info")
    if hub is None:
        return None, f"missing hub dataset {lang}/info.json"
    prefix = depth_prefix(lang)  # from /info/ or /<lang>/info/ to site root assets use absolute-ish relative
    # From EN hub (info/) assets: ../assets/... ; from RU hub (ru/info/): ../../assets/...
    asset_prefix = "../" if lang == "en" else "../../"
    quick_html = "".join(
        f'<a href="{esc_slug(slug)}/">{html.escape(datasets[slug]["h1"])}</a>'
        for slug in ui["quick"]
    )
    # initial "all" button + per-category buttons with counts (service cards
    # added to their category counts)
    total = len(ALL_SLUGS) + len(SERVICE_CARDS)
    filter_btns = f'<button type="button" class="active" data-filter="all" aria-pressed="true">{html.escape(ui["all"])} ({total})</button>'
    for i, name in enumerate(ui["cat_names"]):
        n = len(CATEGORIES[i]) + sum(1 for sc in SERVICE_CARDS.values() if sc["cat"] == i)
        filter_btns += f'<button type="button" data-filter="{i}" aria-pressed="false">{html.escape(name)} ({n})</button>'

    cards = []
    # Cards are grouped by category in ALL_SLUGS order. Service cards are
    # spliced in per SERVICE_CARD_ORDER (cat_index, position_in_cat).
    svc_by_cat = {}
    for s_slug, (s_cat, s_pos) in SERVICE_CARD_ORDER.items():
        svc_by_cat.setdefault(s_cat, []).append((s_pos, s_slug))
    for i in svc_by_cat:
        svc_by_cat[i].sort()
    prev_cat = -1
    pos_in_cat = 0
    for slug in ALL_SLUGS:
        ci = SLUG_CAT[slug]
        if ci != prev_cat:
            pos_in_cat = 0
            prev_cat = ci
        while ci in svc_by_cat and svc_by_cat[ci] and svc_by_cat[ci][0][0] <= pos_in_cat:
            _, s_slug = svc_by_cat[ci].pop(0)
            cards.append(render_service_card(s_slug, SERVICE_CARDS[s_slug], lang, ui, asset_prefix))
            pos_in_cat += 1
        d = datasets[slug]
        pos_in_cat += 1
        cat_name = ui["cat_names"][ci]
        img = f"{asset_prefix}assets/images/info-cards/{slug}.webp?v=20261212hub"
        desc = (d.get("description") or "").strip()
        if len(desc) > 170:
            desc = desc[:167].rsplit(" ", 1)[0] + "…"
        search_blob = " ".join([slug.replace("-", " "), d.get("h1", ""), d.get("description", ""), cat_name]).lower()
        cards.append(
            f'<a class="info-card" href="{html.escape(slug)}/" data-cat="{ci}" data-search="{html.escape(search_blob, quote=True)}">'
            f'<img src="{img}" width="800" height="450" loading="lazy" decoding="async" alt="{html.escape(d.get("h1",""), quote=True)}">'
            f'<span class="info-card-body"><span class="info-card-cat">{html.escape(cat_name)}</span>'
            f'<h2>{html.escape(d.get("h1",""))}</h2><p>{html.escape(desc)}</p>'
            f'<span class="go">{html.escape(ui["open_guide"])} →</span></span></a>'
        )
    cards_html = "\n".join(cards)

    bottom_blocks = ""
    for h3, p in ui["bottom_blocks"]:
        bottom_blocks += f"<h3>{html.escape(h3)}</h3><p>{html.escape(p)}</p>"

    faq_html = ""
    faq_items = hub.get("faq") or []
    if faq_items:
        items = "".join(
            f'<details class="faq-details"><summary><span class="faq-q-text">{html.escape(it["q"])}</span></summary>'
            f'<div class="faq-answer"><p>{html.escape(it["a"])}</p></div></details>'
            for it in faq_items
        )
        faq_html = f'<section class="faq-section"><h2 class="text-xl font-bold text-slate-900 mt-10 mb-3">{html.escape(ui["faq_title"])}</h2>{items}</section>'

    body = f"""
{HUB_CSS}
<div class="infohub" style="width:100%;box-sizing:border-box;">
  <section class="infohub-hero" id="s1">
    <h1>{html.escape(ui["hero_h1"])}</h1>
    <p>{html.escape(ui["hero_sub"])}</p>
    <div class="infohub-quick"><span class="qlabel">{html.escape(ui["quick_title"])}</span>{quick_html}</div>
  </section>
  <div class="infohub-tools">
    <label for="infohub-search">{html.escape(ui["search_ph"])}</label>
    <input id="infohub-search" class="infohub-search" type="search" placeholder="{html.escape(ui["search_ph"], quote=True)}" autocomplete="off">
    <div class="infohub-filters" role="group" aria-label="Categories">{filter_btns}</div>
    <div id="infohub-count" class="infohub-count" data-word="{html.escape(ui["guides"])}">{total} {html.escape(ui["guides"])}</div>
  </div>
  <div id="infohub-noresults" class="infohub-noresults">{html.escape(ui["no_results"])}</div>
  <div id="infohub-grid" class="infohub-grid">
{cards_html}
  </div>
  <section class="infohub-bottom">
    <h2>{html.escape(ui["bottom_h2"])}</h2>
    {bottom_blocks}
  </section>
  {faq_html}
</div>
{HUB_JS}
"""
    return body, hub


def esc_slug(s):
    return s


def build_one(lang, write=True):
    rel = rel_for(lang, "info")
    body, hub = render_hub(lang)
    if body is None:
        print(f"FAIL {rel}: {hub}")
        return False
    # hub is the dataset dict on success
    data = hub
    path = ROOT / rel
    if not path.exists():
        print(f"MISSING FILE {rel}")
        return False
    # Reuse bip.rebuild chrome logic by temporarily monkeypatching render_article?
    # Simpler: call bip.rebuild with a shim data whose render is replaced — but rebuild
    # calls bip.render_article internally. We replicate its head/chrome steps here
    # by calling rebuild on a copy approach: temporarily swap bip.render_article.
    orig = bip.render_article
    bip.render_article = lambda data_, lang_, rel_: body
    try:
        doc = bip.rebuild(rel, data)
    finally:
        bip.render_article = orig
    problems, words = bip.check_page(rel, doc, data)
    # hub has no "sections" anchors requirement; check_page tolerates that.
    # Extra checks:
    n_cards = doc.count('class="info-card"')
    has_search = 'id="infohub-search"' in doc
    has_filter = 'data-filter="all"' in doc
    ok = (not problems) and n_cards == len(ALL_SLUGS) + len(SERVICE_CARDS) and has_search and has_filter
    print(f"{'OK ' if ok else 'FAIL'} {rel} words~{words} cards={n_cards} search={has_search} filter={has_filter} problems={problems or '-'}")
    if ok and write:
        path.write_text(doc, encoding="utf-8")
        print(f"  wrote {rel}")
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--lang", default=None)
    ap.add_argument("--all", action="store_true")
    args = ap.parse_args()
    langs = LANGS if args.all else ([args.lang] if args.lang else ["en"])
    failures = 0
    for lang in langs:
        if not build_one(lang, write=not args.check):
            failures += 1
    print("done, failures =", failures)
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()

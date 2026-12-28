# -*- coding: utf-8 -*-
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
    ["housing-rental", "real-estate", "hostel-koh-phangan"],
    ["telegram-chats", "useful", "services", "shops", "cafes", "cleaning", "companies"],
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
    "private-yoga-koh-phangan": {
        "cat": 5,  # Activities & Entertainment
        "h1": {
            "en": "Private Yoga on Koh Phangan",
            "ru": "Индивидуальная йога на Ко Пхангане",
            "th": "โยคะส่วนตัวบนเกาะพะงัน",
            "he": "יוגה פרטית בקו פנגן",
        },
        "description": {
            "en": "Private and individual yoga on Koh Phangan: one-to-one and couple classes, Hatha, Vinyasa, Yin and meditation, at your villa or a studio. BroService books vetted teachers for your schedule.",
            "ru": "Индивидуальная йога на Ко Пхангане: занятия один на один и для пар, хатха, виньяса, инь и медитация, на вилле или в студии. BroService бронирует проверенных преподавателей под ваш график.",
            "th": "โยคะส่วนตัวบนเกาะพะงัน: คลาสตัวต่อตัวและคู่ ฮาธะ วินยาสะ ยินและสมาธิ ที่วิลล่าของคุณหรือในสตูดิโอ BroService จองครูที่ตรวจสอบแล้วตามตารางของคุณ",
            "he": "יוגה פרטית בקו פנגן: שיעורים אישיים ולזוגות, האטה, ויניאסה, יין ומדיטציה, בווילה שלכם או בסטודיו. BroService מזמין מורים שנבדקו לפי הלוח שלכם.",
        },
    },
}
SERVICE_CARD_ORDER = {  # insert position within each category's card list
    "well-drilling-koh-phangan": (3, 3),  # (category, position) after 'services'
    "sound-healing-koh-phangan": (5, 5),  # after 'massage-spa'
    "private-yoga-koh-phangan": (5, 6),  # after sound healing
}
# Service pages living INSIDE /info/ (moved 2026-12-24, Kim): linked as siblings.
INFO_LOCAL_SLUGS = {"well-drilling-koh-phangan"}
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



# Legacy long-form sections restored from HEAD (2026-12-23, Kim feedback:
# card redesign removed the original article text; these blocks put it back
# below the cards). Asset prefixes use {{ASSET}} placeholder replaced at render.
LEGACY_SECTIONS = {
    "en": """<section id="s1"><h2 class="text-xl font-bold text-slate-900 mt-8 mb-3">Start here: arriving and settling in</h2>
<p class="text-slate-700 leading-relaxed mb-4">Most visitors arrive by ferry — either the big car ferries from Surat Thani (Don Sak pier) to Thong Sala, or the fast passenger boats from Koh Samui (Nathon) and Koh Tao. Piers differ: Thong Sala is the island&#x27;s main port and transport hub, Haad Rin pier serves the party beach in the south, and the quieter east-coast piers serve resort boats. The ferries guide lists the main operators, crossing times and what actually happens on the quay, so you are not guessing at the ticket window.</p>
<p class="text-slate-700 leading-relaxed mb-4">Visas deserve attention before travel, not after. Thailand&#x27;s rules for tourists, border runs, retirement, education, remote work and marriage visas change often, and a wrong plan can cost you your flight. Our visa guides explain the documents island immigration offices actually ask for, the 90-day reporting rhythm for long-stay residents, and when to use professional help rather than informal advice.</p>
<p class="text-slate-700 leading-relaxed mb-4">Money and connectivity come next: where to exchange cash, which ATMs charge what, how to buy a SIM or eSIM at the pier, and how mobile banking works once you have a Thai account. Set these three things up in your first week and the rest of island life gets noticeably easier.</p>
<h3 class="text-lg font-bold text-slate-900 mt-6 mb-2">Your first 72 hours on the island</h3>
<ul class="list-disc pl-5 space-y-2 mb-4">
<li>Convert or withdraw enough baht for the first days; rural vendors and songthaew drivers do not take cards.</li>
<li>Buy a Thai SIM/eSIM or confirm roaming; you will need data for maps, Grab-style coordination and ferry updates.</li>
<li>Save the pier names and a location pin of your accommodation — spellings of Thai place names vary wildly.</li>
<li>Keep digital and printed copies of passport bio page, visa and insurance.</li>
</ul>
<figure class="my-6"><img src="{{ASSET}}assets/images/thong-sala-loc.webp" alt="Thong Sala pier town on Koh Phangan" loading="lazy" style="width:100%;height:auto;border-radius:12px;">
<figcaption style="font-size:.85rem;color:#64748b;margin-top:.4rem">Thong Sala — the island&#x27;s port, banks, supermarkets and transport hub.</figcaption>
</figure>
</section>
<section id="s2"><h2 class="text-xl font-bold text-slate-900 mt-8 mb-3">Moving around the island</h2>
<p class="text-slate-700 leading-relaxed mb-4">Koh Phangan has no trains and no metro; movement is by songthaew (shared pickup taxis), private taxis, rented scooters and boats. The ring road connects the main bays, but the west coast around Srithanu and Haad Chao is gentler riding than the steep, winding east-coast tracks. Renting a scooter is freedom and responsibility at once: helmets matter, the licence question matters more than most visitors expect, and rainy-season roads test tyres and nerve alike.</p>
<p class="text-slate-700 leading-relaxed mb-4">Beaches are the island&#x27;s real geography lesson. Haad Rin is the party crescent; Thong Sala is the working port town; Srithanu is the café and wellness village; Chaloklum is the fishing-village north with calm water; Bottle Beach and the east coast are reached by boat or rough track. Choose your base by what you will actually do each day — the island is small, but a daily mountain crossing turns a holiday into a commute.</p>
<figure class="my-6"><img src="{{ASSET}}assets/images/haad-rin-loc.webp" alt="Haad Rin beach on Koh Phangan" loading="lazy" style="width:100%;height:auto;border-radius:12px;">
<figcaption style="font-size:.85rem;color:#64748b;margin-top:.4rem">Haad Rin in the south-east — party beach and ferry pier.</figcaption>
</figure>
</section>
<section id="s3"><h2 class="text-xl font-bold text-slate-900 mt-8 mb-3">Everyday life: shops, cafés, services</h2>
<p class="text-slate-700 leading-relaxed mb-4">Thong Sala holds the supermarkets (Big C, Makro, Tesco Lotus), banks, pharmacies and the Saturday walking-street market. Every village has its own rhythm of family shops, bakeries and minimarts, and 7-Eleven functions as ATM, bill-payment point and late-night lifeline. Our shops and cafés guides map the practical shopping landscape without pretending prices are stable — they are not, so they give ranges and strategies rather than fake precision.</p>
<p class="text-slate-700 leading-relaxed mb-4">Coworking spaces cluster around Srithanu and Thong Sala, with fibre internet that is usually better than the power supply. Laundry, massage, gyms, muay Thai camps and children&#x27;s activities round out a surprisingly complete service life for an island of this size. BroService itself sits in this layer: the service pages on the main site cover cleaning, handyman work, repairs, flower and water delivery, and the guides here explain how island services actually operate.</p>
</section>
<section id="s4"><h2 class="text-xl font-bold text-slate-900 mt-8 mb-3">Money, work and long stays</h2>
<p class="text-slate-700 leading-relaxed mb-4">Long-stay residents settle into a rhythm of monthly rent paid by transfer, 90-day immigration reports, visa extensions and paperwork that rewards organisation. Remote workers need three things: reliable internet, a legal stay basis, and a banking setup that survives audits. Students, retirees, Thai spouses and investors each face different document sets; the visa and insurance guides separate the routes instead of blending them into one reassuring fiction.</p>
<p class="text-slate-700 leading-relaxed mb-4">Property questions — renting a house, buying land through a Thai company, building — carry legal weight that no blog post can replace. Use the real-estate and investment guides to understand the shape of each process, then take contracts to a lawyer before money moves.</p>
</section>
<section id="s5"><h2 class="text-xl font-bold text-slate-900 mt-8 mb-3">Fun, events and community</h2>
<p class="text-slate-700 leading-relaxed mb-4">The island&#x27;s event calendar is famous: the Full Moon Party at Haad Rin draws thousands each lunar month, jungle parties run through the month, and the quieter weeks belong to yoga teacher trainings, ecstatic dances, ice-bath mornings and café meetups. Our party schedule tracks the major recurring events with the practical notes locals actually use — transport home, what to carry, and which nights the island feels full.</p>
<p class="text-slate-700 leading-relaxed mb-4">Community runs through Telegram chats, Facebook groups and a dense web of small businesses: dive schools, boat trips, scooter rentals, art studios, kids&#x27; clubs and gaming lounges. The telegram-chats and interesting-places guides help newcomers find their people without wading through months of old posts.</p>
</section>
<section id="s6"><h2 class="text-xl font-bold text-slate-900 mt-8 mb-3">How to use BroService beyond reading</h2>
<p class="text-slate-700 leading-relaxed mb-4">The guides here are the knowledge layer; the service layer is the main site. Cleaning, handyman repairs, bike service, air-conditioning work, flower delivery and water supply are bookable island services with local crews — useful whether you live here or host guests here.</p>
<p class="text-slate-700 leading-relaxed mb-4">For anything the pages cannot answer — a specific ferry-day plan, a landlord negotiation, a translation, a wedding bouquet for a beach ceremony — one Telegram message to @BroService_kpg_bot starts the conversation. Honest scoping is part of the service: if a task needs a lawyer, an immigration agent or a boat captain at dawn, we will say so and point you the right way.</p>
</section>
<section id="s7"><h2 class="text-xl font-bold text-slate-900 mt-8 mb-3">When something goes wrong</h2>
<p class="text-slate-700 leading-relaxed mb-4">Emergencies on a small island are handled by a small network: the hospital in Thong Sala, private clinics, marine rescue coordination, and a handful of people who actually answer the phone at 3 a.m. Keep the emergency contacts page saved offline, photograph your insurance documents, and know which pier or road junction you would describe to an ambulance driver. The emergency guide lists numbers in the order you would dial them.</p>
<p class="text-slate-700 leading-relaxed mb-4">BroService exists for the in-between problems too: a booking that fell through, a landlord who disappeared, a document nobody can translate, a boat that stopped running. Send one message with the facts and we will tell you honestly whether we can fix it, who on the island can, or what to do next.</p>
</section>
""",
    "ru": """<section id="s1"><h2 class="text-xl font-bold text-slate-900 mt-8 mb-3">С чего начать: прибытие и обустройство</h2>
<p class="text-slate-700 leading-relaxed mb-4">Большинство гостей прибывают на пароме — либо на больших автомобильных паромах из Сураттхани (пирс Донсак) в Тхонгсалу, либо на быстрых пассажирских катерах с Koh Samui (Натхон) и Koh Tao. Пирсы разные: Тхонгсала — главный порт и транспортный узел острова, пирс Хаадрин обслуживает пляж вечеринок на юге, а более тихие пирсы восточного побережья принимают курортные катера. В гиде по паромам перечислены основные перевозчики, время в пути и то, что на самом деле происходит на набережной, — чтобы не гадать у кассы.</p>
<p class="text-slate-700 leading-relaxed mb-4">Визам стоит уделить внимание до поездки, а не после. Тайские правила для туристов, бордер-ранов, пенсионеров, студентов, удалённых работников и супругов меняются часто, а ошибочный план может стоить авиабилета. Наши визовые гиды объясняют, какие документы реально запрашивают островные иммиграционные службы, как устроен ритм уведомлений каждые 90 дней для тех, кто живёт долго, и когда лучше обратиться к профессионалам, а не полагаться на советы знакомых.</p>
<p class="text-slate-700 leading-relaxed mb-4">Дальше — деньги и связь: где менять наличные, какие банкоматы сколько берут, как купить SIM или eSIM у пирса и как работает мобильный банкинг после открытия счёта в тайском банке. Настройте эти три вещи в первую неделю — и остальная островная жизнь станет заметно проще.</p>
<h3 class="text-lg font-bold text-slate-900 mt-6 mb-2">Первые 72 часа на острове</h3>
<ul class="list-disc pl-5 space-y-2 mb-4">
<li>Обменяйте или снимите достаточно батов на первые дни: сельские продавцы и водители сонгтео карты не принимают.</li>
<li>Купите тайскую SIM/eSIM или проверьте роуминг: мобильный интернет понадобится для карт, координации в стиле Grab и новостей о паромах.</li>
<li>Сохраните названия пирсов и метку локации вашего жилья — написание тайских топонимов сильно различается.</li>
<li>Держите цифровые и печатные копии страницы с биоданными паспорта, визы и страховки.</li>
</ul>
<figure class="my-6"><img src="{{ASSET}}assets/images/thong-sala-loc.webp" alt="Портовый город Тхонгсала на Koh Phangan" loading="lazy" style="width:100%;height:auto;border-radius:12px;">
<figcaption style="font-size:.85rem;color:#64748b;margin-top:.4rem">Тхонгсала — порт острова, банки, супермаркеты и транспортный узел.</figcaption>
</figure>
</section>
<section id="s2"><h2 class="text-xl font-bold text-slate-900 mt-8 mb-3">Перемещение по острову</h2>
<p class="text-slate-700 leading-relaxed mb-4">На Koh Phangan нет ни поездов, ни метро: передвигаются на сонгтео (общих пикапах-такси), частных такси, арендованных скутерах и лодках. Кольцевая дорога соединяет главные бухты, но западное побережье вокруг Сритану и Хаадчао едет мягче, чем крутые извилистые трассы восточного берега. Аренда скутера — это одновременно свобода и ответственность: шлем важны, вопрос прав важнее, чем ожидают многие гости, а дороги сезона дождей проверяют и резину, и нервы.</p>
<p class="text-slate-700 leading-relaxed mb-4">Пляжи — настоящий урок географии острова. Хаадрин — дуга вечеринок; Тхонгсала — рабочий портовый город; Сритану — кафе и велнес-деревня; Чалоклум — северная рыбацкая деревня со спокойной водой; до Боттл-Бич и восточного побережья добираются на лодке или по разбитой грунтовке. Выбирайте базу по тому, чем реально будете заниматься каждый день: остров невелик, но ежедневный горный переезд превращает отпуск в коммутацию.</p>
<figure class="my-6"><img src="{{ASSET}}assets/images/haad-rin-loc.webp" alt="Пляж Хаадрин на Koh Phangan" loading="lazy" style="width:100%;height:auto;border-radius:12px;">
<figcaption style="font-size:.85rem;color:#64748b;margin-top:.4rem">Хаадрин на юго-востоке — пляж вечеринок и пирс паромов.</figcaption>
</figure>
</section>
<section id="s3"><h2 class="text-xl font-bold text-slate-900 mt-8 mb-3">Повседневная жизнь: магазины, кафе, услуги</h2>
<p class="text-slate-700 leading-relaxed mb-4">В Тхонгсале сосредоточены супермаркеты (Big C, Makro, Tesco Lotus), банки, аптеки и субботний рынок на пешеходной улице. У каждой деревни свой ритм семейных магазинов, пекарен и минимаркетов, а 7-Eleven работает одновременно банкоматом, пунктом оплаты счетов и ночной палочкой-выручалочкой. Наши гиды по магазинам и кафе показывают практичную картину покупок, не притворяясь, что цены стабильны: это не так, поэтому там даны диапазоны и стратегии, а не фальшивая точность.</p>
<p class="text-slate-700 leading-relaxed mb-4">Коворкинги концентрируются вокруг Сритану и Тхонгсалы, с оптоволоконным интернетом, который обычно надёжнее электроснабжения. Прачечные, массаж, спортзалы, лагеря муай-тай и детские занятия дополняют на удивление полную сервисную жизнь для острова такого размера. Сам BroService находится в этом же слое: сервисные страницы основного сайта покрывают уборку, мелкий ремонт, обслуживание байков, кондиционирование, доставку цветов и воды, а гиды здесь объясняют, как островные услуги реально устроены.</p>
</section>
<section id="s4"><h2 class="text-xl font-bold text-slate-900 mt-8 mb-3">Деньги, работа и долгие пребывания</h2>
<p class="text-slate-700 leading-relaxed mb-4">Те, кто живёт долго, входят в ритм: ежемесячная арендная плата переводом, отчёты в иммиграцию каждые 90 дней, продления виз и бумажная работа, которая вознаграждает организованных. Удалённым работникам нужны три вещи: надёжный интернет, законное основание для пребывания и банковская настройка, выдерживающая проверки. У студентов, пенсионеров, тайских супругов и инвесторов разные пакеты документов; визовые гиды и гид по страховке разделяют маршруты вместо того, чтобы смешивать их в одну успокаивающую выдумку.</p>
<p class="text-slate-700 leading-relaxed mb-4">Вопросы недвижимости — аренда дома, покупка земли через тайскую компанию, строительство — несут юридический вес, который не заменит ни один блогпост. Используйте гиды по недвижимости и инвестициям, чтобы понять форму каждого процесса, а затем отнесите договоры юристу, прежде чем пойдут деньги.</p>
</section>
<section id="s5"><h2 class="text-xl font-bold text-slate-900 mt-8 mb-3">Веселье, события и сообщество</h2>
<p class="text-slate-700 leading-relaxed mb-4">Календарь событий на острове знаменит: Full Moon Party в Хаадрине каждый лунный месяц собирает тысячи, в течение месяца проходят вечеринки в джунглях, а тихие недели принадлежат курсам подготовки преподавателей йоги, экстатик-дансам, утренним ледяным ваннам и встречам в кафе. Наше расписание вечеринок отслеживает главные регулярные события с практичными заметками, которыми реально пользуются местные: как добраться домой, что взять с собой и в какие ночи на острове тесно.</p>
<p class="text-slate-700 leading-relaxed mb-4">Сообщество живёт в Telegram-чатах, группах Facebook и плотной сети малого бизнеса: дайвинг-школы, лодочные прогулки, аренда скутеров, художественные студии, детские клубы и игровые лаунжи. Гиды по Telegram-чатам и интересным местам помогают новичкам найти своих людей, не продираясь сквозь месяцы старых постов.</p>
</section>
<section id="s6"><h2 class="text-xl font-bold text-slate-900 mt-8 mb-3">Как использовать BroService за пределами чтения</h2>
<p class="text-slate-700 leading-relaxed mb-4">Гиды здесь — слой знаний; сервисный слой — основной сайт. Уборка, мелкий ремонт, обслуживание байков, работы с кондиционерами, доставка цветов и поставка воды — это бронируемые островные услуги с местными бригадами: полезно и тем, кто здесь живёт, и тем, кто принимает гостей.</p>
<p class="text-slate-700 leading-relaxed mb-4">Для всего, на что страницы не отвечают, — конкретный план на день парома, переговоры с арендодателем, перевод, свадебный букет для пляжной церемонии, — одного сообщения в Telegram на @BroService_kpg_bot достаточно, чтобы начать разговор. Честное определение объёма — часть услуги: если задаче нужен юрист, иммиграционный агент или капитан лодки на рассвете, мы так и скажем и направим в нужную сторону.</p>
</section>
<section id="s7"><h2 class="text-xl font-bold text-slate-900 mt-8 mb-3">Когда что-то идёт не так</h2>
<p class="text-slate-700 leading-relaxed mb-4">Экстренные ситуации на маленьком острове решает маленькая сеть: больница в Тхонгсале, частные клиники, координация морского спасения и горстка людей, которые реально отвечают на телефон в три часа ночи. Сохраните страницу экстренных контактов офлайн, сфотографируйте документы страховки и знайте, какой пирс или перекрёсток вы назовёте водителю скорой. В гиде по экстренным ситуациям номера даны в порядке, в котором вы бы по ним звонили.</p>
<p class="text-slate-700 leading-relaxed mb-4">BroService существует и для промежуточных проблем: сорвавшееся бронирование, исчезнувший арендодатель, документ, который никто не может перевести, лодка, которая перестала ходить. Пришлите одно сообщение с фактами — и мы честно скажем, можем ли исправить сами, кто на острове сможет или что делать дальше.</p>
</section>
""",
    "th": """<section id="s1"><h2 class="text-xl font-bold text-slate-900 mt-8 mb-3">เริ่มต้นที่นี่: การเดินทางมาถึงและการตั้งถิ่นฐาน</h2>
<p class="text-slate-700 leading-relaxed mb-4">ผู้มาเยือนส่วนใหญ่มาถึงทางเรือเฟอร์รี่ — ไม่ว่าจะเรือเฟอร์รี่ขนรถขนาดใหญ่จากสุราษฎร์ธานี (ท่าเรือดอนสัก) ไปท้องศาลา, ก็เรือโดยสารเร็วจากเกาะสมุย (หน้าทอน) และเกาะเต่า ท่าเรือแตกต่างกัน: ท้องศาลา (Thong Sala) เป็นท่าเรือหลักและศูนย์กลางการเดินทางของเกาะ, ท่าเรือหาดริ้นให้บริการชายหาดปาร์ตี้ทางใต้ และท่าเรือฝั่งตะวันออกที่เงียบกว่าให้บริการเรือรีสอร์ท คู่มือเรือเฟอร์รี่ระบุผู้ให้บริการหลัก, เวลาเดินทางข้าม และสิ่งที่เกิดขึ้นจริงบนท่าเรือ เพื่อที่คุณจะไม่ต้องเดาที่เคาน์เตอร์ตั๋ว</p>
<p class="text-slate-700 leading-relaxed mb-4">วีซ่าสมควรได้รับความสนใจก่อนเดินทาง ไม่ใช่หลัง กฎของประเทศไทยสำหรับนักท่องเที่ยว, การวิ่งชายแดน, เกษียณอายุ, การศึกษา, ทำงานระยะไกล และวีซ่าสมรสเปลี่ยนแปลงบ่อย และแผนที่ผิดอาจให้คุณเสียเที่ยวบิน คู่มือวีซ่าของเราอธิบายเอกสารที่สำนักงานตรวจคนเข้าเมืองบนเกาะขอจริง, จังหวะการรายงาน 90 วันสำหรับผู้อยู่อาศัยระยะยาว และเมื่อใดควรใช้ความช่วยเหลือมืออาชีพแทนคำแนะนำแบบ informal</p>
<p class="text-slate-700 leading-relaxed mb-4">เงินและการเชื่อมต่อตามมาเป็นอันดับถัดไป: แลกเงินสดที่ไหน, ตู้ ATM ใดคิดค่าธรรมเนียมเท่าใด, วิธีซื้อ SIM หรือ eSIM ที่ท่าเรือ และโมบายแบงก์กิ้งทำงานอย่างไรเมื่อคุณมีบัญชีไทย ตั้งสามสิ่งนี้ให้เรียบร้อยในสัปดาห์แรกแล้ว ชีวิตบนเกาะที่เหลือจะง่ายขึ้นอย่างเห็นได้ชัด</p>
<h3 class="text-lg font-bold text-slate-900 mt-6 mb-2">72 ชั่วโมงแรกของคุณบนเกาะ</h3>
<ul class="list-disc pl-5 space-y-2 mb-4">
<li>แลกหรือถอนเงินบาทให้เพียงพอสำหรับวันแรกๆ; ผู้ค้าชนบทและคนขับสองแถวไม่รับบัตร</li>
<li>ซื้อ SIM/eSIM ไทยหรือยืนยันโรมมิ่ง; คุณจะต้องใช้ดาต้าสำหรับแผนที่, การประสานงานแบบ Grab และอัปเดตเรือเฟอร์รี่</li>
<li>บันทึกชื่อท่าเรือและหมุดตำแหน่งที่พักของคุณ — การสะกดชื่อสถานที่ไทยแตกต่างกันมาก</li>
<li>เก็บสำเนาดิจิทัลและแบบพิมพ์ของหน้าข้อมูลพาสปอร์ต, วีซ่า และประกัน</li>
</ul>
<figure class="my-6"><img src="{{ASSET}}assets/images/thong-sala-loc.webp" alt="เมืองท่าท้องศาลาบนเกาะพะงัน" loading="lazy" style="width:100%;height:auto;border-radius:12px;">
<figcaption style="font-size:.85rem;color:#64748b;margin-top:.4rem">ท้องศาลา — ท่าเรือ, ธนาคาร, ซูเปอร์มาร์เก็ต และศูนย์กลางการเดินทางของเกาะ</figcaption>
</figure>
</section>
<section id="s2"><h2 class="text-xl font-bold text-slate-900 mt-8 mb-3">การเดินทางรอบเกาะ</h2>
<p class="text-slate-700 leading-relaxed mb-4">เกาะพะงันไม่มีรถไฟและไม่มีเมโทร; การเดินทางทำได้ด้วยสองแถว (แท็กซี่รับส่งแบบแบ่งกลุ่ม), แท็กซี่ส่วนตัว, สกู๊ตเตอร์เช่า และเรือ ถนนวงแหวนเชื่อมอ่าวหลัก แต่ฝั่งตะวันตกรอบศรีธนู (Srithanu) และหาดเจ้า (Haad Chao) ขี่ง่ายกว่าทางฝั่งตะวันออกที่ชันและคดเคี้ยว การเช่าสกู๊ตเตอร์คืออิสระและความรับผิดชอบในเวลาเดียวกัน: หมวกกันน็อกสำคัญ, คำถามเรื่องใบขับขี่สำคัญกว่าที่ผู้มาเยือนส่วนใหญ่คาด และถนนฤดูฝนทดสอบทั้งยางและเส้นประสาทเหมือนกัน</p>
<p class="text-slate-700 leading-relaxed mb-4">ชายหาดคือบทเรียนภูมิศาสตร์ที่แท้จริงของเกาะ หาดริ้น (Haad Rin) คือจันทร์เสี้ยวปาร์ตี้; ท้องศาลาคือเมืองท่าทำงาน; ศรีธนูคือหมู่บ้านคาเฟ่และ wellness; โฉลกลำ (Chaloklum) คือหมู่บ้านประมงทางเหนือพร้อมน้ำสงบ; Bottle Beach และฝั่งตะวันออกไปถึงได้ทางเรือหรือทางลูกรังขรุขระ เลือกฐานของคุณตามสิ่งที่คุณจะทำจริงในแต่ละวัน — เกาะนั้นเล็ก แต่การข้ามภูเขาทุกวันเปลี่ยนวันหยุดให้เป็นการเดินทางประจำ</p>
<figure class="my-6"><img src="{{ASSET}}assets/images/haad-rin-loc.webp" alt="ชายหาดหาดริ้นบนเกาะพะงัน" loading="lazy" style="width:100%;height:auto;border-radius:12px;">
<figcaption style="font-size:.85rem;color:#64748b;margin-top:.4rem">หาดริ้นทางตะวันออกเฉียงใต้ — ชายหาดปาร์ตี้และท่าเรือเฟอร์รี่</figcaption>
</figure>
</section>
<section id="s3"><h2 class="text-xl font-bold text-slate-900 mt-8 mb-3">ชีวิตประจำวัน: ร้านค้า, คาเฟ่, บริการ</h2>
<p class="text-slate-700 leading-relaxed mb-4">ท้องศาลาถือซูเปอร์มาร์เก็ต (Big C, Makro, Tesco Lotus), ธนาคาร, ร้านขายยา และตลาดถนนคนเดินวันเสาร์ ทุกหมู่บ้านมีจังหวะของร้านครอบครัว, ร้านเบเกอรี่ และมินิมาร์ทของตัวเอง และ 7-Eleven ทำหน้าที่เป็นตู้ ATM, จุดจ่ายบิล และสายช่วยเหลือยามดึก คู่มือร้านค้าและคาเฟ่ของเราวาดภูมิทัศน์การช้อปเชิงปฏิบัติโดยไม่แสร้งว่าราคามั่นคง — มันไม่มั่นคง ดังนั้นจึงให้ช่วงและกลยุทธ์แทนความแม่นยำปลอมๆ</p>
<p class="text-slate-700 leading-relaxed mb-4">พื้นที่ coworking รวมกลุ่มรอบศรีธนูและท้องศาลา โดยมีอินเทอร์เน็ตไฟเบอร์ที่โดยปกติดีกว่าไฟฟ้า ซักรีด, นวด, ยิม, ค่ายมวยไทย และกิจกรรมเด็ก เติมเต็มชีวิตบริการที่ครบอย่างน่าประหลาดใจสำหรับเกาะขนาดนี้ BroService เองอยู่ในชั้นนี้: หน้าบริการบนเว็บไซต์หลักครอบคลุมทำความสะอาด, งานช่างทั่วไป, การซ่อม, ส่งดอกไม้และน้ำ และคู่มือที่นี่อธิบายว่าบริการบนเกาะดำเนินการจริงอย่างไร</p>
</section>
<section id="s4"><h2 class="text-xl font-bold text-slate-900 mt-8 mb-3">เงิน, งาน และการพักระยะยาว</h2>
<p class="text-slate-700 leading-relaxed mb-4">ผู้อยู่อาศัยระยะยาวปรับเข้ากับจังหวะค่าเช่ารายเดือนที่จ่ายด้วยการโอน, รายงานตรวจคนเข้าเมือง 90 วัน, การต่อวีซ่า และเอกสารที่ให้รางวัลกับการจัดระบบ คนทำงานระยะไกลต้องการสามสิ่ง: อินเทอร์เน็ตที่เชื่อถือได้, พื้นฐานการพำนักที่ถูกกฎหมาย และการตั้งค่าการธนาคารที่รอดจากการตรวจสอบ นักเรียน, ผู้เกษียณอายุ, คู่สมรสไทย และนักลงทุนแต่ละกลุ่มเผชิญชุดเอกสารแตกต่างกัน; คู่มือวีซ่าและประกันแยกเส้นทางแทนที่จะผสมมันเป็นเรื่องแต่งอันสร้างความอุ่นใจชิ้นเดียว</p>
<p class="text-slate-700 leading-relaxed mb-4">คำถามเรื่องทรัพย์สิน — เช่าบ้าน, ซื้อที่ดินผ่านบริษัทไทย, การก่อสร้าง — มีน้ำหนักทางกฎหมายที่โพสต์บล็อกใดก็แทนไม่ได้ ใช้คู่มืออสังหาริมทรัพย์และการลงทุนเพื่อทำความเข้าใจรูปร่างของแต่ละกระบวนการ จากนั้นนำสัญญาไปหาทนายความก่อนเงินจะเคลื่อน</p>
</section>
<section id="s5"><h2 class="text-xl font-bold text-slate-900 mt-8 mb-3">ความสนุก, กิจกรรม และชุมชน</h2>
<p class="text-slate-700 leading-relaxed mb-4">ปฏิทินกิจกรรมของเกาะมีชื่อเสียง: Full Moon Party ที่หาดริ้นดึงคนหลายพันทุกเดือนจันทรคติ, ปาร์ตี้ป่าดำเนินตลอดเดือน และสัปดาห์ที่เงียบกว่าเป็นของหลักสูตรฝึกครูโยคะ, การเต้น ecstatic, เช้าอาบน้ำแข็ง และพบปะคาเฟ่ ตารางปาร์ตี้ของเราติดตามกิจกรรมหลักที่เกิดซ้ำพร้อมโน้ตปฏิบัติที่คนท้องถิ่นใช้จริง — การเดินทางกลับบ้าน, สิ่งที่ควรพก และคืนใดที่เกาะรู้สึกแน่น</p>
<p class="text-slate-700 leading-relaxed mb-4">ชุมชนดำเนินผ่านแชท Telegram, กลุ่ม Facebook และเว็บธุรกิจเล็กๆ ที่หนาแน่น: โรงเรียนดำน้ำ, ทริปเรือ, เช่าสกู๊ตเตอร์, สตูดิโอศิลปะ, คลับเด็ก และเลานจ์เกม คู่มือแชท Telegram และสถานที่น่าสนใจช่วยให้ผู้มาใหม่หาคนของพวกเขาโดยไม่ต้องลุยโพสต์เก่าหลายเดือน</p>
</section>
<section id="s6"><h2 class="text-xl font-bold text-slate-900 mt-8 mb-3">วิธีใช้ BroService นอกเหนือการอ่าน</h2>
<p class="text-slate-700 leading-relaxed mb-4">คู่มือที่นี่คือชั้นความรู้; ชั้นบริการคือเว็บไซต์หลัก ทำความสะอาด, ซ่อมช่างทั่วไป, บริการจักรยาน, งานเครื่องปรับอากาศ, ส่งดอกไม้ และจัดส่งน้ำ เป็นบริการบนเกาะที่จองได้พร้อมทีมท้องถิ่น — มีประโยชน์ไม่ว่าคุณอาศัยอยู่ที่นี่หรือเป็นเจ้าบ้านที่นี่</p>
<p class="text-slate-700 leading-relaxed mb-4">สำหรับสิ่งใดที่หน้าเว็บไม่อาจตอบได้ — แผนวันเรือเฟอร์รี่เฉพาะ, การเจรจาเจ้าของที่พัก, การแปล, ช่อดอกไม้งานแต่งสำหรับพิธีชายหาด — ข้อความ Telegram หา @BroService_kpg_bot ข้อความเดียวเริ่มการสนทนา การกำหนดขอบเขตอย่างซื่อสัตย์เป็นส่วนหนึ่งของบริการ: หากงานต้องการทนายความ, ตัวแทนตรวจคนเข้าเมือง หรือกัปตันเรือตอนรุ่งสาง เราจะบอกเช่นนั้นและชี้ทางที่ถูกต้องให้คุณ</p>
</section>
<section id="s7"><h2 class="text-xl font-bold text-slate-900 mt-8 mb-3">เมื่อมีสิ่งผิดพลาดเกิดขึ้น</h2>
<p class="text-slate-700 leading-relaxed mb-4">ภาวะฉุกเฉินบนเกาะเล็กได้รับการจัดการโดยเครือข่ายเล็ก: โรงพยาบาลในท้องศาลา, คลินิกเอกชน, การประสานงานกู้ภัยทางทะเล และคนหยิบมือที่รับโทรศัพท์ตอนตีสามจริงๆ เก็บหน้าติดต่อฉุกเฉินไว้แบบออฟไลน์, ถ่ายรูปเอกสารประกันของคุณ และรู้ว่าท่าเรือหรือแยกถนนใดที่คุณจะอธิบายแก่คนขับรถพยาบาล คู่มือฉุกเฉินระบุหมายเลขตามลำดับที่คุณจะโทร</p>
<p class="text-slate-700 leading-relaxed mb-4">BroService มีอยู่สำหรับปัญหา අතරሻระหว่างนั้นด้วย: การจองที่หลุด, เจ้าของที่พักที่หายไป, เอกสารที่ไม่มีใครแปลได้, เรือที่หยุดวิ่ง ส่งข้อความเดียวพร้อมข้อเท็จจริงแล้วเราจะบอกอย่างซื่อสัตย์ว่าเราซ่อมได้หรือไม่, ใครบนเกาะทำได้ หรือต้องทำอะไรต่อไป</p>
</section>
""",
    "he": """<section id="s1"><h2 class="text-xl font-bold text-slate-900 mt-8 mb-3">התחילו כאן: הגעה והתמקמות</h2>
<p class="text-slate-700 leading-relaxed mb-4">רוב המבקרים מגיעים במעבורת — או מעבורות הרכב הגדולות מ-Surat Thani (רציף Don Sak) ל-Thong Sala, או סירות הנוסעים המהירות מ-Koh Samui (Nathon) ומ-Koh Tao. הרציפים שונים: Thong Sala הוא הנמל המרכזי של האי ומרכז התחבורה, רציף Haad Rin משרת את חוף המסיבות בדרום, והרציפים השקטים יותר בחוף המזרחי משרתים סירות אתרי נופש. מדריך המעבורות מפרט את המפעילים המרכזיים, זמני חצייה ומה באמת קורה על הרציף, כך שלא תנחשו בדלפק הכרטיסים.</p>
<p class="text-slate-700 leading-relaxed mb-4">ויזות ראויות לתשומת לב לפני נסיעה, לא אחריה. כללי תאילנד לתיירים, ריצות גבול, פרישה, לימודים, עבודה מרחוק וויזות נישואים משתנים לעיתים קרובות, ותוכנית שגויה יכולה לעלות לכם בטיסה. מדריכי הוויזה שלנו מסבירים את המסמכים שמשרדי ההגירה באי באמת מבקשים, קצב הדיווח של 90 יום לתושבים ארוכי־שהות, ומתי להשתמש בעזרה מקצועית ולא בעצה לא פורמלית.</p>
<p class="text-slate-700 leading-relaxed mb-4">כסף וקישוריות באים הבאים: היכן להחליף מזומן, אילו כספומטים גובים מה, כיצד לקנות SIM או eSIM ברציף, וכיצד בנקאות סלולרית עובדת ברגע שיש לכם חשבון תאילנדי. התקינו את שלושת הדברים האלה בשבוע הראשון שלכם והשאר של חיי האי הופך ניכר לקל יותר.</p>
<h3 class="text-lg font-bold text-slate-900 mt-6 mb-2">72 השעות הראשונות שלכם באי</h3>
<ul class="list-disc pl-5 space-y-2 mb-4">
<li>המירו או משכו מספיק בהאט לימים הראשונים; סוחרים כפריים ונהגי סונגטהו לא מקבלים כרטיסים.</li>
<li>קנו SIM/eSIM תאילנדי או אשרו נדידה; תצטרכו נתונים למפות, תיאום בסגנון Grab ועדכוני מעבורת.</li>
<li>שמרו את שמות הרציפים וסיכת מיקום של מקום הלינה שלכם — איות של שמות מקומות תאילנדיים משתנים מאוד.</li>
<li>שמרו עותקים דיגיטליים ומודפסים של דף ביוגרפי של דרכון, ויזה וביטוח.</li>
</ul>
<figure class="my-6"><img src="{{ASSET}}assets/images/thong-sala-loc.webp" alt="עיירת רציף Thong Sala בקו פננגן" loading="lazy" style="width:100%;height:auto;border-radius:12px;">
<figcaption style="font-size:.85rem;color:#64748b;margin-top:.4rem">Thong Sala — הנמל, הבנקים, הסופרמרקטים ומרכז התחבורה של האי.</figcaption>
</figure>
</section>
<section id="s2"><h2 class="text-xl font-bold text-slate-900 mt-8 mb-3">התנועה ברחבי האי</h2>
<p class="text-slate-700 leading-relaxed mb-4">לקו פננגן אין רכבות ואין מטרו; התנועה היא בסונגטהו (מונית טנדר משותפת), מוניות פרטיות, קטנועים שכורים וסירות. כביש הטבעת מחבר את המפרצים המרכזיים, אבל החוף המערבי סביב Srithanu ו-Haad Chao הוא רכיבה עדינה יותר מהמסלולים התלולים והמתפתלים של החוף המזרחי. השכרת קטנוע היא חופש ואחריות בבת אחת: קסדות חשובות, שאלת הרישיון חשובה יותר ממה שרוב המבקרים מצפים, וכבישי עונת הגשמים בודקים צמיגים ועצבים כאחד.</p>
<p class="text-slate-700 leading-relaxed mb-4">חופים הם שיעור הגיאוגרפיה האמיתי של האי. Haad Rin הוא סהר המסיבות; Thong Sala היא עיירת הנמל העובדת; Srithanu הוא כפר בתי הקפה והרווחה; Chaloklum הוא הצפון הכפר־דיגי עם מים רגועים; Bottle Beach והחוף המזרחי מושגים בסירה או במסלול מחוספס. בחרו את הבסיס שלכם לפי מה שתעשו באמת מדי יום — האי קטן, אבל חציית הר יומיומית הופכת חופשה לנסיעה.</p>
<figure class="my-6"><img src="{{ASSET}}assets/images/haad-rin-loc.webp" alt="חוף Haad Rin בקו פננגן" loading="lazy" style="width:100%;height:auto;border-radius:12px;">
<figcaption style="font-size:.85rem;color:#64748b;margin-top:.4rem">Haad Rin בדרום־מזרח — חוף מסיבות ורציף מעבורת.</figcaption>
</figure>
</section>
<section id="s3"><h2 class="text-xl font-bold text-slate-900 mt-8 mb-3">חיים יומיומיים: חנויות, בתי קפה, שירותים</h2>
<p class="text-slate-700 leading-relaxed mb-4">Thong Sala מחזיקה בסופרמרקטים (Big C, Makro, Tesco Lotus), בנקים, בתי מרקחת ושוק רחוב ההליכה של שבת. לכל כפר יש קצב משלו של חנויות משפחתיות, מאפיות ומינימרטים, ו-7-Eleven מתפקדת ככספומט, נקודת תשלום חשבונות וקו חיים לילי. מדריכי החנויות ובתי הקפה שלנו ממפים את נוף הקניות המעשי בלי להעמיד פנים שהמחירים יציבים — הם לא, אז הם נותנים טווחים ואסטרטגיות ולא דיוק מזויף.</p>
<p class="text-slate-700 leading-relaxed mb-4">חללי עבודה משותפת מתרכזים סביב Srithanu ו-Thong Sala, עם אינטרנט סיב שבדרך כלל טוב מאספקת החשמל. כביסה, עיסוי, חדרי כושר, מחנות Muay Thai ופעילויות ילדים משלימים חיי שירות מפתיעים מלאים לאי בגודל זה. BroService עצמו יושב בשכבה זו: דפי השירותים באתר הראשי מכסים ניקיון, עבודת איש תחזוקה, תיקונים, משלוח פרחים ומים, והמדריכים כאן מסבירים כיצד שירותי אי באמת פועלים.</p>
</section>
<section id="s4"><h2 class="text-xl font-bold text-slate-900 mt-8 mb-3">כסף, עבודה ושחיות ארוכות</h2>
<p class="text-slate-700 leading-relaxed mb-4">תושבים ארוכי־שהות מתמקמים בקצב של שכירות חודשית המשולמת בהעברה, דיווחי הגירה של 90 יום, הארכות ויזה וניירת המתגמלת ארגון. עובדים מרחוק צריכים שלושה דברים: אינטרנט אמין, בסיס שהייה חוקי, והתקנת בנקאות השורדת ביקורות. סטודנטים, גמלאים, בני זוג תאילנדים ומשקיעים כל אחד מתמודד עם מערכות מסמכים שונות; מדריכי הוויזה והביטוח מפרידים את המסלולים במקום למזג אותם לבדיון מרגיע אחד.</p>
<p class="text-slate-700 leading-relaxed mb-4">שאלות נכסים — השכרת בית, קניית קרקע דרך חברה תאילנדית, בנייה — נושאות משקל משפטי ששום פוסט בבלוג לא יכול להחליף. השתמשו במדריכי הנדל&quot;ן וההשקעות כדי להבין את צורת כל תהליך, ואז קחו חוזים לעורך דין לפני שכסף זז.</p>
</section>
<section id="s5"><h2 class="text-xl font-bold text-slate-900 mt-8 mb-3">כיף, אירועים וקהילה</h2>
<p class="text-slate-700 leading-relaxed mb-4">לוח האירועים של האי מפורסם: מסיבת הירח המלא ב-Haad Rin מושכת אלפים בכל חודש ירחי, מסיבות ג&#x27;ונגל רצות לאורך החודש, והשבועות השקטים יותר שייכים להכשרות מורי יוגה, ריקודי אקסטטי, בקרי אמבט קרח ומפגשי בתי קפה. לוח המסיבות שלנו עוקב אחר האירועים החוזרים המרכזיים עם ההערות המעשיות שבמקומיים באמת משתמשים — תחבורה הביתה, מה לקחת, ואילו לילות האי מרגיש מלא.</p>
<p class="text-slate-700 leading-relaxed mb-4">קהילה עוברת בצ&#x27;אטים בטלגרם, קבוצות פייסבוק ורשת צפופה של עסקים קטנים: בתי ספר לצלילה, טיולי סירה, השכרות קטנוע, סטודיואים לאמנות, מועדוני ילדים וטרקליני גיימינג. מדריכי צ&#x27;אטי הטלגרם והמקומות המעניינים עוזרים לחדשים למצוא את האנשים שלהם בלי לדשדש חודשים של פוסטים ישנים.</p>
</section>
<section id="s6"><h2 class="text-xl font-bold text-slate-900 mt-8 mb-3">כיצד להשתמש ב-BroService מעבר לקריאה</h2>
<p class="text-slate-700 leading-relaxed mb-4">המדריכים כאן הם שכבת הידע; שכבת השירותים היא האתר הראשי. ניקיון, תיקוני איש תחזוקה, שירות אופניים, עבודת מיזוג אוויר, משלוח פרחים ואספקת מים הם שירותי אי להזמנה עם צוותים מקומיים — שימושיים בין אם אתם גרים כאן או מארחים אורחים כאן.</p>
<p class="text-slate-700 leading-relaxed mb-4">לכל דבר שהדפים לא יכולים לענות — תוכנית יום מעבורת ספציפית, משא ומתן עם בעל דירה, תרגום, זר פרחים לחתונת חוף — הודעת טלגרם אחת ל-@BroService_kpg_bot מתחילה את השיחה. הגדרה כנה היא חלק מהשירות: אם משימה דורשת עורך דין, סוכן הגירה או קפטן סירה בשחר, נאמר זאת ונפנה אתכם לכיוון הנכון.</p>
</section>
<section id="s7"><h2 class="text-xl font-bold text-slate-900 mt-8 mb-3">כשמשהו משתבש</h2>
<p class="text-slate-700 leading-relaxed mb-4">מצבי חירום באי קטן מטופלים על ידי רשת קטנה: בית החולים ב-Thong Sala, מרפאות פרטיות, תיאום הצלת ים, וקומץ אנשים שבאמת עונים לטלפון בשעה 3 לפנות בוקר. שמרו את דף אנשי הקשר לחירום אופליין, צלמו את מסמכי הביטוח שלכם, ודעו איזה רציף או צומת כביש הייתם מתארים לנהג אמבולנס. מדריך החירום מפרט מספרים בסדר שהייתם מחייגים אותם.</p>
<p class="text-slate-700 leading-relaxed mb-4">BroService קיים גם לבעיות שביניים: הזמנה שנפלה, בעל דירה שנעלם, מסמך שאף אחד לא יכול לתרגם, סירה שהפסיקה לרוץ. שלחו הודעה אחת עם העובדות ונאמר לכם בכנות האם אנו יכולים לתקן זאת, מי באי יכול, או מה לעשות הבא.</p>
</section>
""",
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
.infohub-legacy{background:#fff;border:1px solid #e7e5e4;border-radius:20px;padding:26px 24px 10px;margin:30px 0 8px;box-shadow:0 2px 10px rgba(0,0,0,.05)}
.infohub-legacy img{border-radius:12px}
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
    """Card for a service page.

    Pages living INSIDE /info/ (INFO_LOCAL_SLUGS, e.g. well-drilling-koh-phangan,
    moved 2026-12-24) link as sibling {slug}/ from any hub. Pages at the locale
    root link with ../<slug>/: from EN hub (info/) to the site root, from
    <lang>/info/ to the same locale root. Image: assets/images/<slug>.webp (site root)."""
    ci = spec["cat"]
    cat_name = ui["cat_names"][ci]
    h1 = spec["h1"][lang]
    desc = spec["description"][lang]
    if len(desc) > 170:
        desc = desc[:167].rsplit(" ", 1)[0] + "…"
    link = f"{slug}/" if slug in INFO_LOCAL_SLUGS else f"../{slug}/"  # info-local sibling vs locale-root service page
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

    # Legacy long-form sections (restored 2026-12-23) go below the card grid.
    legacy_html = LEGACY_SECTIONS[lang].replace("{{ASSET}}", asset_prefix)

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
  <section class="infohub-legacy">
{legacy_html}
  </section>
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

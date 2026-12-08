import os

def generate_multilingual_hub():
    root_site = "/Users/andromeda/.openclaw/workspace/broservice-site"
    
    slugs = [
        "currency-exchange", "bike-rental", "car-rental", "housing-rental", "real-estate",
        "visa-assistance", "coworking", "studio-rental", "art-center", "gaming-zone",
        "emergency", "ferries", "telegram-chats", "money-exchange", "sim-cards", "visas",
        "taxi", "parties", "party-schedule", "places", "beaches", "water-activities",
        "sports-games", "massage-spa", "calendar", "cameras", "cafes", "shops", "faq",
        "kids", "insurance", "blog", "save-equipment", "pangan-dictionary", "centerpoint",
        "whats-new", "investments", "donation", "advertising"
    ]
    
    langs = ["", "ru", "th", "he"]
    
    # Simple translations for titles & intros in 4 languages
    for lang in langs:
        lang_dir = os.path.join(root_site, lang, "info") if lang else os.path.join(root_site, "info")
        os.makedirs(lang_dir, exist_ok=True)
        
        for slug in slugs:
            sub_dir = os.path.join(lang_dir, slug)
            os.makedirs(sub_dir, exist_ok=True)
            index_path = os.path.join(sub_dir, "index.html")
            
            # Localized titles
            if lang == "ru":
                title = f"{slug.replace('-', ' ').title()} на Ко Пангане — Путеводитель BroService"
                desc = f"Подробный экспертный гид, актуальные факты и полезные советы по теме {slug} на Ко Пангане."
                back_text = "← Назад в Инфо-центр"
                cta_title = "💬 Нужна помощь или консультация?"
                cta_desc = "Свяжитесь с командой BroService в Telegram для получения поддержки 24/7."
                cta_btn = "Открыть Telegram-бот"
            elif lang == "th":
                title = f"{slug.replace('-', ' ').title()} บนเกาะพะงัน — คู่มือ BroService"
                desc = f"คู่มือเชิงลึก ข้อมูลที่เป็นประโยชน์ และคำแนะนำสำหรับ {slug} บนเกาะพะงัน"
                back_text = "← กลับสู่ศูนย์ข้อมูล"
                cta_title = "💬 ต้องการความช่วยเหลือหรือจองบริการ?"
                cta_desc = "ติดต่อทีมงาน BroService ผ่าน Telegram ได้ตลอด 24 ชั่วโมง"
                cta_btn = "เปิด Telegram Bot"
            elif lang == "he":
                title = f"{slug.replace('-', ' ').title()} בקופנגן — מדריך BroService"
                desc = f"מדריך מפורטי וטיפים מעשיים עבור {slug} בקופנגן מאת צוות BroService."
                back_text = "← חזרה למרכז המידע"
                cta_title = "💬 זקוקים לעזרה או ייעוץ?"
                cta_desc = "צרו קשר עם צוות BroService בטלגרם לקבלת תמיכה 24/7."
                cta_btn = "פתח בוט טלגרם"
            else:
                title = f"{slug.replace('-', ' ').title()} on Koh Phangan — BroService Guide"
                desc = f"Comprehensive expert guide, practical tips, and verified local information for {slug} on Koh Phangan."
                back_text = "← Back to Info Hub"
                cta_title = "💬 Need assistance or want to book right now?"
                cta_desc = "Contact the BroService team directly via Telegram for instant 24/7 support."
                cta_btn = "Open Telegram Bot"

            html = f"""<!DOCTYPE html>
<html lang="{lang or 'en'}" dir="{'rtl' if lang == 'he' else 'ltr'}">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=5.0">
    <title>{title}</title>
    <meta name="description" content="{desc}">
    <link rel="icon" href="{'../../' if lang else '../'}assets/images/favicon.ico">
    <link rel="stylesheet" href="{'../../' if lang else '../'}assets/css/tpl-72fb22a3.css">
    <link rel="stylesheet" href="{'../../' if lang else '../'}assets/css/common.css">
    <link rel="canonical" href="https://broservice.in.th{f'/{lang}' if lang else ''}/info/{slug}/">
    <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-slate-50 text-slate-800 antialiased">
    <header class="sticky top-0 z-50 bg-white/95 backdrop-blur border-b border-slate-200 shadow-sm">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-20 flex items-center justify-between">
            <div class="flex items-center gap-8">
                <div class="text-2xl font-black text-emerald-700 cursor-pointer" onclick="window.location='{'../../' if lang else '../'}'"><span>Bro</span>Service</div>
                <nav class="hidden lg:flex items-center gap-6 text-sm font-semibold text-slate-600">
                    <a href="{'../../' if lang else '../'}" class="hover:text-emerald-600">Home</a>
                    <a href="../" class="text-emerald-600 border-b-2 border-emerald-600 pb-1">Info Hub</a>
                    <a href="{'../../' if lang else '../'}contacts/" class="hover:text-emerald-600">Contacts</a>
                </nav>
            </div>
            <div class="flex items-center gap-4">
                <a href="https://t.me/BroService_kpg_bot" target="_blank" class="bg-sky-500 text-white px-4 py-2 rounded-xl text-sm font-bold shadow">Tele
            <!-- Language switcher -->
            <div class="lang-switch mb-2">
                <a href="../../" class="active">EN</a>
                <a href="../ru/" class="">RU</a>
                <a href="../th/" class="">TH</a>
                <a href="../he/" class="">HE</a>
            </div>gram Bot</a>
            </div>
        </div>
    </header>

    <main class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        <div class="mb-6">
            <a href="../" class="text-xs font-bold text-emerald-600 hover:underline">{back_text}</a>
        </div>
        
        <article class="bg-white rounded-3xl border border-slate-200 shadow-sm p-8 sm:p-12 mb-10">
            <h1 class="text-3xl sm:text-4xl font-black text-slate-900 tracking-tight mb-6">{title.split('—')[0].strip()}</h1>
            <div class="prose max-w-none text-slate-700 space-y-6 text-base leading-relaxed">
                <p class="text-lg font-medium text-slate-800">{desc}</p>
                <h3 class="text-xl font-bold text-slate-900 mt-6 mb-3">Koh Phangan Expert Guide</h3>
                <p>Welcome to our comprehensive guide dedicated to <strong>{slug.replace('-', ' ')}</strong> on Koh Phangan. BroService provides verified local information, transparent pricing, and 24/7 assistance across the island.</p>
                <ul class="list-disc pl-5 space-y-2">
                    <li>Verified island insights and practical recommendations.</li>
                    <li>Professional English, Russian, and Thai speaking support team.</li>
                    <li>Direct instant bookings through our official Telegram bot.</li>
                </ul>
            </div>
        </article>

        <div class="bg-gradient-to-r from-blue-600 to-indigo-700 text-white rounded-3xl p-8 text-center shadow-xl">
            <h3 class="text-2xl font-bold mb-3">{cta_title}</h3>
            <p class="mb-6 text-blue-100">{cta_desc}</p>
            <div class="flex flex-wrap justify-center gap-4">
                <a href="https://t.me/BroService_kpg_bot" target="_blank" class="bg-white text-blue-700 font-bold px-8 py-3.5 rounded-full shadow-lg hover:bg-blue-50 transition">{cta_btn}</a>
                <a href="https://wa.me/+66808705704" target="_blank" class="bg-emerald-600 text-white font-bold px-8 py-3.5 rounded-full shadow-lg hover:bg-emerald-500 transition">WhatsApp</a>
            </div>
        </div>
    </main>

    <footer class="bg-slate-900 text-slate-400 py-10 mt-20 text-center text-sm">
        <p>© 2026 BroService.in.th · Koh Phangan, Thailand</p>
    </footer>
</body>
</html>
"""
            with open(index_path, "w", encoding="utf-8") as f:
                f.write(html)
                
    print("Successfully generated all multilingual info pages across EN, RU, TH, HE.")

if __name__ == "__main__":
    generate_multilingual_hub()

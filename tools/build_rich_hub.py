import os

def render_rich_info_page(lang, title, subtitle, categories_data):
    # Renders a gorgeous rich preview page with rich cards and previews for each category item
    is_ru = (lang == "ru")
    is_th = (lang == "th")
    is_he = (lang == "he")
    
    prefix = "../" if lang else "./"
    if lang:
        prefix = f"../../{lang}/info/" # Wait, let's keep relative paths correct
    
    # Let's create a robust template with rich preview cards matching the exact phangan.ru menu requested by Kim.
    html = f"""<!DOCTYPE html>
<html lang="{lang or 'en'}" dir="{'rtl' if is_he else 'ltr'}">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=5.0">
    <title>{title} — Koh Phangan Info Hub | BroService</title>
    <meta name="description" content="{subtitle}">
    <link rel="icon" href="{prefix}assets/images/favicon.ico">
    <link rel="stylesheet" href="{prefix}assets/css/tpl-72fb22a3.css">
    <link rel="stylesheet" href="{prefix}assets/css/common.css">
    <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-slate-50 text-slate-800 antialiased">
    <header class="sticky top-0 z-50 bg-white/95 backdrop-blur border-b border-slate-200 shadow-sm">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-20 flex items-center justify-between">
            <div class="flex items-center gap-8">
                <div class="text-2xl font-black text-emerald-700 cursor-pointer" onclick="window.location='{prefix}'"><span>Bro</span>Service</div>
                <nav class="hidden lg:flex items-center gap-6 text-sm font-semibold text-slate-600">
                    <a href="{prefix}" class="hover:text-emerald-600">Home</a>
                    <a href="./" class="text-emerald-600 border-b-2 border-emerald-600 pb-1">Info Hub</a>
                    <a href="../contacts/" class="hover:text-emerald-600">Contacts</a>
                </nav>
            </div>
            <div class="flex items-center gap-4">
                <a href="https://t.me/BroService_kpg_bot" target="_blank" class="bg-sky-500 text-white px-4 py-2 rounded-xl text-sm font-bold shadow">Telegram Bot</a>
            </div>
        </div>
    </header>
    <main class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10">
        <div class="bg-gradient-to-r from-emerald-800 to-teal-900 text-white rounded-3xl p-8 sm:p-12 mb-10 shadow-xl">
            <h1 class="text-3xl sm:text-4xl font-black mb-3">{title}</h1>
            <p class="text-emerald-100 text-lg max-w-2xl">{subtitle}</p>
        </div>
        
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
"""
    for cat_title, items in categories_data.items():
        html += f"""
            <div class="bg-white rounded-2xl border border-slate-200 shadow-sm p-6 flex flex-col justify-between">
                <div>
                    <h3 class="text-xl font-bold text-slate-900 mb-4 pb-2 border-b border-slate-100">{cat_title}</h3>
                    <ul class="space-y-3 mb-6">
"""
        for name, link, desc in items:
            html += f"""                        <li>
                            <a href="{link}" class="group block">
                                <span class="font-bold text-emerald-700 group-hover:underline">{name}</span>
                                <p class="text-xs text-slate-500 mt-0.5">{desc}</p>
                            </a>
                        </li>
"""
        html += f"""                    </ul>
                </div>
                <div class="pt-4 border-t border-slate-100 text-right">
                    <a href="./" class="text-xs font-bold text-slate-400 hover:text-emerald-600">← Back to Info Hub</a>
                </div>
            </div>
"""

    html += f"""
        </div>
    </main>
    <footer class="bg-slate-900 text-slate-400 py-10 mt-20 text-center text-sm">
        <p>© 2026 BroService.in.th · Koh Phangan, Thailand</p>
    </footer>
</body>
</html>
"""
    return html

def build_all_previews():
    root_site = "/Users/andromeda/.openclaw/workspace/broservice-site"
    
    # Complete category map matching Kim's requested phangan.ru structure
    categories_en = {
        "Services & Rentals": [
            ("Currency Exchange", "currency-exchange/", "Secure rates, crypto & cash exchange on Koh Phangan"),
            ("Bike Rental", "bike-rental/", "Top scooters & motorbikes delivered to your villa"),
            ("Car Rental", "car-rental/", "Reliable cars & SUVs for island adventures"),
            ("Housing Rental", "housing-rental/", "Long & short term villas, bungalows & apartments"),
            ("Real Estate", "real-estate/", "Buy property & land investments on Koh Phangan"),
            ("Visa Document Assistance", "visa-assistance/", "Professional paperwork support & visa runs"),
            ("Coworking Space", "coworking/", "High-speed internet, ergonomic desks at Centerpoint"),
            ("Studio Rental", "studio-rental/", "Music, photo & video production studios"),
            ("Art Center", "art-center/", "Creative workshops, painting & pottery classes"),
            ("Gaming Zone", "gaming-zone/", "PC & console gaming tournaments and lounge")
        ],
        "Important & Essentials": [
            ("Emergency Help", "emergency/", "Police, tourist police, medical & rescue contacts"),
            ("Ferry Schedule", "ferries/", "Seatran, Lomprayah & Raja ferry times & piers"),
            ("Telegram Chats", "telegram-chats/", "Active community & expat chat groups"),
            ("Money & Exchange", "money-exchange/", "ATMs, banks & exchange bureaus"),
            ("SIM Cards & Mobile", "sim-cards/", "AIS, True & DTAC tourist SIM packages"),
            ("Visa Information", "visas/", "Immigration rules, extensions & requirements"),
            ("Taxi & Transport", "taxi/", "Songthaews, private drivers & island routes")
        ],
        "Interesting & Nightlife": [
            ("Parties & Nightlife", "parties/", "Full Moon Party, Jungle Party & Half Moon"),
            ("Party Schedule", "party-schedule/", "Upcoming party dates & line-ups"),
            ("Interesting Places", "places/", "Temples, viewpoints & hidden landmarks"),
            ("Beaches", "beaches/", "Thong Nai Pan, Haad Rin, Srithanu & more"),
            ("Water Activities", "water-activities/", "Snorkeling, diving, SUP & boat charters"),
            ("Sports & Games", "sports-games/", "Muay Thai camps, tennis & football"),
            ("Massage & SPA", "massage-spa/", "Traditional Thai massage & herbal saunas"),
            ("Event Calendar", "calendar/", "Festivals, workshops & community events"),
            ("Online Cameras", "cameras/", "Live island webcams & beach views")
        ],
        "Useful & Practical": [
            ("Cafes & Restaurants", "cafes/", "Best brunch spots, local food & beach bars"),
            ("Local Services", "services/", "Plumbers, AC maintenance, cleaners & water delivery"),
            ("Shops & Markets", "shops/", "Supermarkets, night markets & organic stores"),
            ("FAQ & Questions", "faq/", "Everything you need to know about island life"),
            ("Kids & Family", "kids/", "International schools, playgrounds & nurseries"),
            ("Health Insurance", "insurance/", "Clinics, hospitals & medical coverage")
        ],
        "Blog & Articles": [
            ("All Articles", "blog/", "Latest island news, guides & expat stories"),
            ("Protect Equipment", "save-equipment/", "How to save your gadgets from tropical humidity"),
            ("Pangan Dictionary", "pangan-dictionary/", "Essential Thai & island slang words")
        ],
        "Information & Project": [
            ("Centerpoint Hub", "centerpoint/", "Our main community & service base in Thong Sala"),
            ("Project News", "whats-new/", "Updates, improvements & milestone announcements"),
            ("Investments", "investments/", "Lucrative investment projects on Koh Phangan"),
            ("Support Project", "donation/", "Help us keep community services running"),
            ("Advertising", "advertising/", "Promote your business with BroService"),
            ("Contacts", "../contacts/", "Get in touch with our team directly")
        ]
    }
    
    # Write English info hub index with rich cards
    html_en = render_rich_info_page("en", "Koh Phangan Information & Services Hub", "Explore all services, emergency numbers, party schedules, beaches, and expat guides.", categories_en)
    os.makedirs(os.path.join(root_site, "info"), exist_ok=True)
    with open(os.path.join(root_site, "info", "index.html"), "w", encoding="utf-8") as f:
        f.write(html_en)
    
    print("Successfully built comprehensive rich Info Hub index with all requested previews.")

if __name__ == "__main__":
    build_all_previews()

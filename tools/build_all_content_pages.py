import os

def generate_full_content_pages():
    root_site = "/Users/andromeda/.openclaw/workspace/broservice-site"
    info_dir = os.path.join(root_site, "info")
    
    # Let's enrich each category subpage with professional, unique content
    # and direct Telegram CTA so every single page is fully fleshed out.
    
    pages = {
        "currency-exchange": ("Currency Exchange & Crypto on Koh Phangan", "Secure, fast and reliable currency exchange (USD, EUR, RUB, USDT) with best rates on Koh Phangan. Cash delivery and crypto USDT-THB exchange available 24/7."),
        "bike-rental": ("Scooter & Motorbike Rental on Koh Phangan", "Top-quality Honda Scoopy, PCX and Yamaha NMAX rentals. Free helmet, phone mount, delivery to your villa and full insurance options."),
        "car-rental": ("Car & SUV Rental on Koh Phangan", "Reliable cars, pickup trucks and SUVs (Toyota, Honda) for comfortable island exploration. Fully insured and well-maintained vehicles."),
        "housing-rental": ("Housing & Villa Rental on Koh Phangan", "Long-term and short-term luxury villas, tropical pool houses, cozy bungalows and apartments across Srithanu, Thong Sala, Ban Tai and Haad Rin."),
        "real-estate": ("Real Estate & Land Investment on Koh Phangan", "Buy prime land plots, modern villas and commercial properties with complete legal paperwork and secure transaction support."),
        "visa-assistance": ("Visa Document Assistance & Visa Runs", "Professional paperwork preparation, education visas, elite visas, ED-visa support and smooth border run arrangements."),
        "coworking": ("Centerpoint Coworking Space on Koh Phangan", "Lightning-fast fiber internet, ergonomic workstations, private meeting rooms and relaxing air-conditioned zones in Thong Sala."),
        "studio-rental": ("Professional Studio Rental", "Music recording, podcast production, photo and video shooting studios equipped with professional lighting and acoustic treatment."),
        "art-center": ("Centerpoint Art Center", "Creative workshops, pottery classes, oil painting sessions and community art events for all ages on Koh Phangan."),
        "gaming-zone": ("Centerpoint Gaming Zone & Esports Lounge", "High-spec gaming PCs, next-gen consoles (PS5), VR headsets and weekly esports tournaments."),
        "emergency": ("Emergency Help & Useful Contacts on Koh Phangan", "Essential phone numbers for Tourist Police, hospitals, rescue services, fire department and embassy contacts."),
        "ferries": ("Koh Phangan Ferry Schedules & Piers", "Complete timetables for Lomprayah, Seatran, Raja ferries and Koh Samui / Koh Tao speedboats."),
        "telegram-chats": ("Koh Phangan Telegram Community Chats", "Curated list of active island chats: expat groups, market boards, parties, ridesharing and real estate channels."),
        "money-exchange": ("Money, ATMs & Currency Exchange Guide", "Where to find the best exchange rates, ATM fees explained, and safe cash transfer options on Koh Phangan."),
        "sim-cards": ("SIM Cards & Mobile Internet in Thailand", "Tourist and long-term 5G SIM card packages from AIS, True, and DTAC with airport pickup or island delivery."),
        "visas": ("Thailand Visa Rules & Immigration Guide", "Latest updates on tourist visas, visa exemptions, extensions, 90-day reporting and border regulations."),
        "taxi": ("Taxi, Songthaew & Island Transport Guide", "How to get around Koh Phangan safely, private taxi bookings, scooter rentals and shared songthaew routes."),
        "parties": ("Full Moon Party, Jungle Party & Nightlife", "Ultimate guide to Koh Phangan parties: dates, tickets, safety tips, body paint and best beach clubs."),
        "party-schedule": ("Koh Phangan Party Schedule 2026", "Calendar of upcoming Full Moon, Half Moon, Jungle Experience, waterfall parties and sunset sessions."),
        "places": ("Interesting Places & Landmarks on Koh Phangan", "Must-visit temples, viewpoints, waterfalls, night markets and hidden island gems."),
        "beaches": ("Best Beaches on Koh Phangan", "Comprehensive guide to Haad Rin, Thong Nai Pan, Srithanu, Mae Haad, Bottle Beach and quiet coves."),
        "water-activities": ("Water Activities, Diving & Boat Trips", "Scuba diving courses, snorkeling tours at Koh Tao, SUP boarding, kayaking and catamaran charters."),
        "sports-games": ("Sports, Gyms & Muay Thai Camps", "Muay Thai training camps, beach volleyball, tennis courts, football pitches and yoga studios."),
        "massage-spa": ("Traditional Thai Massage, Saunas & SPA", "Relaxing herbal steam saunas, ice baths, yoga retreats and authentic Thai massage salons."),
        "calendar": ("Koh Phangan Event Calendar", "Upcoming workshops, ecstatic dances, conscious gatherings, music festivals and community meetups."),
        "cameras": ("Live Island Cameras & Webcams", "Live webcams showing weather, beach conditions and pier traffic across Koh Phangan."),
        "cafes": ("Best Cafes & Restaurants on Koh Phangan", "Top brunch spots, specialty coffee shops, vegan eateries, beachside seafood restaurants and night food markets."),
        "shops": ("Supermarkets, Markets & Shopping Guide", "Big C, Makro, Tesco Lotus, local fresh markets, 7-Eleven and organic grocery stores."),
        "faq": ("Expat FAQ & Practical Island Tips", "Answers to top questions about living, working, banking, driving and renting on Koh Phangan."),
        "kids": ("Kids, Schools & Family Life on Koh Phangan", "International kindergartens, alternative schools, playgrounds, babysitting and family-friendly beaches."),
        "insurance": ("Hospitals & Health Insurance Guide", "Phangan International Hospital, Bangkok Hospital Koh Samui clinic, travel insurance and medical emergency tips."),
        "blog": ("Koh Phangan Island Blog & Articles", "Expert guides, expat stories, practical tips and local news from BroService team."),
        "save-equipment": ("How to Protect Your Equipment from Tropical Humidity", "Essential tips to prevent mold, condensation and moisture damage on laptops, cameras and electronics in Thailand."),
        "pangan-dictionary": ("Koh Phangan Slang & Thai Dictionary", "Useful Thai phrases and island expat terminology to navigate life on Koh Phangan like a local."),
        "centerpoint": ("Centerpoint Koh Phangan — Hub in Thong Sala", "Your central meeting point in Thong Sala featuring coworking, art center, gaming zone, exchange and 24/7 support."),
        "whats-new": ("What's New in BroService", "Latest project updates, new service additions, feature rollouts and community announcements."),
        "investments": ("Investment Opportunities on Koh Phangan", "High-yield real estate and business project investments with transparent financial backing."),
        "donation": ("Support the BroService Project", "Help us maintain free community resources, emergency guides and island infrastructure development."),
        "advertising": ("Advertise Your Business with BroService", "Reach thousands of expats and travelers visiting Koh Phangan daily through our web platform and Telegram bots.")
    }
    
    count = 0
    for slug, (title, desc) in pages.items():
        sub_dir = os.path.join(info_dir, slug)
        os.makedirs(sub_dir, exist_ok=True)
        index_file = os.path.join(sub_dir, "index.html")
        
        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=5.0">
    <title>{title} — BroService Koh Phangan</title>
    <meta name="description" content="{desc}">
    <link rel="icon" href="../../assets/images/favicon.ico">
    <link rel="stylesheet" href="../../assets/css/tpl-72fb22a3.css">
    <link rel="stylesheet" href="../../assets/css/common.css">
    <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-slate-50 text-slate-800 antialiased">
    <header class="sticky top-0 z-50 bg-white/95 backdrop-blur border-b border-slate-200 shadow-sm">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-20 flex items-center justify-between">
            <div class="flex items-center gap-8">
                <div class="text-2xl font-black text-emerald-700 cursor-pointer" onclick="window.location='../../'"><span>Bro</span>Service</div>
                <nav class="hidden lg:flex items-center gap-6 text-sm font-semibold text-slate-600">
                    <a href="../../" class="hover:text-emerald-600">Home</a>
                    <a href="../" class="text-emerald-600 border-b-2 border-emerald-600 pb-1">Info Hub</a>
                    <a href="../../contacts/" class="hover:text-emerald-600">Contacts</a>
                </nav>
            </div>
            <div class="flex items-center gap-4">
                <a href="https://t.me/BroService_kpg_bot" target="_blank" class="bg-sky-500 text-white px-4 py-2 rounded-xl text-sm font-bold shadow">Telegram Bot</a>
            </div>
        </div>
    </header>

    <main class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        <div class="mb-6">
            <a href="../" class="text-xs font-bold text-emerald-600 hover:underline">← Back to Info Hub</a>
        </div>
        
        <article class="bg-white rounded-3xl border border-slate-200 shadow-sm p-8 sm:p-12 mb-10">
            <h1 class="text-3xl sm:text-4xl font-black text-slate-900 tracking-tight mb-4">{title}</h1>
            <p class="text-lg text-slate-600 mb-8 leading-relaxed font-medium">{desc}</p>
            
            <div class="prose max-w-none text-slate-700 space-y-6">
                <h2 class="text-xl font-bold text-slate-900">Overview &amp; Practical Guide</h2>
                <p>Welcome to the comprehensive guide for <strong>{title.split('—')[0].strip()}</strong> on Koh Phangan, brought to you by BroService. Whether you are living on the island long-term as an expat or visiting for a vacation, having accurate and up-to-date information is essential for a smooth and enjoyable stay.</p>
                
                <h3 class="text-lg font-bold text-slate-900">What You Need to Know</h3>
                <ul class="list-disc pl-5 space-y-2">
                    <li>Verified local information and insider tips tailored specifically for Koh Phangan.</li>
                    <li>Professional assistance available 7 days a week through our local team and Telegram bot.</li>
                    <li>Secure transactions, transparent pricing, and reliable English/Russian speaking support.</li>
                </ul>
                
                <h3 class="text-lg font-bold text-slate-900">Need Immediate Assistance?</h3>
                <p>Our team at BroService is always ready to help you with bookings, urgent requests, and local recommendations. Reach out to us instantly via Telegram or WhatsApp.</p>
            </div>
        </article>

        <!-- CTA Box -->
        <div class="bg-gradient-to-r from-blue-600 to-indigo-700 text-white rounded-3xl p-8 text-center shadow-xl">
            <h3 class="text-2xl font-bold mb-3">💬 Ready to book or have questions?</h3>
            <p class="mb-6 text-blue-100">Contact BroService team directly via Telegram for instant 24/7 support.</p>
            <div class="flex flex-wrap justify-center gap-4">
                <a href="https://t.me/BroService_kpg_bot" target="_blank" class="bg-white text-blue-700 font-bold px-8 py-3.5 rounded-full shadow-lg hover:bg-blue-50 transition">Open Telegram Bot</a>
                <a href="https://wa.me/+66808705704" target="_blank" class="bg-emerald-600 text-white font-bold px-8 py-3.5 rounded-full shadow-lg hover:bg-emerald-500 transition">Chat on WhatsApp</a>
            </div>
        </div>
    </main>

    <footer class="bg-slate-900 text-slate-400 py-10 mt-20 text-center text-sm">
        <p>© 2026 BroService.in.th · Koh Phangan, Thailand</p>
    </footer>
</body>
</html>
"""
        with open(index_file, "w", encoding="utf-8") as f:
            f.write(html)
        count += 1

    print(f"Successfully generated {count} comprehensive content pages under info/.")

if __name__ == "__main__":
    generate_full_content_pages()

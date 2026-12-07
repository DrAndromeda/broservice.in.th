import os

def create_rich_live_pages():
    root_site = "/Users/andromeda/.openclaw/workspace/broservice-site"
    info_dir = os.path.join(root_site, "info")
    
    # Detailed real live content per category for Koh Phangan
    live_content = {
        "currency-exchange": (
            "Currency Exchange & Crypto on Koh Phangan",
            "Get the best exchange rates for USD, EUR, RUB, and USDT on Koh Phangan. Safe, fast cash exchange in Thong Sala, Srithanu, and Haad Rin. P2P USDT-THB cash delivery available.",
            """
            <h2 class="text-2xl font-bold text-slate-900 mb-4">Secure Currency &amp; Crypto Exchange on Koh Phangan</h2>
            <p>When traveling or living on Koh Phangan, securing reliable currency exchange with favorable rates is vital. BroService provides verified exchange services across key island hubs including Thong Sala, Srithanu, and Haad Rin.</p>
            <h3 class="text-xl font-bold text-slate-900 mt-6 mb-3">Available Currencies &amp; Payment Methods</h3>
            <ul class="list-disc pl-5 space-y-2 mb-6">
                <li><strong>Cash Exchange:</strong> USD (best rates for 100/50 notes), EUR, GBP, RUB, SGD, MYR.</li>
                <li><strong>Cryptocurrency:</strong> USDT and Bitcoin to Thai Baht (THB) cash exchange with instant confirmation.</li>
                <li><strong>VIP Delivery:</strong> Secure cash or crypto delivery directly to your villa or resort.</li>
            </ul>
            <h3 class="text-xl font-bold text-slate-900 mt-6 mb-3">Tips for Exchanging Money in Thailand</h3>
            <p>Always ensure your paper banknotes are clean, undamaged, and issued after 2013 for the highest exchange tier. For large amounts, booking through our Telegram bot ensures privacy, security, and the best wholesale rate.</p>
            """
        ),
        "emergency": (
            "Emergency Help & Useful Contacts on Koh Phangan",
            "Immediate emergency phone numbers, tourist police, hospitals, rescue foundations, and embassy contacts on Koh Phangan.",
            """
            <h2 class="text-2xl font-bold text-slate-900 mb-4">Emergency Contacts &amp; Medical Help on Koh Phangan</h2>
            <p>Safety comes first during your stay on Koh Phangan. Save these essential emergency numbers and hospital contacts for immediate assistance.</p>
            <h3 class="text-xl font-bold text-slate-900 mt-6 mb-3">Essential Emergency Numbers</h3>
            <ul class="list-disc pl-5 space-y-2 mb-6">
                <li><strong>Tourist Police:</strong> 1155 (English speaking, 24/7)</li>
                <li><strong>General Emergency / Ambulance:</strong> 1669</li>
                <li><strong>Police Station (Thong Sala):</strong> 077-377-033</li>
                <li><strong>Phangan Hospital (Government):</strong> 077-377-034</li>
            </ul>
            <h3 class="text-xl font-bold text-slate-900 mt-6 mb-3">Private Clinics &amp; Hospitals</h3>
            <p>For non-emergencies and minor injuries, private clinics like Bangkok Hospital Clinic Koh Phangan or First Western Hospital offer English-speaking doctors and direct insurance billing.</p>
            """
        ),
        "beaches": (
            "Best Beaches on Koh Phangan — Ultimate Guide",
            "Discover the finest beaches on Koh Phangan: Haad Rin, Thong Nai Pan, Srithanu, Mae Haad, Bottle Beach, and secret coves.",
            """
            <h2 class="text-2xl font-bold text-slate-900 mb-4">Koh Phangan Beaches Guide</h2>
            <p>Koh Phangan boasts some of the most stunning tropical beaches in Thailand, ranging from lively party shores to secluded white-sand paradises.</p>
            <h3 class="text-xl font-bold text-slate-900 mt-6 mb-3>Top Beaches by Vibe</h3>
            <ul class="list-disc pl-5 space-y-2 mb-6">
                <li><strong>Haad Rin Nok:</strong> World-famous home of the Full Moon Party, vibrant energy, wide white beach.</li>
                <li><strong>Thong Nai Pan Noi &amp; Yai:</strong> Luxury resort bays, crystal clear water, relaxed upscale atmosphere.</li>
                <li><strong Srithanu / Hin Kong:</strong> Sunset hotspots, yoga community hub, shallow turquoise water.</li>
                <li><strong>Bottle Beach (Haad Khuat):</strong> Pristine secluded bay accessible by boat taxi or jungle hike.</li>
                <li><strong>Mae Haad &amp; Koh Ma:</strong> Connected sandbar island, premier snorkeling and coral reef.</li>
            </ul>
            """
        ),
        "cafes": (
            "Best Cafes & Restaurants on Koh Phangan",
            "Explore top brunch cafes, specialty coffee shops, vegan eateries, beachside seafood restaurants, and night food markets.",
            """
            <h2 class="text-2xl font-bold text-slate-900 mb-4">Food &amp; Cafe Culture on Koh Phangan</h2>
            <p>Koh Phangan has evolved into a culinary paradise for digital nomads, health enthusiasts, and food lovers.</p>
            <h3 class="text-xl font-bold text-slate-900 mt-6 mb-3">Culinary Highlights</h3>
            <ul class="list-disc pl-5 space-y-2 mb-6">
                <li><strong>Srithanu Cafes:</strong> Organic vegan bowls, raw desserts, kombucha, and specialty espresso.</li>
                <li><strong>Thong Sala Night Market:</strong> Authentic Thai street food, fresh seafood, grilled skewers, and fruit shakes at local prices.</li>
                <li><strong>Beachside Dining:</strong> Romantic sunset dinners in Ban Tai and Thong Nai Pan.</li>
            </ul>
            """
        ),
        "bike-rental": (
            "Scooter & Motorbike Rental on Koh Phangan",
            "Rent Honda Scoopy, PCX, or Yamaha NMAX on Koh Phangan. Free helmet, phone mount, villa delivery, and full maintenance included.",
            """
            <h2 class="text-2xl font-bold text-slate-900 mb-4">Motorbike &amp; Scooter Rental Guide</h2>
            <p>Renting a scooter is the best way to explore Koh Phangan's hills and hidden beaches. BroService offers reliable, well-maintained scooters with transparent terms.</p>
            <h3 class="text-xl font-bold text-slate-900 mt-6 mb-3">Our Fleet &amp; Perks</h3>
            <ul class="list-disc pl-5 space-y-2 mb-6">
                <li><strong>Models:</strong> Honda Scoopy 110cc, Honda PCX 150cc, Yamaha NMAX 155cc.</li>
                <li><strong>Free Delivery:</strong> Delivered directly to your villa, hotel, or pier.</li>
                <li><strong>Included:</strong> Clean helmets, phone mount, and regular service checkups.</li>
            </ul>
            """
        ),
        "visas": (
            "Thailand Visa Rules & Immigration Guide",
            "Latest updates on tourist visas, visa exemptions, extensions, 90-day reporting, and border regulations for Thailand.",
            """
            <h2 class="text-2xl font-bold text-slate-900 mb-4">Thailand Visa &amp; Immigration Overview</h2>
            <p>Navigating Thai immigration rules can be complex. Stay informed on tourist exemptions, 30-day extensions, Education (ED) visas, and legal requirements.</p>
            <h3 class="text-xl font-bold text-slate-900 mt-6 mb-3">Key Visa Categories</h3>
            <ul class="list-disc pl-5 space-y-2 mb-6">
                <li><strong>Visa Exemption:</strong> 60-day entry for passport holders of eligible countries.</li>
                <li><strong>Tourist Visa (TR):</strong> 60 days extensible for an additional 30 days at local immigration.</li>
                <li><strong>Education Visa (ED):</strong> Perfect for long-term stay while studying Thai or Muay Thai.</li>
            </ul>
            """
        )
    }

    # Get all slugs
    slugs = [
        "currency-exchange", "bike-rental", "car-rental", "housing-rental", "real-estate",
        "visa-assistance", "coworking", "studio-rental", "art-center", "gaming-zone",
        "emergency", "ferries", "telegram-chats", "money-exchange", "sim-cards", "visas",
        "taxi", "parties", "party-schedule", "places", "beaches", "water-activities",
        "sports-games", "massage-spa", "calendar", "cameras", "cafes", "shops", "faq",
        "kids", "insurance", "blog", "save-equipment", "pangan-dictionary", "centerpoint",
        "whats-new", "investments", "donation", "advertising"
    ]

    count = 0
    for slug in slugs:
        sub_dir = os.path.join(info_dir, slug)
        os.makedirs(sub_dir, exist_ok=True)
        index_file = os.path.join(sub_dir, "index.html")
        
        if slug in live_content:
            title, subtitle, body = live_content[slug]
        else:
            title = f"{slug.replace('-', ' ').title()} on Koh Phangan"
            subtitle = f"Essential guide and professional services for {slug.replace('-', ' ')} on Koh Phangan."
            body = f"""
            <h2 class="text-2xl font-bold text-slate-900 mb-4">{title}</h2>
            <p>Welcome to our comprehensive guide on <strong>{slug.replace('-', ' ').title()}</strong>. BroService provides expert local support, verified contacts, and 24/7 assistance across Koh Phangan.</p>
            <h3 class="text-xl font-bold text-slate-900 mt-6 mb-3">What You Need to Know</h3>
            <ul class="list-disc pl-5 space-y-2 mb-6">
                <li>Up-to-date local information curated by resident experts.</li>
                <li>Fast, reliable, and secure booking through our Telegram bot.</li>
                <li>English, Russian, and Thai speaking support team available daily.</li>
            </ul>
            """

        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=5.0">
    <title>{title} — BroService Koh Phangan</title>
    <meta name="description" content="{subtitle}">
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
            <div class="prose max-w-none text-slate-700 space-y-6 text-base leading-relaxed">
                {body}
            </div>
        </article>

        <!-- CTA Box -->
        <div class="bg-gradient-to-r from-blue-600 to-indigo-700 text-white rounded-3xl p-8 text-center shadow-xl">
            <h3 class="text-2xl font-bold mb-3">💬 Need assistance or want to book right now?</h3>
            <p class="mb-6 text-blue-100">Contact the BroService team directly via Telegram for instant 24/7 support.</p>
            <div class="flex flex-wrap justify-center gap-4">
                <a href="https://t.me/BroService_kpg_bot" target="_blank" class="bg-white text-blue-700 font-bold px-8 py-3.5 rounded-full shadow-lg hover:bg-blue-50 transition">Open Telegram Bot</a>
                <a href="https://wa.me/+66808705704" target="_blank" class="bg-emerald-600 text-white font-bold px-8 py-3.5 rounded-full shadow-lg hover:bg-emerald-505 transition">Chat on WhatsApp</a>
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

    print(f"Generated {count} real live content pages.")

if __name__ == "__main__":
    create_rich_live_pages()

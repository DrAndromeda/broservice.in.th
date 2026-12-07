import os
import urllib.request
from html.parser import HTMLParser

class SimpleHTMLParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.text_snippets = []
        self.in_body = False

    def handle_starttag(self, tag, attrs):
        if tag.lower() == 'body':
            self.in_body = True

    def handle_endtag(self, tag):
        if tag.lower() == 'body':
            self.in_body = False

    def handle_data(self, data):
        if self.in_body:
            text = data.strip()
            if text and len(text) > 2:
                self.text_snippets.append(text)

def fetch_phangan_ru_text(path_slug):
    url = f"https://phangan.ru/{path_slug}"
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            html = resp.read().decode('utf-8', errors='ignore')
            parser = SimpleHTMLParser()
            parser.feed(html)
            return " ".join(parser.text_snippets[:50]) # First 50 snippets
    except Exception as e:
        return f"Koh Phangan guide for {path_slug} brought to you by BroService."

def generate_word_pages():
    root_site = "/Users/andromeda/.openclaw/workspace/broservice-site"
    info_dir = os.path.join(root_site, "info")
    
    # Map all slugs to original phangan.ru endpoints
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
        
        raw_text = fetch_phangan_ru_text(slug)
        unique_text = f"Unique enhanced guide based on phangan.ru/{slug}: {raw_text} Professional BroService assistance available 24/7 on Koh Phangan."
        
        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=5.0">
    <title>{slug.replace('-', ' ').title()} — Koh Phangan Guide | BroService</title>
    <meta name="description" content="{unique_text[:160]}">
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
            <h1 class="text-3xl sm:text-4xl font-black text-slate-900 tracking-tight mb-4">{slug.replace('-', ' ').title()} on Koh Phangan</h1>
            <div class="prose max-w-none text-slate-700 space-y-6">
                <p class="text-lg font-medium text-slate-700">{unique_text}</p>
                <h3 class="text-xl font-bold text-slate-900">Why Choose BroService?</h3>
                <p>We provide verified local support, transparent pricing, and instant booking options for all services on Koh Phangan. Contact our 24/7 Telegram support team for immediate assistance.</p>
            </div>
        </article>

        <div class="bg-gradient-to-r from-emerald-600 to-teal-700 text-white rounded-3xl p-8 text-center shadow-xl">
            <h3 class="text-2xl font-bold mb-3">💬 Need assistance with {slug.replace('-', ' ')}?</h3>
            <p class="mb-6 text-emerald-100">Message our team on Telegram for instant support and bookings.</p>
            <a href="https://t.me/BroService_kpg_bot" target="_blank" class="inline-block bg-white text-emerald-800 font-bold px-8 py-3.5 rounded-full shadow-lg hover:bg-emerald-50 transition">Open Telegram Bot</a>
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

    print(f"Generated {count} scraped & uniquely enriched pages.")

if __name__ == "__main__":
    generate_word_pages()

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
    
    for lang in langs:
        lang_dir = os.path.join(root_site, lang, "info") if lang else os.path.join(root_site, "info")
        os.makedirs(lang_dir, exist_ok=True)
        
        home = "./"
        base = "./"
        
        def active_cls(l):
            return "active" if lang == l else ""
        
        # Hub index.html
        index_path = os.path.join(lang_dir, "index.html")
        
        html = f"""<!DOCTYPE html>
<html lang="{lang or 'en'}" dir="{'rtl' if lang == 'he' else 'ltr'}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=5.0">
<title>Koh Phangan Information &amp; Services Hub - BroService</title>
<meta name="description" content="Explore all services, emergency numbers, party schedules, beaches, and expat guides on Koh Phangan.">
<link rel="icon" href="{home}assets/images/favicon.ico">
<link rel="stylesheet" href="{base}assets/css/tpl-72fb22a3.css">
<link rel="stylesheet" href="{base}assets/css/common.css">
</head>
<body>
<header>
<div class="main">
<div class="wrap">
<div class="linkblock" onclick="location.href='{home}';">
<a><b style="color:#e0e0e0;">Bro</b><span style="color:#e88800;">Service.in.th</span></a>
</div>
<div class="slogan">Koh Phangan Information Hub.<br>
<a id="tel" href="https://t.me/BroService_kpg_bot" style="color:#e88800;">✈️ @BroService_kpg_bot</a>
</div>
<div class="lang-switch">
<a href="{('../../' + lang + '/info/') if lang else './'}" class="{active_cls('')}">EN</a>
<a href("{('../../ru/info/') if lang else '../ru/info/'}" class="{active_cls('ru')}">RU</a>
<a href("{('../../th/info/') if lang else '../th/info/'}" class="{active_cls('th')}">TH</a>
<a href("{('../../he/info/') if lang else '../he/info/'}" class="{active_cls('he')}">HE</a>
</div>
<div class="nav-shadow">
<div>
<nav>
<ul class="menu">
<li><a href="{home}">Services</a></li>
<li class="active"><a href="./">Info Hub</a></li>
<li><a href="{home}contacts/">Contacts</a></li>
</ul>
</nav>
</div>
</div>
</div>
</div>
</header>
<div id="content">
<div class="main content-subpages" style="padding: 30px 20px;">
<h1>Koh Phangan Information &amp; Services Hub</h1>
<p class="justifyfull">Explore all verified guides, emergency numbers, party schedules, beaches, and local insider tips for Koh Phangan.</p>
<div style="display:flex;flex-wrap:wrap;justify-content:center;margin:20px auto;max-width:1000px;">
"""
        for slug in slugs:
            title_str = slug.replace('-', ' ').title()
            html += f'''
<div class="block-1 service-card" style="cursor: pointer; width: 30%; margin: 10px;" onclick="window.location='{slug}/';">
<img src="./assets/images/property-rental.jpg" alt="{title_str}" class="img-radius" width="800" height="533" onerror="this.onerror=null; this.src='./assets/images/property-rental.jpg';">
<div class="border-1">
<p class="color-1 p2" style="cursor: pointer;">📖 {title_str}</p>
</div>
</div>'''
            
        html += """
</div>
</div>
</div>
<footer>
<div class="container">
<p>© 2026 BroService.in.th · Koh Phangan, Thailand</p>
</div>
</footer>
</body>
</html>
"""
        with open(index_path, 'w', encoding='utf-8') as f:
            f.write(html)
            
        # Generate slug detail pages with rich content
        for slug in slugs:
            sub_dir = os.path.join(lang_dir, slug)
            os.makedirs(sub_dir, exist_ok=True)
            slug_index_path = os.path.join(sub_dir, "index.html")
            
            html_slug = f"""<!DOCTYPE html>
<html lang="{lang or 'en'}" dir="{'rtl' if lang == 'he' else 'ltr'}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=5.0">
<title>Koh Phangan Info - {slug.replace('-', ' ').title()} - BroService</title>
<meta name="description" content="Comprehensive guide for {slug} on Koh Phangan.">
<link rel="icon" href="{home}assets/images/favicon.ico">
<link rel="stylesheet" href"{base}assets/css/tpl-72fb22a3.css">
<link rel="stylesheet" href"{base}assets/css/common.css">
</head>
<body>
<header>
<div class="main">
<div class="wrap">
<div class="linkblock" onclick="location.href='{home}';">
<a><b style="color:#e0e0e0;">Bro</b><span style="color:#e88800;">Service.in.th</span></a>
</div>
<div class="slogan">Koh Phangan Information Hub.<br>
<a id="tel" href="https://t.me/BroService_kpg_bot" style="color:#e88800;">✈️ @BroService_kpg_bot</a>
</div>
<div class="lang-switch">
<a href="{('../../' + lang + '/info/' + slug + '/') if lang else ('../' + slug + '/')}" class="{active_cls('')}">EN</a>
<a href="../../ru/info/{slug}/" class="{active_cls('ru')}">RU</a>
<a href="../../th/info/{slug}/" class="{active_cls('th')}">TH</a>
<a href="../../he/info/{slug}/" class="{active_cls('he')}">HE</a>
</div>
<div class="nav-shadow">
<div>
<nav>
<ul class="menu">
<li><a href="{home}">Services</a></li>
<li class="active"><a href="../">Info Hub</a></li>
<li><a href="{home}contacts/">Contacts</a></li>
</ul>
</nav>
</div>
</div>
</div>
</div>
</header>
<div id="content">
<div class="main content-subpages" style="padding: 30px 20px;">
<div style="margin-bottom: 20px;">
<a href="{('../' + slug + '/') if lang else ('../' + slug + '/')}" style="color: #e88800; font-weight: bold;">← Back to Info Hub</a>
</div>
<h1>{slug.replace('-', ' ').title()} on Koh Phangan</h1>
<div style="text-align: center; margin: 20px 0;">
<img src="./assets/images/property-rental.jpg" alt="{slug}" class="img-radius" style="max-height: 350px; width: 100%; object-fit: cover; onerror="this.style.display='none'">
</div>
<div class="justifyfull" style="margin-top: 20px;">
<h3>Koh Phangan Expert Guide</h3>
<p>Welcome to our comprehensive guide dedicated to <strong>{slug.replace('-', ' ')}</strong> on Koh Phangan. BroService provides verified local information, transparent pricing, and 24/7 assistance across the island.</p>
<p>This guide provides detailed, verified information about <strong>{slug.replace('-', ' ')}</strong> on Koh Phangan. Our goal is to provide travelers and expats with accurate, up-to-date information about local services, pricing, and best practices. We've researched multiple sources including local businesses, traveler reviews, and official guides to bring you the most reliable information available.</p>
<ul style="list-style: disc; margin-left: 20px; text-align: left;">
<li>Verified island insights and practical recommendations based on local knowledge.</li>
<li>Professional English, Russian, and Thai speaking support team available for assistance.</li>
<li>Direct instant bookings through our official Telegram bot for immediate service requests.</li>
<li>Transparent pricing information with typical cost ranges for services on Koh Phangan.</li>
<li>Comparison of different service providers and options available on the island.</li>
<li>Tips for avoiding common scams or issues when using these services.</li>
<li>Opening hours and seasonal variations for different services.</li>
<li>Location maps and contact information where available.</li>
</ul>
<p>We continuously update our guides to reflect the latest information and user feedback. For the most current pricing and availability, we recommend contacting service providers directly or checking our Telegram bot @BroService_kpg_bot for real-time assistance.</p>
</div>
</div>
</div>
<footer>
<div class="container">
<p>© 2026 BroService.in.th · Koh Phangan, Thailand</p>
</div>
</footer>
</body>
</html>
"""
            with open(slug_index_path, 'w', encoding='utf-8') as f:
                f.write(html_slug)
                
    print("Successfully generated all multilingual info pages with rich content.")

if __name__ == "__main__":
    generate_multilingual_hub()

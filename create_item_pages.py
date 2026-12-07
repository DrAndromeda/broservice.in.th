#!/usr/bin/env python3
"""
Generate landing pages for each phangan.ru menu item under info/
Creates 4 languages (EN, RU, TH, HE) for ~40 items
"""

import os
import re

# Base directory
BASE = '/Users/andromeda/.openclaw/workspace/broservice-site'

# Define all items with slug, labels in 4 languages, and description
# Format: (slug, en_label, ru_label, th_label, he_label, description)
ITEMS = [
    # Services category
    ("currency-exchange", "Currency Exchange", "Обмен валют", "แลกเปลี่ยนเงิน", "המרת מטבע", "Find reliable currency exchange services on Koh Phangan with competitive rates."),
    ("bike-rental", "Bike Rental", "Аренда байка", "เช่ามอเตอร์ไซค์", "השכרת אופנוע", "Rent scooters and motorbikes for exploring Koh Phangan."),
    ("car-rental", "Car Rental", "Аренда авто", "เช่ารถยนต์", "השכרת רכב", "Car and SUV rental options for comfortable island travel."),
    ("housing-rental", "Housing Rental", "Аренда жилья", "เช่าที่พัก", "השכרת דיור", "Find apartments, villas, and bungalows for rent on Koh Phangan."),
    ("real-estate", "Real Estate", "Недвижимость", "อสังหาริมทรัพย์", "נדל״ן", "Property sales and long-term investment opportunities on Koh Phangan."),
    ("visa-assistance", "Visa Document Assistance", "Помощь с документами для визы", "ความช่วยเหลือด้านวีซ่า", "עזרה במסמכי ויזה", "Professional help with Thai visa applications and extensions."),
    ("coworking", "Coworking Space", "Коворкинг", "พื้นที่ทำงานร่วมกัน", "מרחב עבודה משותף", "Modern coworking spaces with high-speed internet on Koh Phangan."),
    ("art-center", "Art Center", "Арт-центр", "ศูนย์ศิลปะ", "מרכז אמנות", "Creative spaces for workshops, exhibitions, and art classes."),
    ("gaming-zone", "Gaming Zone", "Игровая зона", "โซนเกม", "אזור משחקים", "Entertainment centers with video games, VR, and board games."),
    ("studio-rental", "Studio Rental", "Аренда студий", "เช่าสตูดิโอ", "השכרת סטודיו", "Professional photo, video, and audio studio rentals."),
    # Important category
    ("emergency", "Emergency Help", "Экстренная помощь", "ความช่วยเหลือฉุกเฉิน", "עזרה דחופה", "24/7 emergency contacts: hospitals, police, ambulance on Koh Phangan."),
    ("ferries", "Ferry Schedule", "Паромы", "ตารางเรือเฟอร์รี", "לוח זמנים של מעבורות", "Ferry timetables, tickets, and ports for Koh Phangan connections."),
    ("telegram-chats", "Telegram Chats", "Telegram чаты", "แชทเทเลแกรม", "צ'אטים טלגרם", "Community Telegram groups for Koh Phangan residents and visitors."),
    ("money-exchange", "Money & Currency Exchange", "Деньги и обмен валют", "เงินและการแลกเปลี่ยน", "כסף והמרת מטבע", "Where to exchange money, ATM locations, and banking services."),
    ("sim-cards", "SIM Cards & Mobile", "SIM-карты", "ซิมการ์ด", "כרטיסי סים", "Thai SIM cards, data packages, and mobile top-up options."),
    ("visas", "Visa Information", "Визы", "ข้อมูลวีซ่า", "מידע ויזה", "Thai visa types, requirements, and application process for Koh Phangan."),
    ("taxi", "Taxi & Transport", "Такси", "แท็กซี่", "מוניות", "Taxi services, songthaews, and ride-hailing on Koh Phangan."),
    # Interesting category
    ("parties", "Parties & Nightlife", "Тусовки и пати", "ปาร์ตี้และไนต์ไลฟ์", "מסיבות וחיי לילה", "Full Moon Party, Half Moon, Waterfall, and other Koh Phangan events."),
    ("party-schedule", "Party Schedule", "Расписание вечеринок", "ตารางปาร์ตี้", "לוח מסיבות", "Upcoming party dates, lineups, and ticket info for Koh Phangan."),
    ("places", "Interesting Places", "Интересные места", "สถานที่น่าสนใจ", "מקומות מעניינים", "Viewpoints, temples, waterfalls, and hidden gems on Koh Phangan."),
    ("beaches", "Beaches", "Пляжи Пангана", "ชายหาดพะงัน", "חופים", "Guide to all Koh Phangan beaches: Haad Rin, Thong Nai Pan, Bottle Beach, and more."),
    ("water-activities", "Water Activities", "Водные развлечения", "กิจกรรมน้ำ", "פעילויות מים", "Snorkeling, diving, kayaking, paddleboarding, and boat tours."),
    ("sports-games", "Sports & Games", "Спорт и игры", "กีฬาและเกม", "ספורט ומשחקים", "Gyms, yoga studios, muay thai, beach volleyball, and sports facilities."),
    ("massage-spa", "Massage, Saunas & SPA", "Массаж, сауны и SPA", "นวด สปา และซาวน่า", "מסאז׳, סאונה וספא", "Traditional Thai massage, spa treatments, saunas, and wellness centers."),
    ("calendar", "Event Calendar", "Календарь событий", "ปฏิทินกิจกรรม", "לוח אירועים", "Monthly calendar of festivals, markets, workshops, and community events."),
    ("cameras", "Online Cameras", "Онлайн-камеры", "กล้องออนไลน์", "מצלמות אונליין", "Live webcams showing Koh Phangan beaches and weather conditions."),
    # Useful category
    ("cafes", "Cafes & Restaurants", "Кафе", "คาเฟ่และร้านอาหาร", "בתי קפה", "Best cafes, restaurants, and street food spots on Koh Phangan."),
    ("services", "Local Services", "Услуги", "บริการท้องถิ่น", "שירותים מקומיים", "Laundry, tailoring, bike repair, and other everyday services."),
    ("shops", "Shops & Markets", "Магазины", "ร้านค้าและตลาด", "חנויות ושווקים", "Supermarkets, convenience stores, night markets, and shopping areas."),
    ("faq", "FAQ & Questions", "Прочие вопросы", "คำถามที่พบบ่อย", "שאלות נפוצות", "Frequently asked questions about living and visiting Koh Phangan."),
    ("kids", "Kids & Family", "Детский раздел", "เด็กและครอบครัว", "ילדים ומשפחה", "Family-friendly activities, schools, playgrounds, and kids' services."),
    ("insurance", "Health Insurance", "Медицинская страховка", "ประกันสุขภาพ", "ביטוח בריאות", "Travel and health insurance options for Thailand and Koh Phangan."),
    # Blog category
    ("blog", "Blog - All Articles", "Блог - Все статьи", "บล็อก - ทุกบทความ", "בלוג - כל המאמרים", "All blog posts about Koh Phangan life, tips, and guides."),
    ("save-equipment", "How to Protect Equipment from Humidity", "Как сохранить технику от влажности", "วิธีปกป้องอุปกรณ์จากความชื้น", "איך לשמור על ציוד מלחות", "Tips for protecting electronics and gear in Koh Phangan's tropical climate."),
    ("pangan-dictionary", "Pangan Dictionary", "Панганский словарь", "คำศัพท์พะงัน", "מילון פנגאן", "Essential Thai words and local slang for Koh Phangan visitors."),
    # Information category
    ("centerpoint", "Centerpoint", "Сenterpoint", "เซ็นเตอร์พอยต์", "סנטרפוינט", "Main community hub: coworking, art, events, and social space."),
    ("whats-new", "Project News", "Новости проекта", "ข่าวโครงการ", "חדשות הפרויקט", "Latest updates and announcements from the phangan.ru project."),
    ("investments", "Investment Projects", "Инвестиции в проекты", "โครงการลงทุน", "פרויקטי השקעה", "Investment opportunities in Koh Phangan real estate and businesses."),
    ("donation", "Support the Project", "Поддержать проект", "สนับสนุนโครงการ", "תמיכה בפרויקט", "Ways to support the phangan.ru community project."),
    ("advertising", "Advertising", "Реклама", "โฆษณา", "פרסום", "Advertising options on phangan.ru and partner platforms."),
    ("contacts", "Contacts", "Контакты", "ติดต่อเรา", "צור קשר", "Contact information for phangan.ru team and partners."),
]

# Language config
LANGS = {
    'en': {'dir': 'info', 'lang_code': 'en', 'og_locale': 'en_US', 'alt_en': 'en', 'alt_ru': 'ru', 'alt_th': 'th', 'alt_he': 'he'},
    'ru': {'dir': 'ru/info', 'lang_code': 'ru', 'og_locale': 'ru_RU', 'alt_en': 'en', 'alt_ru': 'ru', 'alt_th': 'th', 'alt_he': 'he'},
    'th': {'dir': 'th/info', 'lang_code': 'th', 'og_locale': 'th_TH', 'alt_en': 'en', 'alt_ru': 'ru', 'alt_th': 'th', 'alt_he': 'he'},
    'he': {'dir': 'he/info', 'lang_code': 'he', 'og_locale': 'he_IL', 'alt_en': 'en', 'alt_ru': 'ru', 'alt_th': 'th', 'alt_he': 'he'},
}

# Load base template for each language
def load_base_template(lang):
    template_path = os.path.join(BASE, LANGS[lang]['dir'], 'services', 'index.html')
    with open(template_path, 'r', encoding='utf-8') as f:
        return f.read()

# Generate page for one item in one language
def generate_page(lang, item):
    slug, en_label, ru_label, th_label, he_label, desc = item
    labels = {'en': en_label, 'ru': ru_label, 'th': th_label, 'he': he_label}
    label = labels[lang]
    
    # Canonical URL
    if lang == 'en':
        canon = f'https://broservice.in.th/info/{slug}/'
    else:
        canon = f'https://broservice.in.th/{lang}/info/{slug}/'
    
    # Alternate URLs
    alternates = {}
    for alt_lang in ['en', 'ru', 'th', 'he']:
        if alt_lang == 'en':
            alternates[alt_lang] = f'https://broservice.in.th/info/{slug}/'
        else:
            alternates[alt_lang] = f'https://broservice.in.th/{alt_lang}/info/{slug}/'
    alternates['x-default'] = f'https://broservice.in.th/info/{slug}/'
    
    # Load template
    template = load_base_template(lang)
    
    # Replacements
    cfg = LANGS[lang]
    
    # 1. html lang
    template = template.replace(f'<html lang="{cfg["lang_code"]}">', f'<html lang="{cfg["lang_code"]}">')
    # Actually the template might have different lang, just replace first occurrence
    template = re.sub(r'<html lang="[^"]*">', f'<html lang="{cfg["lang_code"]}">', template, count=1)
    
    # 2. title
    template = re.sub(r'<title>.*?</title>', f'<title>{label} — Koh Phangan</title>', template, count=1)
    
    # 3. meta description (first one)
    template = re.sub(r'<meta name="description" content="[^"]*">', 
                      f'<meta name="description" content="{label} on Koh Phangan: {desc}">', template, count=1)
    
    # 4. canonical
    template = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{canon}">', template, count=1)
    
    # 5. og:title
    template = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{label} — Koh Phangan">', template, count=1)
    
    # 6. og:description
    template = re.sub(r'<meta property="og:description" content="[^"]*">', 
                      f'<meta property="og:description" content="{label} on Koh Phangan: {desc}">', template, count=1)
    
    # 7. og:url
    template = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{canon}">', template, count=1)
    
    # 8. og:locale
    template = re.sub(r'<meta property="og:locale" content="[^"]*">', f'<meta property="og:locale" content="{cfg["og_locale"]}">', template, count=1)
    
    # 9. twitter:title
    template = re.sub(r'<meta name="twitter:title" content="[^"]*">', f'<meta name="twitter:title" content="{label} — Koh Phangan">', template, count=1)
    
    # 10. twitter:description
    template = re.sub(r'<meta name="twitter:description" content="[^"]*">', 
                      f'<meta name="twitter:description" content="{label} on Koh Phangan: {desc}">', template, count=1)
    
    # 11. hreflang alternates (5 of them)
    for alt_lang, url in alternates.items():
        if alt_lang == 'x-default':
            template = re.sub(r'<link rel="alternate" hreflang="x-default" href="[^"]*">', 
                              f'<link rel="alternate" hreflang="x-default" href="{url}">', template, count=1)
        else:
            template = re.sub(rf'<link rel="alternate" hreflang="{alt_lang}" href="[^"]*">', 
                              f'<link rel="alternate" hreflang="{alt_lang}" href="{url}">', template, count=1)
    
    # 12. breadcrumb - replace the container div
    # Pattern: <div class="container"><a href="...">...</a> <span>›</span> ...</div>
    # We'll replace with a simple breadcrumb: Home > Info > Label
    if lang == 'en':
        breadcrumb = f'<div class="container"><a href="/">Home</a> <span>›</span> <a href="/info/">Info</a> <span>›</span> <span>{label}</span></div>'
    else:
        breadcrumb = f'<div class="container"><a href="/">Home</a> <span>›</span> <a href="/{lang}/info/">Info</a> <span>›</span> <span>{label}</span></div>'
    
    # Replace breadcrumb container
    template = re.sub(r'<div class="container"><a href="[^"]*">[^<]*</a> <span>›</span> <a href="[^"]*">[^<]*</a> <span>›</span> <span>[^<]*</span></div>', 
                      breadcrumb, template, count=1)
    
    # 13. h1 in main
    template = re.sub(r'<h1>[^<]*</h1>', f'<h1>{label}</h1>', template, count=1)
    
    # 14. First paragraph after h1 (the description paragraph)
    # Find pattern: <h1>...</h1>\n    <p>...</p> and replace the p content
    template = re.sub(r'(<h1>[^<]*</h1>\s*<p>)[^<]*(</p>)', rf'\1{desc}\2', template, count=1)
    
    # 15. Remove the services-grid section (the grid of service cards) - replace with simple content
    # Find from <div class="services-grid"> to </div> (the closing of services-grid)
    template = re.sub(r'<div class="services-grid">.*?</div>\s*</div>\s*</main>', 
                      f'<p>{desc}</p>\n    <p>More detailed information about <strong>{label}</strong> will be available soon.</p>\n    </div></main>', 
                      template, count=1, flags=re.DOTALL)
    
    # Write output
    out_dir = os.path.join(BASE, cfg['dir'], slug)
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, 'index.html')
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(template)
    
    return out_path

def main():
    for lang in LANGS:
        print(f"Generating {lang} pages...")
        for item in ITEMS:
            path = generate_page(lang, item)
            print(f"  Created: {path}")

if __name__ == '__main__':
    main()
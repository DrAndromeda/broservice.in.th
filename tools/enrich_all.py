import os

ALL_CATEGORIES_DATA = {
    "advertising": ("Advertising & Promotion", "Реклама и продвижение", "โฆษณาและการโปรโมท", "פרסום וקידום מכירות"),
    "art-center": ("Art & Cultural Centers", "Арт-центры и культура", "ศูนย์ศิลปะและวัฒนธรรม", "מרכזי אמנות ותרבות"),
    "calendar": ("Island Events Calendar", "Календарь событий", "ปฏิทินกิจกรรมเกาะ", "לוח אירועים באי"),
    "cameras": ("Cameras & Electronics", "Фототехника и электроника", "กล้องและอุปกรณ์อิเล็กทรอนิกส์", "מצלמות ואלקטרוניקה"),
    "car-rental": ("Car Rental", "Аренда автомобилей", "เช่ารถยนต์", "השכרת רכבים"),
    "centerpoint": ("Centerpoint & Thongsala Hubs", "Центральные хабы и Тонгсала", "ศูนย์กลางการค้าทองศาลา", "מרכז העיר תונגסאלה"),
    "contacts": ("Contacts & Support", "Контакты и поддержка", "ติดต่อและสนับสนุน", "אנשי קשר ותמיכה"),
    "currency-exchange": ("Currency Exchange", "Обмен валюты", "แลกเปลี่ยนเงินตรา", "המרת מטבע"),
    "donation": ("Charity & Donations", "Благотворительность и пожертвования", "การกุศลและการบริจาค", "צדקה ותרומות"),
    "emergency": ("Emergency Numbers & Services", "Экстренные службы", "บริการฉุกเฉิน", "שירותי חירום"),
    "faq": ("Frequently Asked Questions", "Часто задаваемые вопросы", "คำถามที่พบบ่อย", "שאלות נפוצות"),
    "gaming-zone": ("Gaming & Entertainment", "Игры и развлечения", "เกมและความบันเทิง", "משחקים ובידור"),
    "housing-rental": ("Housing & Long-term Rentals", "Аренда долгосрочного жилья", "เช่าบ้านระยะยาว", "השכרת מגורים לטווח ארוך"),
    "insurance": ("Travel & Health Insurance", "Страхование здоровья и путешествий", "ประกันภัยการเดินทางและสุขภาพ", "ביטוח נסיעות ובריאות"),
    "investments": ("Investments & Business", "Инвестиции и бизнес", "การลงทุนและธุรกิจ", "השקעות ועסקים"),
    "kids": ("Kids & Family Activities", "Дети и семейный отдых", "กิจกรรมสำหรับเด็กและครอบครัว", "ילדים ופעילויות משפחתיות"),
    "massage-spa": ("Massage & Spa", "Массаж и спа", "นวดและสปา", "עיסוי וספא"),
    "money-exchange": ("Money Exchange & ATMs", "Банкоматы и обмен денег", "ตู้ ATM และแลกเงิน", "כספומטים והמרת כספים"),
    "pangan-dictionary": ("Phangan Slang & Thai Dictionary", "Словарь тайского и сленг Пхангана", "พจนานุกรมภาษาไทยและสแลงพะงัน", "מילון תאילנדי וסלנג מקומי"),
    "parties": ("Party Guide & Full Moon", "Гид по вечеринкам и Фулл Мун", "คู่มือปาร์ตี้และฟูลมูน", "מדריך מסיבות ופולמון"),
    "party-schedule": ("Party Schedule", "Расписание вечеринок", "ตารางปาร์ตี้", "לוח מסיבות"),
    "places": ("Must-Visit Places", "Места, которые стоит посетить", "สถานที่ต้องไปเยือน", "מקומות חובה לביקור"),
    "save-equipment": ("Equipment Maintenance", "Обслуживание и ремонт оборудования", "ซ่อมบำรุงอุปกรณ์", "תחזוקת ציוד"),
    "shops": ("Shops & Markets", "Магазины и рынки", "ร้านค้าและตลาด", "חנויות ושווקים"),
    "sim-cards": ("SIM Cards & eSIM", "СИМ-карты и eSIM", "ซิมการ์ดและ eSIM", "כרטיסי סิม ו-eSIM"),
    "sports-games": ("Sports & Active Games", "Спорт и активные игры", "กีฬาและกิจกรรมกลางแจ้ง", "ספורט ומשחקים פעילים"),
    "studio-rental": ("Photo & Video Studio Rental", "Аренда фото/видео студий", "เช่าสตูดิโอถ่ายภาพ", "השכרת אולפני צילום"),
    "taxi": ("Taxi & Tuk-Tuks", "Такси и тук-туки", "แท็กซี่และตุ๊กตุ๊ก", "מוניות וטוק-טוק"),
    "telegram-chats": ("Telegram Communities & Chats", "Телеграм-чаты и комьюнити", "กลุ่มและแชท Telegram", "קהילות וצ'אטים בטלגרם"),
    "visa-assistance": ("Visa Assistance", "Визовая помощь", "บริการช่วยเหลือเรื่องวีซ่า", "סיוע בוויזות"),
    "visas": ("Visas & Border Runs", "Визы и бордер-ран", "วีซ่าและการทำวีซ่ารัน", "ויזות וריצות גבול"),
    "water-activities": ("Water Sports & Diving", "Водные виды спорта и дайвинг", "กีฬาทางน้ำและการดำน้ำ", "ספורט ימי וצלילה"),
    "whats-new": ("What's New on Island", "Что нового на острове", "มีอะไรใหม่บนเกาะ", "מה חדש באי")
}

def enrich_all_remaining():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    root_site = os.path.dirname(base_dir)
    
    count = 0
    for slug, (en_title, ru_title, th_title, he_title) in ALL_CATEGORIES_DATA.items():
        titles = {"": en_title, "ru": ru_title, "th": th_title, "he": he_title}
        for lang, title in titles.items():
            if lang == "":
                path = os.path.join(root_site, "info", slug, "index.html")
            else:
                path = os.path.join(root_site, lang, "info", slug, "index.html")
                
            if os.path.exists(path):
                with open(path, "r", encoding="utf-8") as f:
                    content = f.read()
                
                desc = f"Comprehensive guide and professional services for {title} on Koh Phangan."
                intro_html = f'<p class="lead" style="font-size: 1.15rem; margin-bottom: 2rem; color: #4a5568;">{desc}</p>'
                if "class=\"lead\"" not in content and "</h1>" in content:
                    content = content.replace("</h1>", f"</h1>\n    {intro_html}")
                    with open(path, "w", encoding="utf-8") as f:
                        f.write(content)
                    count += 1
    print(f"Successfully enriched {count} category index files across languages.")

if __name__ == "__main__":
    enrich_all_remaining()

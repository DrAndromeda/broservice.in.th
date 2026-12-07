import os

OTHER_CATEGORIES = [
    ("coworking", {
        "": ("Coworking Spaces", "Best remote work hubs, fast Wi-Fi spots, and shared offices on Koh Phangan."),
        "ru": ("Коворкинги", "Лучшие рабочие пространства, места с быстрым Wi-Fi и офисы на Ко Пхангане."),
        "th": ("โคเวอกิ้งสเปซ", "พื้นที่ทำงานยอดนิยม อินเทอร์เน็ตความเร็วสูง และออฟฟิศแชร์บนเกาะพะงัน"),
        "he": ("חללי עבודה משותפים", "מרכזי העבודה מרחוק הטובים ביותר, מקומות עם Wi-Fi מהיר ומשרדים משותפים בקופנגן.")
    }),
    ("real-estate", {
        "": ("Real Estate & Housing", "Long-term villa rentals, apartments, land sales, and property search tips."),
        "ru": ("Недвижимость и жилье", "Долгосрочная аренда вилл, апартаментов, продажа земли и советы по поиску жилья."),
        "th": ("อสังหาริมทรัพย์และที่พัก", "เช่าวิลล่าระยะยาว อพาร์ตเมนต์ ขายที่ดิน และเคล็ดลับการหาที่พัก"),
        "he": ("נדל\"ן ומגורים", "השכרת וילות לטווח ארוך, דירות, מכירת קרקעות וטיפים לחיפוש נכסים.")
    }),
    ("ferries", {
        "": ("Ferries & Speedboats", "Schedules, ticket booking, piers, and boat transfers between Koh Phangan, Samui, and Tao."),
        "ru": ("Паромы и катера", "Расписание, покупка билетов, пирсы и трансферы между Ко Пханганом, Самуи и Тао."),
        "th": ("เรือเฟอร์รี่และสปีดโบ๊ท", "ตารางเวลา จองตั๋ว ท่าเรือ และการเดินทางระหว่างเกาะพะงัน สมุย และเต่า"),
        "he": ("מעבורות וסירות מהירות", "לוחות זמנים, הזמנת כרטיסים, מזחים והעברות ימיות בין קופנגן, סאמוי וטא오.")
    }),
    ("medical-emergency", {
        "": ("Medical & Emergency", "Hospitals, clinics, pharmacies, emergency numbers, and health safety tips on the island."),
        "ru": ("Медицина и экстренные службы", "Больницы, клиники, аптеки, экстренные номера и безопасность здоровья на острове."),
        "th": ("การแพทย์และฉุกเฉิน", "โรงพยาบาล คลินิก ร้านขายยา เบอร์ฉุกเฉิน และคำแนะนำด้านสุขภาพบนเกาะ"),
        "he": ("רפואה וחירום", "בתי חולים, מרפאות, בתי מרקחת, מספרי חירום וטיפים לבריאות ובטיחות באי.")
    }),
    ("motorbike-rental", {
        "": ("Scooter & Motorbike Rental", "How to rent a bike safely, insurance, traffic rules, and recommended rental shops."),
        "ru": ("Аренда байков", "Как безопасно арендовать скутер, страховка, правила движения и проверенные прокаты."),
        "th": ("เช่ารถมอเตอร์ไซค์", "วิธีเช่ารถอย่างปลอดภัย ประกันภัย กฎจราจร และร้านเช่าที่แนะนำ"),
        "he": ("השכרת אופנועים וקטנועים", "איך לשכור אופנוע בבטחה, ביטוח, חוקי תנועה וחברות השכר מומלצות.")
    })
]

def enrich_remaining():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    root_site = os.path.dirname(base_dir)
    
    for cat_slug, lang_data in OTHER_CATEGORIES:
        for lang, (title, desc) in lang_data.items():
            if lang == "":
                path = os.path.join(root_site, "info", cat_slug, "index.html")
            else:
                path = os.path.join(root_site, lang, "info", cat_slug, "index.html")
                
            if os.path.exists(path):
                with open(path, "r", encoding="utf-8") as f:
                    content = f.read()
                
                intro_html = f'<p class="lead" style="font-size: 1.15rem; margin-bottom: 2rem; color: #4a5568;">{desc}</p>'
                if "class=\"lead\"" not in content and "</h1>" in content:
                    content = content.replace("</h1>", f"</h1>\n    {intro_html}")
                    with open(path, "w", encoding="utf-8") as f:
                        f.write(content)
                    print(f"Enriched remaining: {path}")

if __name__ == "__main__":
    enrich_remaining()

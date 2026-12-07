import os

CATEGORIES = [
    ("beaches", {
        "": ("Beaches & Coastline Guide", "Complete guide to the best beaches on Koh Phangan: swimming, sunsets, snorkeling, and hidden coves."),
        "ru": ("Путеводитель по пляжам", "Полный гид по лучшим пляжам Ко Пхангана: купание, закаты, снорклинг и уединенные бухты."),
        "th": ("คู่มือหาดและชายฝั่ง", "คู่มือฉบับสมบูรณ์เกี่ยวกับหาดที่ดีที่สุดในเกาะพะงัน: การว่ายน้ำ พระอาทิตย์ตก และจุดดำน้ำตื้น"),
        "he": ("מדריך חופים וקו חוף", "המדריך המלא לחופים הטובים ביותר בקופנגן: שחייה, שקיעות, שנורקלינג ומפרצים נסתרים.")
    }),
    ("shops", {
        "": ("Shops & Supermarkets", "Where to buy groceries, clothing, electronics, and local goods on Koh Phangan."),
        "ru": ("Магазины и супермаркеты", "Где купить продукты, одежду, технику и местные товары на Ко Пхангане."),
        "th": ("ร้านค้าและซูเปอร์มาร์เก็ต", "แหล่งซื้อของชำ เสื้อผ้า เครื่องใช้ไฟฟ้า และสินค้าท้องถิ่นในเกาะพะงัน"),
        "he": ("חנויות וסופרמרקטים", "איפה לקנות מצרכים, בגדים, מוצרי אלקטרוניקה ומוצרים מקומיים בקופנגן.")
    }),
    ("cafes", {
        "": ("Cafes & Restaurants", "Best dining spots, coffee shops, digital nomad cafes, and local Thai food on the island."),
        "ru": ("Кафе и рестораны", "Лучшие заведения, кофейни, кафе для удаленщиков и местная тайская еда на острове."),
        "th": ("คาเฟ่และร้านอาหาร", "ร้านอาหารยอดนิยม คาเฟ่สำหรับคนทำงาน และอาหารไทยท้องถิ่นบนเกาะ"),
        "he": ("בתי קפה ומסעדות", "מקומות האוכל הטובים ביותר, בתי קפה לנוודים דיגיטליים ואוכל תאי מקומי באי.")
    }),
    ("taxi", {
        "": ("Taxi & Island Transport", "How to get around Koh Phangan: songthaews, taxi rates, scooter rentals, and private transfers."),
        "ru": ("Такси и транспорт", "Как передвигаться по Ко Пхангану: сонгтео, цены на такси, аренда байков и трансферы."),
        "th": ("แท็กซี่และการเดินทาง", "วิธีเดินทางรอบเกาะพะงัน: รถสองแถว ค่าแท็กซี่ เช่ามอเตอร์ไซค์ และรถรับส่งส่วนตัว"),
        "he": ("מוניות ותחבורה", "איך להתנייד בקופנגן: סונגטאו, מחירי מוניות, השכרת אופנועים והעברות פרטיות.")
    }),
    ("visas", {
        "": ("Visas & Immigration Guide", "Information on Thai tourist visas, extensions, border runs, and 90-day reporting."),
        "ru": ("Визы и иммиграция", "Информация о тайских туристических визах, продлениях, бордер-раннах и 90-дневном учете."),
        "th": ("วีซ่าและการตรวจคนเข้าเมือง", "ข้อมูลเกี่ยวกับวีซ่านักท่องเที่ยวไทย การขยายเวลา การทำวีซ่ารัน และการรายงานตัว 90 วัน"),
        "he": ("ויזות והגירה", "מידע על ויזות תייר לתאילנד, האכרות, ריצות גבול ודיווח 90 יום.")
    }),
    ("sim-cards", {
        "": ("SIM Cards & Mobile Internet", "Best mobile operators, 5G packages, eSIMs, and getting connected upon arrival in Thailand."),
        "ru": ("СИМ-карты и связь", "Лучшие мобильные операторы, пакеты 5G, eSIM и подключение интернета по приезде в Таиланд."),
        "th": ("ซิมการ์ดและอินเทอร์เน็ตมือถือ", "ผู้ให้บริการมือถือที่ดีที่สุด แพ็กเกจ 5G, eSIM และการเชื่อมต่ออินเทอร์เน็ตเมื่อมาถึงไทย"),
        "he": ("כרטיסי סิม ואינטרнет סלולרי", "מפעילי הסלולר הטובים ביותר, חבילות 5G, eSIM וחיבור לאינטרנט עם ההגעה לתאילנד.")
    })
]

def update_category_pages():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    root_site = os.path.dirname(base_dir)
    
    for cat_slug, lang_data in CATEGORIES:
        for lang, (title, desc) in lang_data.items():
            if lang == "":
                path = os.path.join(root_site, "info", cat_slug, "index.html")
            else:
                path = os.path.join(root_site, lang, "info", cat_slug, "index.html")
                
            if os.path.exists(path):
                with open(path, "r", encoding="utf-8") as f:
                    content = f.read()
                
                # Insert rich intro paragraph right after <h1> if not already present
                intro_html = f'<p class="lead" style="font-size: 1.15rem; margin-bottom: 2rem; color: #4a5568;">{desc}</p>'
                if "class=\"lead\"" not in content and "</h1>" in content:
                    content = content.replace("</h1>", f"</h1>\n    {intro_html}")
                    with open(path, "w", encoding="utf-8") as f:
                        f.write(content)
                    print(f"Enriched {path}")

if __name__ == "__main__":
    update_category_pages()

#!/usr/bin/env python3
"""Replace generic gallery block content with page-thematic Koh Phangan photos.
Uses tag-balance parsing to find the exact grid block inside .bs-blocks-wrap.
Idempotent: skips pages whose gallery already carries v=20261211kp3."""
import os, re

ROOT = "/Users/andromeda/.openclaw/workspace/broservice-site"
VER = "20261211kp3"

def P(stem, en, ru):
    return (stem, en, ru)

THEMES = {
    "ac-service-koh-phangan": [P("ac-service","Air conditioning service on Koh Phangan villa","Обслуживание кондиционеров на вилле Ко Панган"),P("property-rental","Villa interior with AC on Koh Phangan","Интерьер виллы с кондиционером на Ко Пангане"),P("thong-sala-loc","Thong Sala town Koh Phangan","Тонг Сала, Ко Панган"),P("srithanu-loc","Srithanu village Koh Phangan","Деревня Шритану, Ко Панган")],
    "bike-service-koh-phangan": [P("bike-service","Motorbike repair service Koh Phangan","Ремонт байков на Ко Пангане"),P("chaloklum-loc","Chaloklum fishing village Koh Phangan","Рыбацкая деревня Чалоклум, Ко Панган"),P("baan-tai-loc","Baan Tai beach road Koh Phangan","Дорога у пляжа Бантай, Ко Панган"),P("thong-sala-loc","Thong Sala streets Koh Phangan","Улицы Тонг Салы, Ко Панган")],
    "cleaning-koh-phangan": [P("cleaning","Professional villa cleaning Koh Phangan","Профессиональная уборка вилл на Ко Пангане"),P("property-rental","Clean rental villa Koh Phangan","Чистая арендная вилла на Ко Пангане"),P("srithanu-loc","Srithanu beach Koh Phangan","Пляж Шритану, Ко Панган"),P("haad-rin-loc","Haad Rin beach Koh Phangan","Пляж Хаад Рин, Ко Панган")],
    "electrician-koh-phangan": [P("electrician","Electrician service Koh Phangan","Электрик на Ко Пангане"),P("handyman","Handyman tools Koh Phangan","Инструменты мастера на Ко Пангане"),P("thong-sala-loc","Thong Sala Koh Phangan","Тонг Сала, Ко Панган"),P("chaloklum-loc","Chaloklum Koh Phangan","Чалоклум, Ко Панган")],
    "handyman-koh-phangan": [P("handyman","Handyman service Koh Phangan","Мастер на все руки на Ко Пангане"),P("electrician","Electrical work Koh Phangan","Электромонтаж на Ко Пангане"),P("plumber","Plumbing work Koh Phangan","Сантехника на Ко Пангане"),P("property-rental","Villa maintenance Koh Phangan","Обслуживание виллы на Ко Пангане")],
    "plumber-koh-phangan": [P("plumber","Plumber service Koh Phangan","Сантехник на Ко Пангане"),P("handyman","Home repair Koh Phangan","Домашний ремонт на Ко Пангане"),P("property-rental","Bathroom in Koh Phangan villa","Ванная в вилле на Ко Пангане"),P("baan-tai-loc","Baan Tai Koh Phangan","Бантай, Ко Панган")],
    "phone-tech-repair-koh-phangan": [P("phone-repair","Phone repair Koh Phangan","Ремонт телефонов на Ко Пангане"),P("thong-sala-loc","Thong Sala Koh Phangan","Тонг Сала, Ко Панган"),P("srithanu-loc","Srithanu Koh Phangan","Шритану, Ко Панган"),P("haad-rin-loc","Haad Rin Koh Phangan","Хаад Рин, Ко Панган")],
    "water-delivery-koh-phangan": [P("water-delivery","19L water bottle delivery Koh Phangan","Доставка воды 19 л на Ко Пангане"),P("property-rental","Villa water supply Koh Phangan","Водоснабжение виллы на Ко Пангане"),P("thong-sala-loc","Thong Sala pier Koh Phangan","Пирс Тонг Салы, Ко Панган"),P("chaloklum-loc","Chaloklum village Koh Phangan","Деревня Чалоклум, Ко Панган")],
    "flower-delivery-koh-phangan": [P("flower-delivery","Flower delivery Koh Phangan","Доставка цветов на Ко Пангане"),P("flower-delivery-tropical","Tropical flowers Koh Phangan","Тропические цветы Ко Пангана"),P("tropical-flowers-kp","Tropical flowers of Koh Phangan island","Тропические цветы острова Ко Панган"),P("flower-bouquet","Flower bouquet Koh Phangan","Букет цветов на Ко Пангане")],
    "property-rental-koh-phangan": [P("property-rental","Villa for rent Koh Phangan","Вилла в аренду на Ко Пангане"),P("thong-sala-loc","Thong Sala Koh Phangan","Тонг Сала, Ко Панган"),P("srithanu-loc","Srithanu Koh Phangan","Шритану, Ко Панган"),P("haad-rin-loc","Haad Rin Koh Phangan","Хаад Рин, Ко Панган")],
    "thong-sala-koh-phangan": [P("thong-sala-loc","Thong Sala town Koh Phangan","Город Тонг Сала, Ко Панган"),P("gallery/kp-ferry","Ferry pier Thong Sala Koh Phangan","Причал паромов Тонг Салы, Ко Панган"),P("gallery/kp-nightmarket","Thong Sala night market Koh Phangan","Ночной рынок Тонг Салы, Ко Панган"),P("gallery/kp-longtail","Longtail boats Thong Sala Koh Phangan","Длиннохвостые лодки в Тонг Сале, Ко Панган")],
    "haad-rin-koh-phangan": [P("haad-rin-loc","Haad Rin beach Koh Phangan","Пляж Хаад Рин, Ко Панган"),P("parties-loc","Full Moon Party Haad Rin Koh Phangan","Full Moon Party в Хаад Рине, Ко Панган"),P("venues/full-moon-party","Full Moon Party Koh Phangan","Full Moon Party на Ко Пангане"),P("gallery/kp-sunset","Sunset Haad Rin Koh Phangan","Закат в Хаад Рине, Ко Панган")],
    "srithanu-koh-phangan": [P("srithanu-loc","Srithanu beach Koh Phangan","Пляж Шритану, Ко Панган"),P("chaloklum-loc","Chaloklum Koh Phangan","Чалоклум, Ко Панган"),P("gallery/kp-sunset","Sunset beach Srithanu Koh Phangan","Закатный пляж Шритану, Ко Панган"),P("gallery/kp-palms","Palm trees Srithanu Koh Phangan","Пальмы Шритану, Ко Панган")],
    "chaloklum-koh-phangan": [P("chaloklum-loc","Chaloklum fishing village Koh Phangan","Рыбацкая деревня Чалоклум, Ко Панган"),P("gallery/kp-longtail","Fishing boats Chaloklum Koh Phangan","Рыбацкие лодки Чалоклума, Ко Панган"),P("gallery/kp-beach","Beach near Chaloklum Koh Phangan","Пляж у Чалоклума, Ко Панган"),P("srithanu-loc","Srithanu Koh Phangan","Шритану, Ко Панган")],
    "baan-tai-koh-phangan": [P("baan-tai-loc","Baan Tai beach Koh Phangan","Пляж Бантай, Ко Панган"),P("thong-sala-loc","Thong Sala Koh Phangan","Тонг Сала, Ко Панган"),P("gallery/kp-beach","Tropical beach Baan Tai Koh Phangan","Тропический пляж Бантай, Ко Панган"),P("gallery/kp-sunset","Sunset Baan Tai Koh Phangan","Закат в Бантае, Ко Панган")],
    "index": [P("gallery/kp-beach","Tropical beaches of Koh Phangan island","Тропические пляжи острова Ко Панган"),P("thong-sala-loc","Thong Sala town Koh Phangan","Город Тонг Сала, Ко Панган"),P("gallery/kp-sunset","Sunset over Koh Phangan","Закат над Ко Панганом"),P("gallery/kp-longtail","Longtail boats Koh Phangan","Длиннохвостые лодки Ко Пангана")],
    "about": [P("thong-sala-loc","Thong Sala Koh Phangan","Тонг Сала, Ко Панган"),P("chaloklum-loc","Chaloklum fishing village Koh Phangan","Рыбацкая деревня Чалоклум, Ко Панган"),P("srithanu-loc","Srithanu Koh Phangan","Шритану, Ко Панган"),P("haad-rin-loc","Haad Rin Koh Phangan","Хаад Рин, Ко Панган")],
    "contacts": [P("thong-sala-loc","Thong Sala pier Koh Phangan","Пирс Тонг Салы, Ко Панган"),P("srithanu-loc","Srithanu Koh Phangan","Шритану, Ко Панган"),P("chaloklum-loc","Chaloklum Koh Phangan","Чалоклум, Ко Панган"),P("baan-tai-loc","Baan Tai Koh Phangan","Бантай, Ко Панган")],
    "privacy": [P("thong-sala-loc","Thong Sala Koh Phangan","Тонг Сала, Ко Панган"),P("gallery/kp-palms","Palm coast Koh Phangan","Пальмовое побережье Ко Пангана"),P("gallery/kp-beach","Beach Koh Phangan","Пляж Ко Пангана"),P("srithanu-loc","Srithanu Koh Phangan","Шритану, Ко Панган")],
}
ROTATION = [
    [P("gallery/kp-waterfall","Jungle waterfall Koh Phangan","Джангровый водопад Ко Пангана"),P("gallery/kp-boat","Boat trip Koh Phangan","Морская прогулка на Ко Пангане"),P("gallery/kp-nightmarket","Night market Koh Phangan","Ночной рынок Ко Пангана"),P("gallery/kp-ferry","Ferry pier Koh Phangan","Причал паромов Ко Пангана")],
    [P("gallery/kp-palms","Palm trees Koh Phangan","Пальмы Ко Пангана"),P("gallery/kp-beach","Tropical beach Koh Phangan","Тропический пляж Ко Пангана"),P("gallery/kp-sunset","Sunset Koh Phangan","Закат на Ко Пангане"),P("gallery/kp-longtail","Longtail boats Koh Phangan","Лодки Ко Пангана")],
    [P("gallery/kp-boat","Crystal water boat Koh Phangan","Лодка на прозрачной воде Ко Пангана"),P("gallery/kp-waterfall","Waterfall jungle Koh Phangan","Водопад в джунглях Ко Пангана"),P("gallery/kp-ferry","Ferry to Koh Phangan","Паром на Ко Панган"),P("gallery/kp-palms","Island palms Koh Phangan","Островные пальмы Ко Пангана")],
]
LOCAL_ALIASES = {
    "remont-telefonov-i-tehniki-koh-phangan": "phone-tech-repair-koh-phangan",
    "dostavka-tsvetov-koh-phangan": "flower-delivery-koh-phangan",
    "som-mue-thu-koh-phangan": "phone-tech-repair-koh-phangan",
    "tikun-telefonim-koh-phangan": "phone-tech-repair-koh-phangan",
}

CARD = ('<div class="overflow-hidden rounded-2xl shadow-md group">'
        '<picture><source type="image/webp" srcset="{prefix}assets/images/{stem}.webp?v=' + VER + '">'
        '<img src="{prefix}assets/images/{stem}.jpg?v=' + VER + '" alt="{alt}" width="800" height="600" loading="lazy" decoding="async" '
        'class="w-full h-48 object-cover group-hover:scale-105 transition duration-300"></picture>'
        '<div class="p-3 bg-white dark:bg-slate-800 text-sm font-medium text-slate-700 dark:text-slate-200">{cap}</div></div>')

def prefix_for(rel_dir):
    if rel_dir in ("", "."):
        return ""
    depth = len([s for s in rel_dir.split("/") if s and s != "."])
    return "../" * depth

def alt_for(en, ru, lang):
    if lang == "ru": return ru
    if lang == "th": return en if "Koh Phangan" in en else en + " — เกาะพะงัน"
    if lang == "he": return en if "Koh Phangan" in en else en + ", קו פנגן"
    return en

def find_grid(html):
    """Return (start, end) of grid div content inside bs-blocks-wrap gallery (balance-aware)."""
    wrap = html.find("bs-blocks-wrap")
    if wrap < 0: return None
    grid_start = html.find('<div class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-4 gap-4">', wrap)
    if grid_start < 0: return None
    depth = 0
    i = grid_start
    for m in re.finditer(r"<div\b|</div>", html[grid_start:]):
        if m.group(0).startswith("</"):
            depth -= 1
            if depth == 0:
                return grid_start, grid_start + m.end()
        else:
            depth += 1
    return None

def main():
    changed, skipped, failed = [], [], []
    for dirpath, dirs, files in os.walk(ROOT):
        rel_dir = os.path.relpath(dirpath, ROOT)
        if rel_dir.split(os.sep)[0] in (".git", "tools", "research", "memory", "deploy"):
            dirs[:] = []
            continue
        for fn in files:
            if not fn.endswith(".html"):
                continue
            p = os.path.join(dirpath, fn)
            rel = os.path.relpath(p, ROOT)
            html = open(p, encoding="utf-8").read()
            if "bs-blocks-wrap" not in html or "gallery/kp-" not in html:
                continue
            if VER in html:
                skipped.append(rel); continue
            parts = rel.split("/")
            lang = parts[0] if parts[0] in ("ru", "th", "he") else "en"
            core = parts[1:] if lang != "en" else parts
            slug = "index" if fn == "index.html" and len(core) == 1 else core[0]
            slug = LOCAL_ALIASES.get(slug, slug)
            items = THEMES.get(slug) or ROTATION[sum(slug.encode()) % len(ROTATION)]
            prefix = prefix_for(os.path.dirname(rel))
            cards = "".join(CARD.format(prefix=prefix, stem=stem, alt=alt_for(en, ru, lang), cap=en) for stem, en, ru in items)
            loc = find_grid(html)
            if not loc:
                failed.append(rel); continue
            s, e = loc
            new_html = html[:s] + '<div class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-4 gap-4">' + cards + "</div>" + html[e:]
            if "gallery/kp-" in new_html and slug not in THEMES:
                pass  # rotation intentionally uses kp-* for unthemed pages
            open(p, "w", encoding="utf-8").write(new_html)
            changed.append(rel)
    print(f"changed: {len(changed)} skipped: {len(skipped)} failed: {len(failed)}")
    for f in failed: print("FAILED:", f)

if __name__ == "__main__":
    main()

import re

# All phangan.ru links from the menu request
links = [
    # Важное
    "https://phangan.ru/phanganexchange",
    "https://phangan.ru/bike",
    "https://phangan.ru/bike#arenda_bike",
    "https://phangan.ru/auto",
    "https://phangan.ru/auto#rentauto",
    "https://phangan.ru/house",
    "https://phangan.ru/realty",
    "https://phangan.ru/viza-ran-v-tailande-pomoshh-s-dokumentami",
    "https://phangan.ru/centerpoint",
    "https://phangan.ru/centerpoint#coworking",
    "https://phangan.ru/centerpoint#art",
    "https://phangan.ru/centerpoint#game",
    "https://phangan.ru/emergency",
    "https://phangan.ru/ferry",
    "https://phangan.ru/chat",
    "https://phangan.ru/money",
    "https://phangan.ru/mobile",
    "https://phangan.ru/visa",
    "https://phangan.ru/taxi",
    # Интересное
    "https://phangan.ru/party",
    "https://phangan.ru/party-schedule",
    "https://phangan.ru/places",
    "https://phangan.ru/beach",
    "https://phangan.ru/water",
    "https://phangan.ru/sport",
    "https://phangan.ru/massage",
    "https://phangan.ru/calendar",
    "https://phangan.ru/cameras",
    # Полезное
    "https://phangan.ru/cafe",
    "https://phangan.ru/service",
    "https://phangan.ru/shop",
    "https://phangan.ru/faq",
    "https://phangan.ru/kids",
    "https://phangan.ru/insurance",
    # Блог
    "https://phangan.ru/blog",
    "https://phangan.ru/blog/kak-sohranit-tehniku-ot-vlazhnosti",
    "https://phangan.ru/blog/slovar",
    # Информация
    "https://phangan.ru/whats-new",
    "https://phangan.ru/invest",
    "https://phangan.ru/donation",
    "https://phangan.ru/adv",
    "https://t.me/ru_phangan",
]

# Deduplicate while preserving order
seen = set()
unique_links = []
for l in links:
    if l not in seen:
        seen.add(l)
        unique_links.append(l)

# Group by category
groups = {
    'services_links': [
        "phangan.ru/phanganexchange",
        "phangan.ru/bike",
        "phangan.ru/bike#arenda_bike",
        "phangan.ru/auto",
        "phangan.ru/auto#rentauto",
        "phangan.ru/house",
        "phangan.ru/realty",
        "phangan.ru/viza-ran-v-tailande-pomoshh-s-dokumentami",
        "phangan.ru/centerpoint",
        "phangan.ru/centerpoint#coworking",
        "phangan.ru/centerpoint#art",
        "phangan.ru/centerpoint#game",
    ],
    'important_links': [
        "phangan.ru/emergency",
        "phangan.ru/ferry",
        "https://t.me/ru_phangan",
        "phangan.ru/money",
        "phangan.ru/mobile",
        "phangan.ru/visa",
        "phangan.ru/taxi",
    ],
    'interesting_links': [
        "phangan.ru/party",
        "phangan.ru/party-schedule",
        "phangan.ru/places",
        "phangan.ru/beach",
        "phangan.ru/water",
        "phangan.ru/sport",
        "phangan.ru/massage",
        "phangan.ru/calendar",
        "phangan.ru/cameras",
    ],
    'useful_links': [
        "phangan.ru/cafe",
        "phangan.ru/service",
        "phangan.ru/shop",
        "phangan.ru/faq",
        "phangan.ru/kids",
        "phangan.ru/insurance",
    ],
    'blog_links': [
        "https://phangan.ru/blog",
        "https://phangan.ru/blog/kak-sohranit-tehniku-ot-vlazhnosti",
        "https://phangan.ru/blog/slovar",
    ],
    'info_links': [
        "https://phangan.ru/whats-new",
        "https://phangan.ru/invest",
        "https://phangan.ru/donation",
        "https://phangan.ru/adv",
    ],
}

# Build an HTML list to insert into the info page main section
# We'll replace the current "Explore Categories" section with a full menu list
base = '/Users/andromeda/.openclaw/workspace/broservice-site'
info_page = f'{base}/info/index.html'

content = open(info_page, 'r', encoding='utf-8').read()

# Replace the "Explore Categories" block with a full phangan.ru menu
old_block = '''<h2>Explore Categories</h2>
    <ul>
        <li><a href="services/">🛠️ Services</a> — All service categories</li>
        <li><a href="important/">⚠️ Important</a> — Visas, transport, emergency info</li>
        <li><a href="interesting/">🏝️ Interesting</a> — Beaches, viewpoints, nightlife</li>
        <li><a href="useful/">💡 Useful</a> — Practical tips, currency, SIM cards</li>
        <li><a href="blog/">📝 Blog</a> — Articles and stories about Koh Phangan</li>
    </ul>'''

new_block = '''<h2>phangan.ru Menu</h2>
    <p>Links from the source site phangan.ru:</p>
    <h3>Services</h3>
    <ul>
        <li><a href="https://phangan.ru/phanganexchange">Обмен валюты</a></li>
        <li><a href="https://phangan.ru/bike">Аренда байка</a></li>
        <li><a href="https://phangan.ru/bike#arenda_bike">Аренда байка</a></li>
        <li><a href="https://phangan.ru/auto">Аренда авто</a></li>
        <li><a href="https://phangan.ru/auto#rentauto">Аренда авто</a></li>
        <li><a href="https://phangan.ru/house">Аренда жилья</a></li>
        <li><a href="https://phangan.ru/realty">Недвижимость</a></li>
        <li><a href="https://phangan.ru/viza-ran-v-tailande-pomoshh-s-dokumentami">Помощь с документами для визы</a></li>
        <li><a href="https://phangan.ru/centerpoint">Коворкинг</a></li>
        <li><a href="https://phangan.ru/centerpoint#art">Арт центр</a></li>
        <li><a href="https://phangan.ru/centerpoint#game">Игровая зона</a></li>
    </ul>
    <h3>Important</h3>
    <ul>
        <li><a href="https://phangan.ru/emergency">Экстренная помощь</a></li>
        <li><a href="https://phangan.ru/ferry">Паромы</a></li>
        <li><a href="https://phangan.ru/chat">Telegram чаты</a></li>
        <li><a href="https://phangan.ru/money">Деньги и обмен валют</a></li>
        <li><a href="https://phangan.ru/mobile">SIM-карты</a></li>
        <li><a href="https://phangan.ru/visa">Визы</a></li>
        <li><a href="https://phangan.ru/taxi">Такси</a></li>
        <li><a href="https://t.me/ru_phangan">t.me/ru_phangan</a></li>
    </ul>
    <h3>Interesting</h3>
    <ul>
        <li><a href="https://phangan.ru/party">Тусовки и пати</a></li>
        <li><a href="https://phangan.ru/party-schedule">Расписание вечеринок</a></li>
        <li><a href="https://phangan.ru/places">Интересные места</a></li>
        <li><a href="https://phangan.ru/beach">Пляжи Пангана</a></li>
        <li><a href="https://phangan.ru/water">Водные развлечения</a></li>
        <li><a href="https://phangan.ru/sport">Спорт и игры</a></li>
        <li><a href="https://phangan.ru/massage">Массаж, сауны и SPA</a></li>
        <li><a href="https://phangan.ru/calendar">Календарь событий</a></li>
        <li><a href="https://phangan.ru/cameras">Онлайн-камеры (не работают, скоро вернём)</a></li>
    </ul>
    <h3>Useful</h3>
    <ul>
        <li><a href="https://phangan.ru/cafe">Кафе</a></li>
        <li><a href="https://phangan.ru/service">Услуги</a></li>
        <li><a href="https://phangan.ru/shop">Магазины</a></li>
        <li><a href="https://phangan.ru/faq">Прочие вопросы</a></li>
        <li><a href="https://phangan.ru/kids">Детский раздел</a></li>
        <li><a href="https://phangan.ru/insurance">Медицинская страховка</a></li>
    </ul>
    <h3>Blog</h3>
    <ul>
        <li><a href="https://phangan.ru/blog">Все статьи</a></li>
        <li><a href="https://phangan.ru/blog/kak-sohranit-tehniku-ot-vlazhnosti">Как сохранить технику</a></li>
        <li><a href="https://phangan.ru/blog/slovar">Панганский словарь</a></li>
    </ul>
    <h3>Information</h3>
    <ul>
        <li><a href="https://phangan.ru/whats-new">Новости проекта</a></li>
        <li><a href="https://phangan.ru/invest">Инвестиции в проекты на Пангане</a></li>
        <li><a href="https://phangan.ru/donation">Поддержать проект</a></li>
        <li><a href="https://phangan.ru/adv">Реклама</a></li>
    </ul>'''

if old_block in content:
    content = content.replace(old_block, new_block)
else:
    print('WARNING: old block not found')

open(info_page, 'w', encoding='utf-8').write(content)
print('Updated info/index.html with phangan.ru menu links')

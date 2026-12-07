import re

template = open('info/services/index.html', 'r', encoding='utf-8').read()

category_data = {
    'important': {
        'title': 'Important',
        'intro': 'Essential info for Koh Phangan visitors: transport, visas, emergency contacts, currency exchange, SIM cards, and practical tips.',
        'items': ['Visas and border entry', 'Currency exchange', 'SIM cards and telecom', 'Emergency contacts', 'Transport options', 'Practical tips']
    },
    'interesting': {
        'title': 'Interesting',
        'intro': 'Discover Koh Phangan: beaches, viewpoints, cafes, nightlife, parties, activities from phangan.ru.',
        'items': ['Full Moon Party', 'Secret viewpoints', 'Best beaches', 'Cafes and nightlife', 'Activities', 'Water sports']
    },
    'useful': {
        'title': 'Useful',
        'intro': 'Useful tips: where to exchange currency, buy SIM cards, find doctors, repair shops, and other practical info on Koh Phangan.',
        'items': ['Currency exchange', 'SIM cards', 'Doctors', 'Repair shops', 'Shopping', 'Practical tips']
    },
    'blog': {
        'title': 'Blog',
        'intro': 'Articles and stories about Koh Phangan: lifestyle, tips, guides and the latest updates from phangan.ru.',
        'items': ['Lifestyle', 'Tips', 'Guides', 'Latest updates', 'Stories', 'Local news']
    }
}

for cat, data in category_data.items():
    new_content = template.replace(
        '<title>Services — Koh Phangan</title>',
        f'<title>{data["title"]} — Koh Phangan</title>'
    )
    new_content = new_content.replace(
        'Services offered by BroService.in.th on Koh Phangan: water delivery, cleaning, plumber, AC service, electrician, bike service, handyman, property rental, phone &amp; tech repair, flower delivery.',
        data['intro']
    )
    new_content = re.sub(r'<h1>Services</h1>', f'<h1>{data["title"]}</h1>', new_content)
    
    start = new_content.find('<div class="services-grid">')
    end = new_content.find('</div>', start)
    if start >= 0 and end >= 0:
        items = '\n'.join([f'        <li>{item}</li>' for item in data['items']])
        new_content = new_content[:start] + '<ul>' + items + '</ul>' + new_content[end:]
    
    new_content = new_content.replace(
        '<div class="container"><a href="../../">Services</a> <span>›</span> <span>Services</span></div>',
        f'<div class="container"><a href="../">Info</a> <span>›</span> <span>{data["title"]}</span></div>'
    )
    new_content = new_content.replace(
        'https://broservice.in.th/info/services/',
        f'https://broservice.in.th/info/{cat}/'
    )
    new_content = new_content.replace(
        'href="https://broservice.in.th/info/services/"',
        f'href="https://broservice.in.th/info/{cat}/"'
    )
    new_content = new_content.replace(
        'https://broservice.in.th/ru/info/services/',
        f'https://broservice.in.th/ru/info/{cat}/'
    )
    new_content = new_content.replace(
        'https://broservice.in.th/th/info/services/',
        f'https://broservice.in.th/th/info/{cat}/'
    )
    new_content = new_content.replace(
        'https://broservice.in.th/he/info/services/',
        f'https://broservice.in.th/he/info/{cat}/'
    )
    new_content = new_content.replace('href="../../ru/info/services/"', f'href="../../ru/info/{cat}/"')
    new_content = new_content.replace('href="../../th/info/services/"', f'href="../../th/info/{cat}/"')
    new_content = new_content.replace('href="../../he/info/services/"', f'href="../../he/info/{cat}/"')
    new_content = new_content.replace('href="../../ru/info/services/">RU', f'href="../../ru/info/{cat}/">RU')
    new_content = new_content.replace('href="../../th/info/services/">TH', f'href="../../th/info/{cat}/">TH')
    new_content = new_content.replace('href="../../he/info/services/">HE', f'href="../../he/info/{cat}/">HE')
    new_content = new_content.replace('href="../../ru/info/services/" style', f'href="../../ru/info/{cat}/" style')
    new_content = new_content.replace('href="../../th/info/services/" style', f'href="../../th/info/{cat}/" style')
    new_content = new_content.replace('href="../../he/info/services/" style', f'href="../../he/info/{cat}/" style')
    
    target = f'info/{cat}/index.html'
    with open(target, 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    print(f'Created: {target}')

print('All category pages updated')

import re

# Read TH services template
template_th = open('th/info/services/index.html', 'r', encoding='utf-8').read()

category_data = {
    'important': {
        'title': 'สำคัญ',
        'intro': 'ข้อมูลสำคัญสำหรับผู้เยือน Koh Phangan: การเดินทาง วีซา ติดต่อฉุกเฉิน แลกเงิน ซื้อซิมการ์ด และคำแนะนำที่เป็นประโยชน์',
        'items': ['วีซาและการเข้าเมือง', 'แลกเงิน', 'ซิมการ์ดและสื่อสาร', 'ติดต่อฉุกเฉิน', 'การเดินทาง', 'คำแนะนำเชิงปฏิบัติ']
    },
    'interesting': {
        'title': 'น่าสนใจ',
        'intro': 'ค้นพบ Koh Phangan: ชายหาด จุดชมวิว คาเฟ่ ชีวิตกลางคืน ปาร์ตี้ กิจกรรมจาก phangan.ru.',
        'items': ['Full Moon Party', 'จุดชมวิวลับ', 'ชายหาดดี ๆ', 'คาเฟ่และชีวิตกลางคืน', 'กิจกรรม', 'กีฬาทะเล']
    },
    'useful': {
        'title': 'ใช้ได้',
        'intro': 'เคล็ดลับที่มีประโยชน์: แลกเงิน ซื้อซิมการ์ด หาหมอ ร้านซ่อม และข้อมูลเชิงปฏิบัติอื่น ๆ บน Koh Phangan.',
        'items': ['แลกเงิน', 'ซิมการ์ด', 'หาหมอ', 'ร้านซ่อม', 'ช้อปปิ้ง', 'คำแนะนำ']
    },
    'blog': {
        'title': 'บล็อก',
        'intro': 'บทความและเรื่องราวเกี่ยวกับ Koh Phangan: ไลฟ์สไตล์ เคล็ดลับ คู่มือ และอัปเดตล่าสุดจาก phangan.ru.',
        'items': ['ไลฟ์สไตล์', 'เคล็ดลับ', 'คู่มือ', 'อัปเดตล่าสุด', 'เรื่องราว', 'ข่าสุดอื่น']
    }
}

for cat, data in category_data.items():
    new_content = template_th.replace(
        '<title>บริการ — Koh Phangan</title>',
        f'<title>{data["title"]} — Koh Phangan</title>'
    )
    new_content = new_content.replace(
        'บริการที่ BroService.in.th ให้บริการบ Koh Phangan เรามีบริการดูแลบ้านและทรัพย์สิน island-wide.',
        data['intro']
    )
    new_content = re.sub(r'<h1>บริการ</h1>', f'<h1>{data["title"]}</h1>', new_content)
    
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
        'https://broservice.in.th/th/info/services/',
        f'https://broservice.in.th/th/info/{cat}/'
    )
    new_content = new_content.replace(
        'https://broservice.in.th/info/services/',
        f'https://broservice.in.th/info/{cat}/'
    )
    new_content = new_content.replace(
        'https://broservice.in.th/ru/info/services/',
        f'https://broservice.in.th/ru/info/{cat}/'
    )
    new_content = new_content.replace(
        'https://broservice.in.th/he/info/services/',
        f'https://broservice.in.th/he/info/{cat}/'
    )
    new_content = new_content.replace('href="../../ru/info/services/"', f'href="../../ru/info/{cat}/"')
    new_content = new_content.replace('href="../../th/info/services/"', f'href="../../th/info/{cat}/"')
    new_content = new_content.replace('href="../../he/info/services/"', f'href="../../he/info/{cat}/"')
    
    target = f'th/info/{cat}/index.html'
    with open(target, 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    print(f'Created: {target}')

print('TH category pages updated')
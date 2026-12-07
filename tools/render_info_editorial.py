#!/usr/bin/env python3
"""Render the two first localized editorial drafts using existing site chrome.

Backs up overwritten generated files in a temporary folder. The articles are
noindex drafts and must be reviewed and authorized before publication.
"""
from pathlib import Path
from urllib.parse import urljoin, urlsplit
from html import escape
import re, tempfile, shutil

ROOT = Path(__file__).resolve().parent.parent
DOMAIN = 'https://broservice.in.th'
DATA = {
 'save-equipment': {
  'en': ('Protecting electronics in tropical humidity', 'Moisture can affect electronics even when they are not exposed to rain. Start with ventilation, dry storage and regular checks.', [('Store equipment dry', 'Choose a sealed storage box for devices you are not using. Add an appropriate desiccant and replace or recharge it according to its instructions. Keep cables dry and do not pack damp items inside.'), ('During use and transport', 'Avoid leaving a laptop in a hot, humid vehicle. Keep it away from pools and rain. Let devices adjust to room temperature before opening a sealed container to reduce condensation.'), ('If equipment gets wet', 'Disconnect power and do not switch it on. If you are unsure about safe handling, contact a qualified repair professional. Back up important data regularly.')]),
  'ru': ('Как защитить технику от влажности', 'В тропическом климате влага может повредить электронику даже без дождя. Помогают проветривание, сухое хранение и регулярный осмотр.', [('Сухое хранение', 'Неиспользуемую технику можно хранить в герметичном контейнере с подходящим влагопоглотителем. Меняйте или восстанавливайте его по инструкции и не кладите внутрь влажные вещи.'), ('Использование и перевозка', 'Не оставляйте ноутбук в жаркой влажной машине и держите его подальше от дождя и бассейна. После переноса дайте контейнеру согреться до комнатной температуры перед открытием, чтобы уменьшить конденсат.'), ('Если техника намокла', 'Отключите питание и не включайте устройство. Если не уверены в безопасных действиях, обратитесь к специалисту по ремонту. Регулярно сохраняйте резервные копии данных.')]),
  'th': ('วิธีปกป้องอุปกรณ์จากความชื้น', 'ในภูมิอากาศเขตร้อน ความชื้นอาจกระทบอุปกรณ์ได้แม้ไม่โดนฝน การระบายอากาศ การเก็บให้แห้ง และการตรวจสภาพช่วยลดความเสี่ยง', [('เก็บในที่แห้ง', 'เก็บอุปกรณ์ที่ไม่ได้ใช้ในกล่องปิดสนิทพร้อมสารดูดความชื้นที่เหมาะสม เปลี่ยนหรือนำกลับมาใช้ตามคำแนะนำ และอย่าใส่ของเปียกลงไป'), ('ระหว่างใช้งานและเดินทาง', 'อย่าทิ้งแล็ปท็อปไว้ในรถที่ร้อนและชื้น วางให้ห่างจากฝนและสระว่ายน้ำ หลังเคลื่อนย้ายควรปล่อยให้กล่องมีอุณหภูมิใกล้เคียงห้องก่อนเปิดเพื่อลดการควบแน่น'), ('หากอุปกรณ์เปียก', 'ถอดแหล่งจ่ายไฟและอย่าเปิดเครื่อง หากไม่แน่ใจว่าควรทำอย่างไรอย่างปลอดภัย ให้ปรึกษาช่างซ่อม สำรองข้อมูลสำคัญเป็นประจำ')]),
  'he': ('איך להגן על מכשירים מלחות טרופית', 'באקלים טרופי לחות עלולה לפגוע באלקטרוניקה גם בלי גשם. אוורור, אחסון יבש ובדיקה תקופתית יכולים לצמצם את הסיכון.', [('אחסון יבש', 'אפשר לשמור מכשירים שאינם בשימוש בקופסה אטומה עם סופח לחות מתאים. יש להחליף או לחדש אותו לפי ההוראות ולא להכניס חפצים רטובים.'), ('בזמן שימוש ונסיעה', 'אין להשאיר מחשב ברכב חם ולח. הרחיקו מכשירים מגשם ומבריכות. לאחר מעבר בין טמפרטורות, הניחו לקופסה להגיע לטמפרטורת החדר לפני פתיחתה כדי לצמצם עיבוי.'), ('אם המכשיר נרטב', 'נתקו את מקור החשמל ואל תפעילו את המכשיר. אם אינכם בטוחים כיצד לטפל בו בבטחה, פנו לטכנאי מוסמך. גבו מידע חשוב באופן קבוע.')])},
 'pangan-dictionary': {
  'en': ('Koh Phangan glossary', 'Island conversations combine place names, Thai words and community expressions. This short glossary helps newcomers orient themselves.', [('Getting around', 'Koh means island, and haad means beach. Songthaew refers to a shared pickup-style taxi; ask about the destination and fare before boarding.'), ('Community language', 'People may talk about being “in the flow” or “in transformation” when discussing wellbeing and personal experiences. The meaning depends on the speaker and context.'), ('Using the glossary', 'Thai spelling varies in transliteration. Check locations on a map and ask respectfully if you are unsure what a phrase means.')]),
  'ru': ('Панганский словарь', 'На острове в разговоре встречаются тайские слова, названия мест и выражения местного сообщества. Этот небольшой словарь поможет сориентироваться.', [('Передвижение', 'Ко означает «остров», хаад — «пляж». Сонгтео — общий транспорт на базе пикапа; перед поездкой уточните маршрут и стоимость.'), ('Язык сообщества', 'В разговорах о самочувствии и личном опыте можно услышать выражения «быть в потоке» или «идёт трансформация». Смысл зависит от человека и контекста.'), ('Как пользоваться словарём', 'Тайские слова записывают латиницей по-разному. Сверяйте названия мест на карте и уточняйте смысл выражения, если он непонятен.')]),
  'th': ('ศัพท์น่ารู้บนเกาะพะงัน', 'บทสนทนาบนเกาะมีทั้งชื่อสถานที่ คำภาษาไทย และสำนวนของชุมชน คู่มือสั้น ๆ นี้ช่วยให้ผู้มาใหม่ทำความเข้าใจได้ง่ายขึ้น', [('การเดินทาง', 'เกาะหมายถึงพื้นที่ดินกลางน้ำ ส่วนหาดหมายถึงชายหาด รถสองแถวเป็นรถรับส่งที่ผู้โดยสารอาจใช้ร่วมกัน ควรถามเส้นทางและราคาก่อนขึ้นรถ'), ('ภาษาของชุมชน', 'ในการพูดถึงสุขภาวะหรือประสบการณ์ส่วนตัว บางคนอาจใช้คำว่า “อยู่ในโฟลว์” หรือ “การเปลี่ยนแปลงภายใน” ความหมายขึ้นอยู่กับผู้พูดและบริบท'), ('การใช้คำศัพท์', 'ชื่อภาษาไทยอาจถอดเป็นอักษรละตินได้หลายแบบ ตรวจสอบชื่อสถานที่บนแผนที่ และถามอย่างสุภาพเมื่อไม่เข้าใจความหมาย')]),
  'he': ('מילון קו פנגאן', 'בשיחות באי משתמשים בשמות מקומות, במילים תאיות ובביטויים של הקהילה. המילון הקצר הזה עוזר להתמצא.', [('להתמצא באי', 'קו פירושו אי, והאד פירושו חוף. סונגטאו הוא רכב הסעה משותף בסגנון טנדר; כדאי לברר יעד ומחיר לפני העלייה.'), ('שפת הקהילה', 'בשיחות על רווחה וחוויות אישיות אפשר לשמוע ביטויים כמו ״להיות בזרימה״ או ״לעבור שינוי״. המשמעות תלויה בדובר ובהקשר.'), ('שימוש במילון', 'למילים תאיות יש לעיתים כמה צורות תעתיק. בדקו שמות מקומות במפה ושאלו בנימוס כשמשמעות הביטוי אינה ברורה.')])}}
UI = {'en': ('Info','Blog','All guides','Koh Phangan','Guide'), 'ru': ('Инфо','Блог','Все материалы','Ко Панган','Статья'), 'th': ('ข้อมูล','บล็อก','บทความทั้งหมด','เกาะพะงัน','บทความ'), 'he': ('מידע','בלוג','כל המאמרים','קו פנגאן','מדריך')}
C = {'en':'contacts/index.html','ru':'ru/contacts/index.html','th':'th/contacts/index.html','he':'he/contacts/index.html'}
backup = Path(tempfile.mkdtemp(prefix='broservice-editorial-'))

def normalize(fragment, base):
    # Resolve the existing site's relative navigation and asset URLs against its original page.
    def local(url):
        absolute = urljoin(base, url)
        if urlsplit(absolute).netloc == 'broservice.in.th':
            return absolute.removeprefix(DOMAIN)
        return absolute
    fragment = re.sub(r'\b(href|src)="([^"#]+)"', lambda m: m[1]+'="'+local(m[2])+'"', fragment)
    return re.sub(r"window\.location='([^']+)'", lambda m: "window.location='"+local(m[1])+"'",fragment)

def render(slug, lang):
    title, intro, sections = DATA[slug][lang]; esc=escape; info,blog,allg,place,guide=UI[lang]
    prefix = '' if lang=='en' else '/'+lang
    address = DOMAIN+prefix+'/info/'+slug+'/'
    alt = ''.join(f'<link rel="alternate" hreflang="{l}" href="{DOMAIN}{"" if l=="en" else "/"+l}/info/{slug}/">\n' for l in UI)
    shell = (ROOT / C[lang]).read_text(encoding='utf-8')
    base = DOMAIN+'/'+C[lang].removesuffix('index.html')
    header = normalize(re.search(r'<header\b.*?</header>',shell,re.S).group(),base)
    footer = normalize(re.search(r'<footer\b.*?</body>',shell,re.S).group().removesuffix('</body>'),base)
    langs = ''.join(f'<a href="{"" if l=="en" else "/"+l}/info/{slug}/" hreflang="{l}"{" aria-current=\"page\"" if l==lang else ""}>{l.upper()}</a> ' for l in UI)
    header = re.sub(r'<div class="drawer-lang"[^>]*>.*?</div>',f'<div class="drawer-lang">{langs}</div>',header,count=1,flags=re.S)
    header = re.sub(r'<div class="lang-switch"[^>]*>.*?</div>',f'<div class="lang-switch" style="text-align:center">{langs}</div>',header,count=1,flags=re.S)
    css='tpl-72fb22a3.css' if lang=='en' else 'tpl-a22716e6.css' if lang=='he' else 'tpl-e07386c3.css'
    articles=''.join(f'<section><h2>{esc(h)}</h2><p>{esc(p)}</p></section>' for h,p in sections)
    return f'''<!DOCTYPE html>
<html lang="{lang}"{' dir="rtl"' if lang=='he' else ''}>
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} — {esc(place)}</title>
<meta name="description" content="{esc(intro,quote=True)}"><meta name="robots" content="noindex,follow">
<link rel="canonical" href="{address}">{alt}
<meta property="og:title" content="{esc(title,quote=True)}"><meta property="og:description" content="{esc(intro,quote=True)}"><meta property="og:url" content="{address}"><meta property="og:type" content="article">
<link rel="stylesheet" href="/assets/fonts/fonts.css"><link rel="stylesheet" href="/assets/css/{css}"><link rel="stylesheet" href="/assets/css/common.css">
<style>.editorial-guide{{max-width:780px;width:calc(100% - 2rem);box-sizing:border-box;margin:2rem auto 4rem;line-height:1.7;overflow-wrap:break-word}}.editorial-guide h1{{line-height:1.2}}.editorial-guide section{{margin-block:2rem}}.editorial-guide .editorial-trail{{display:block;font-size:.9rem;margin-bottom:1.5rem}}.editorial-guide a:focus-visible{{outline:3px solid #ea8900;outline-offset:3px}}</style>
</head><body><a class="skip-link" href="#content">{esc(info)}</a>{header}
<main id="content" class="container editorial-guide"><nav class="editorial-trail" aria-label="{esc(info)}"><a href="{prefix}/info/">{esc(info)}</a> › <a href="{prefix}/info/blog/">{esc(blog)}</a> › {esc(title)}</nav><article><h1>{esc(title)}</h1><p>{esc(intro)}</p>{articles}</article><p><a href="{prefix}/info/blog/">← {esc(allg)}</a></p></main>{footer}</body></html>'''

for slug in DATA:
 for lang in UI:
    p=ROOT / ('' if lang=='en' else lang) / 'info' / slug / 'index.html'
    if p.exists():
        target=backup / p.relative_to(ROOT); target.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(p,target)
    p.parent.mkdir(parents=True, exist_ok=True); p.write_text(render(slug,lang),encoding='utf-8')
print('Rendered 8 localized editorial drafts. Previous files backed up:', backup)

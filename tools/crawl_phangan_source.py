#!/usr/bin/env python3
"""BroService research crawler for Appendix A (phangan.ru source inventory).

Scope rules are explicit and deliberately bounded: start from /service menu
items and the URLs listed in the task, then recursively follow only relevant
internal links (same host) mentioning service/topic keywords or linked from
'Читайте также'/related blocks. Every visited page is saved as raw HTML plus
a JSON record with title/headings/text/images/links/tables/dates.
"""
import json, re, sys, time
from pathlib import Path
from urllib.parse import urljoin, urlparse, urldefrag
import requests
from bs4 import BeautifulSoup

BASE = 'https://phangan.ru'
OUT = Path(__file__).resolve().parents[1] / 'research' / 'source'
RAW = OUT / 'raw'
PAGES = OUT / 'pages'
RAW.mkdir(parents=True, exist_ok=True)
PAGES.mkdir(parents=True, exist_ok=True)

SEEDS = [
    ('menu', 'Обмен валюты', '/phanganexchange'),
    ('menu', 'Аренда байка', '/bike#arenda_bike'),
    ('menu', 'Аренда авто', '/auto#rentauto'),
    ('menu', 'Аренда жилья', '/house'),
    ('menu', 'Недвижимость', '/realty'),
    ('menu', 'Помощь с документами для визы', '/viza-ran-v-tailande-pomoshh-s-dokumentami'),
    ('menu', 'Коворкинг', '/centerpoint#coworking'),
    ('menu', 'Аренда студий', '/studiorental'),
    ('menu', 'Арт центр', '/centerpoint#art'),
    ('menu', 'Игровая зона', '/centerpoint#game'),
    ('task-list', 'Аренда байка — вторая страница', '/bike-2'),
    ('task-list', 'Дополнительный адрес коворкинга', 'https://secret-place.info'),
    ('task-list', 'Какой выбрать байк', '/blog/bike-types'),
    ('task-list', 'Реальные правила на тайских дорогах', '/blog/realnie-pravila-na-tayskih-dorogah'),
    ('task-list', 'Как купить байк в Таиланде', '/blog/kak-kupit-bike'),
    ('task-list', 'Районы Пангана: где жить', '/rayony-pangana'),
    ('task-list', 'Такси на Пангане', '/taxi'),
]
KEYWORDS = [
    'bike', 'auto', 'taxi', 'house', 'realty', 'exchange', 'viza', 'visa',
    'centerpoint', 'coworking', 'studio', 'art', 'game', 'rayon', 'phanganexchange',
    'arenda', 'nedvizhimost', 'transport', 'service',
]
EXCLUDE_WORDS = ['/tag/', '/author/', 'wp-login', '/cart', '/checkout', '/account']
MAX_PAGES = 80

session = requests.Session()
session.headers.update({'User-Agent': 'Mozilla/5.0 BroService research crawler (inventory only)'})

def norm(url):
    try:
        u = urljoin(BASE, url.strip())
    except Exception:
        return url.strip()
    u, _frag = urldefrag(u)
    p = urlparse(u)
    path = re.sub('/+$', '', p.path) or '/'
    return f"{p.scheme}://{p.netloc}{path}"

def slugify(url):
    p = urlparse(url)
    s = (p.netloc + p.path).strip('/').replace('/', '__') or 'root'
    s = re.sub(r'[^A-Za-z0-9._-]+', '_', s)
    return s[:160]

def is_relevant(url, anchor_text='', context_text=''):
    p = urlparse(url)
    if p.netloc not in ('phangan.ru', 'www.phangan.ru'):
        return False
    low = (url + ' ' + anchor_text + ' ' + context_text).lower()
    if any(x in low for x in EXCLUDE_WORDS):
        return False
    if any(k in low for k in KEYWORDS):
        return True
    # pagination of an already collected service page
    if re.search(r'/page/\d+', url):
        return True
    return False

def extract(url, r):
    html = r.text
    raw_path = RAW / (slugify(url) + '.html')
    raw_path.write_text(html, encoding='utf-8', errors='ignore')
    soup = BeautifulSoup(html, 'lxml')
    title = soup.title.get_text(' ', strip=True) if soup.title else ''
    headings = []
    for h in soup.find_all(re.compile(r'^h[1-6]$')):
        headings.append({'level': int(h.name[1]), 'text': h.get_text(' ', strip=True)})
    # main text: largest content-ish container fallback to body
    main = soup.find('main') or soup.find('article') or soup.body or soup
    text = re.sub(r'\s+', ' ', main.get_text(' ', strip=False)).strip() if main else ''
    text = re.sub(r'\n\s*\n+', '\n\n', text)
    images = []
    for img in soup.find_all('img'):
        src = img.get('src') or img.get('data-src')
        if src:
            try:
                images.append({'src': urljoin(url, src), 'alt': img.get('alt',''), 'title': img.get('title','')})
            except Exception:
                images.append({'src': src, 'alt': img.get('alt',''), 'title': img.get('title',''), 'broken_url': True})
    links = []
    for a in soup.find_all('a', href=True):
        try:
            links.append({'text': a.get_text(' ', strip=True), 'href': urljoin(url, a['href'])})
        except Exception:
            links.append({'text': a.get_text(' ', strip=True), 'href': a['href'], 'broken_url': True})
    tables = []
    for t in soup.find_all('table'):
        rows = []
        for tr in t.find_all('tr'):
            rows.append([c.get_text(' ', strip=True) for c in tr.find_all(['th','td'])])
        if rows:
            tables.append(rows)
    lists = []
    for lst in soup.find_all(['ul','ol']):
        items = [li.get_text(' ', strip=True) for li in lst.find_all('li', recursive=False)]
        items = [x for x in items if x]
        if items:
            lists.append(items)
    dates = sorted(set(re.findall(r'\b\d{1,2}[.^]\d{1,2}[.^]\d{2,4}\b|\b\d{4}-\d{2}-\d{2}\b', text + ' ' + html)))
    rec = {
        'url': url,
        'final_url': r.url,
        'status': r.status_code,
        'title': title,
        'headings': headings,
        'text': text,
        'word_count': len(text.split()),
        'images': images,
        'links': links,
        'tables': tables,
        'lists': lists,
        'dates': dates[:20],
        'raw_file': str(raw_path.relative_to(OUT)),
        'content_type': r.headers.get('Content-Type',''),
    }
    page_path = PAGES / (slugify(url) + '.json')
    page_path.write_text(json.dumps(rec, ensure_ascii=False, indent=2), encoding='utf-8')
    rec['page_file'] = str(page_path.relative_to(OUT))
    return rec

queue = []
seen = {}
menu_links = []
for kind, label, href in SEEDS:
    u = norm(urljoin(BASE, href)) if not href.startswith('http') else norm(href)
    if kind == 'menu':
        menu_links.append({'label': label, 'href': href, 'normalized': u})
    queue.append((u, label, kind))
seen_urls = set()
records = []
errors = []
discovered = []
idx = 0
while queue and len(records) < MAX_PAGES:
    url, label, kind = queue.pop(0)
    base = norm(url)
    if base in seen_urls:
        continue
    seen_urls.add(base)
    idx += 1
    try:
        r = session.get(base, timeout=30, allow_redirects=True)
    except Exception as e:
        errors.append({'url': base, 'label': label, 'kind': kind, 'error': repr(e)})
        print(f'ERROR {base}: {e}')
        continue
    print(f'[{idx}] {r.status_code} {base} <- {label} ({kind})')
    if r.status_code >= 400 or 'text/html' not in r.headers.get('Content-Type',''):
        errors.append({'url': base, 'final_url': r.url, 'label': label, 'kind': kind, 'status': r.status_code})
        # still save a minimal record for inventory completeness if HTML-ish
        if 'text/html' not in r.headers.get('Content-Type',''):
            continue
    rec = extract(base, r)
    rec['seed_label'] = label
    rec['seed_kind'] = kind
    records.append(rec)
    # discover relevant internal links
    for link in rec['links']:
        href = link['href']
        try:
            p = urlparse(href)
        except Exception:
            continue
        if p.netloc not in ('phangan.ru','www.phangan.ru'):
            continue
        ctx = ''
        # related blocks: anchor ancestors text
        if is_relevant(href, link['text'], ctx):
            try:
                nu = norm(href)
            except Exception:
                continue
            discovered.append({'from': base, 'text': link['text'], 'href': href, 'normalized': nu})
            if nu not in seen_urls and all(nu != q[0] for q in queue):
                queue.append((nu, link['text'][:80], 'discovered'))
    time.sleep(0.35)

manifest = {
    'base': BASE,
    'start_url': BASE + '/service',
    'menu_links': menu_links,
    'seeds': [{'kind':k,'label':l,'href':h} for k,l,h in SEEDS],
    'records': [{k:r[k] for k in ['url','final_url','status','title','word_count','seed_label','seed_kind','raw_file','page_file']} for r in records],
    'errors': errors,
    'discovered_relevant_links': discovered,
    'unique_pages_seen': len(seen_urls),
    'saved_pages': len(records),
    'queued_remaining': [q[0] for q in queue],
}
(OUT / 'crawl_manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')
print(f"DONE saved={len(records)} errors={len(errors)} discovered={len(discovered)} remaining_queue={len(queue)}")

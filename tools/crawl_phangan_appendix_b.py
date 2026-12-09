#!/usr/bin/env python3
"""Appendix B crawler: full phangan.ru main menu (32) + services (11) + recursive relevant internal pages.

Reuses the Appendix A manifest: already saved URLs are not refetched unless missing.
Outputs updated research/source/crawl_manifest_b.json plus per-page JSON/raw files.
"""
import json, re, time
from pathlib import Path
from urllib.parse import urljoin, urlparse, urldefrag
import requests
from bs4 import BeautifulSoup

BASE='https://phangan.ru'
ROOT=Path(__file__).resolve().parents[1]/'research'/'source'
RAW=ROOT/'raw'; PAGES=ROOT/'pages'
RAW.mkdir(parents=True,exist_ok=True); PAGES.mkdir(parents=True,exist_ok=True)
OLD=ROOT/'crawl_manifest.json'

MAIN_MENU=[
 ('ВАЖНОЕ','Экстренная помощь','/emergency'),('ВАЖНОЕ','Чаты и группы','/chat'),('ВАЖНОЕ','Расписание паромов','/ferry'),('ВАЖНОЕ','Обмен валюты','/money'),('ВАЖНОЕ','Аренда байка','/bike'),('ВАЖНОЕ','Аренда авто','/auto'),('ВАЖНОЕ','SIM-карты','/mobile'),('ВАЖНОЕ','Визы','/visa'),('ВАЖНОЕ','Вызвать такси','/taxi'),('ВАЖНОЕ','Поиск жилья','/house'),('ВАЖНОЕ','Недвижимость','/realty'),
 ('ИНТЕРЕСНОЕ','Тусовки и развлечения','/party'),('ИНТЕРЕСНОЕ','Расписание вечеринок','/party-schedule'),('ИНТЕРЕСНОЕ','Интересные места','/places'),('ИНТЕРЕСНОЕ','Пляжи','/beach'),('ИНТЕРЕСНОЕ','Водные развлечения','/water'),('ИНТЕРЕСНОЕ','Спорт и игры','/sport'),('ИНТЕРЕСНОЕ','Массаж, сауны и SPA','/massage'),('ИНТЕРЕСНОЕ','Календарь событий','/calendar'),('ИНТЕРЕСНОЕ','Онлайн-камеры','/cameras'),
 ('ПОЛЕЗНОЕ','Кафе','/cafe'),('ПОЛЕЗНОЕ','Услуги','/service'),('ПОЛЕЗНОЕ','Магазины','/shop'),('ПОЛЕЗНОЕ','Прочие вопросы','/faq'),('ПОЛЕЗНОЕ','Детский раздел','/kids'),('ПОЛЕЗНОЕ','Медицинская страховка','/insurance'),('ПОЛЕЗНОЕ','Блог','/blog'),
 ('ИНФОРМАЦИЯ','Страница Centerpoint','/centerpoint'),('ИНФОРМАЦИЯ','Новости проекта','/whats-new'),('ИНФОРМАЦИЯ','Поддержать проект','/donation'),('ИНФОРМАЦИЯ','Реклама','/adv'),('ИНФОРМАЦИЯ','Контакты','https://t.me/ru_phangan'),
]
SERVICES=[
 ('Наши услуги','Обмен валюты','/phanganexchange'),('Наши услуги','Аренда байка','/bike'),('Наши услуги','Аренда автомобиля','/auto'),('Наши услуги','Аренда жилья','/house'),('Наши услуги','Недвижимость','/realty'),('Наши услуги','Помощь с документами для визы','/viza-ran-v-tailande-pomoshh-s-dokumentami'),('Наши услуги','Коворкинг','/centerpoint#coworking'),('Наши услуги','Аренда студий','/studiorental'),('Наши услуги','Арт-центр','/centerpoint#art'),('Наши услуги','Игровая зона','/centerpoint#game'),('Наши услуги','Weed shop','/weedshop-candidate'),
]
KEYWORDS=['emergency','chat','ferry','money','bike','auto','mobile','visa','viza','taxi','house','realty','party','places','beach','water','sport','massage','calendar','cameras','cafe','service','shop','faq','kids','insurance','blog','centerpoint','whats-new','donation','adv','exchange','phanganexchange','coworking','studio','full-moon','visarun','rayon','weed','cannabis']
MAX_NEW=220

def norm(url):
    try: u=urljoin(BASE,url.strip())
    except Exception: return url.strip()
    u,_=urldefrag(u)
    p=urlparse(u)
    path=re.sub('/+$','',p.path) or '/'
    return f"{p.scheme}://{p.netloc}{path}"

def slugify(url):
    p=urlparse(url); s=(p.netloc+p.path).strip('/').replace('/','__') or 'root'
    return re.sub(r'[^A-Za-z0-9._-]+','_',s)[:170]

def relevant(url, text=''):
    try: p=urlparse(url)
    except Exception: return False
    if p.netloc not in ('phangan.ru','www.phangan.ru'): return False
    low=(url+' '+text).lower()
    if any(x in low for x in ['/tag/','/author/','wp-login','/cart','/checkout','/account','/tproduct/']): return False
    return any(k in low for k in KEYWORDS) or bool(re.search(r'/page/\d+',url))

session=requests.Session(); session.headers.update({'User-Agent':'Mozilla/5.0 BroService research crawler Appendix B'})
records=[]; by_url={}; errors=[]; discovered=[]
if OLD.exists():
    old=json.loads(OLD.read_text())
    for r in old.get('records',[]):
        by_url[norm(r['url'])]=r
    discovered.extend(old.get('discovered_relevant_links',[]))
    print(f"loaded old records={len(by_url)}")

# map seed metadata
seed_meta={}
for cat,label,href in MAIN_MENU+SERVICES:
    u=norm(urljoin(BASE,href)) if not (href.startswith('http') and 't.me' in href) else href
    if label=='Weed shop': continue
    seed_meta.setdefault(u,[]).append({'category':cat,'label':label,'href':href})
# contacts external t.me kept as seed record without fetch body crawl
queue=[]
for u,mets in seed_meta.items():
    queue.append((u,mets[0]['label'],mets[0]['category']))
for u in list(seed_meta):
    if u not in by_url and 't.me' not in u:
        pass

def extract(url,r,label,kind):
    html=r.text
    raw_path=RAW/(slugify(url)+'.html'); raw_path.write_text(html,encoding='utf-8',errors='ignore')
    soup=BeautifulSoup(html,'lxml')
    title=soup.title.get_text(' ',strip=True) if soup.title else ''
    headings=[{'level':int(h.name[1]),'text':h.get_text(' ',strip=True)} for h in soup.find_all(re.compile(r'^h[1-6]$'))]
    main=soup.find('main') or soup.find('article') or soup.body or soup
    text=re.sub(r'\s+',' ',main.get_text(' ',strip=False)).strip() if main else ''
    images=[]
    for img in soup.find_all('img'):
        src=img.get('src') or img.get('data-src')
        if src:
            try: images.append({'src':urljoin(url,src),'alt':img.get('alt',''),'title':img.get('title','')})
            except Exception: images.append({'src':src,'alt':img.get('alt',''),'title':img.get('title',''),'broken_url':True})
    links=[]
    for a in soup.find_all('a',href=True):
        try: links.append({'text':a.get_text(' ',strip=True),'href':urljoin(url,a['href'])})
        except Exception: links.append({'text':a.get_text(' ',strip=True),'href':a['href'],'broken_url':True})
    tables=[]
    for t in soup.find_all('table'):
        rows=[[c.get_text(' ',strip=True) for c in tr.find_all(['th','td'])] for tr in t.find_all('tr')]
        rows=[x for x in rows if x]
        if rows: tables.append(rows)
    lists=[]
    for lst in soup.find_all(['ul','ol']):
        items=[x for x in (li.get_text(' ',strip=True) for li in lst.find_all('li',recursive=False)) if x]
        if items: lists.append(items)
    dates=sorted(set(re.findall(r'\b\d{1,2}[.^]\d{1,2}[.^]\d{2,4}\b|\b\d{4}-\d{2}-\d{2}\b',text+' '+html)))[:20]
    rec={'url':url,'final_url':r.url,'status':r.status_code,'title':title,'headings':headings,'text':text,'word_count':len(text.split()),'images':images,'links':links,'tables':tables,'lists':lists,'dates':dates,'raw_file':str(raw_path.relative_to(ROOT)),'content_type':r.headers.get('Content-Type',''),'seed_label':label,'seed_kind':kind}
    pp=PAGES/(slugify(url)+'.json'); pp.write_text(json.dumps(rec,ensure_ascii=False,indent=2),encoding='utf-8')
    rec['page_file']=str(pp.relative_to(ROOT))
    return rec

seen=set(by_url.keys())
new_count=0
idx=0
while queue and new_count<MAX_NEW:
    url,label,kind=queue.pop(0)
    base=norm(url)
    if base in seen:
        # enrich old record seed meta
        continue
    seen.add(base); idx+=1
    if 't.me' in base:
        rec={'url':base,'final_url':base,'status':0,'title':label,'word_count':0,'images':[],'links':[],'tables':[],'lists':[],'dates':[],'seed_label':label,'seed_kind':kind,'note':'external contact link; not crawled as content page'}
        by_url[base]=rec; records.append(rec); new_count+=1; print(f"[{idx}] EXT {base}"); continue
    try:
        r=session.get(base,timeout=30,allow_redirects=True)
    except Exception as e:
        errors.append({'url':base,'label':label,'kind':kind,'error':repr(e)}); print('ERROR',base,e); continue
    print(f"[{idx}] {r.status_code} {base} <- {label} ({kind})")
    if 'text/html' not in r.headers.get('Content-Type',''):
        errors.append({'url':base,'final_url':r.url,'status':r.status_code,'label':label,'kind':kind,'error':'non-html'}); continue
    rec=extract(base,r,label,kind)
    by_url[base]=rec; records.append(rec); new_count+=1
    for link in rec['links']:
        href=link['href']
        try: p=urlparse(href)
        except Exception: continue
        if p.netloc not in ('phangan.ru','www.phangan.ru'): continue
        if relevant(href,link['text']):
            nu=norm(href); discovered.append({'from':base,'text':link['text'],'href':href,'normalized':nu})
            if nu not in seen and all(nu!=q[0] for q in queue):
                queue.append((nu,link['text'][:80],'discovered-B'))
    time.sleep(0.3)
    # incremental save
    partial={'records':list(by_url.values()),'errors':errors,'discovered_relevant_links':discovered,'queue_remaining':[q[0] for q in queue]}
    (ROOT/'crawl_manifest_b_partial.json').write_text(json.dumps(partial,ensure_ascii=False,indent=2),encoding='utf-8')

all_records=list(by_url.values())
manifest={'base':BASE,'main_menu':[{'category':c,'label':l,'href':h,'normalized':norm(urljoin(BASE,h)) if not h.startswith('http') else h} for c,l,h in MAIN_MENU],'services_menu':[{'category':c,'label':l,'href':h} for c,l,h in SERVICES],'weed_shop_status':'checked candidates /weed, /weedshop, /weed-shop, /cannabis, /shop/weed all 404; no weed link found in saved Appendix A corpus or home menu scrape; record kept as NOT_FOUND_VERIFIED_CANDIDATES','records':all_records,'errors':errors,'discovered_relevant_links':discovered,'saved_pages':len(all_records),'new_pages_this_run':new_count,'queue_remaining':[q[0] for q in queue]}
(ROOT/'crawl_manifest_b.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
print(f"DONE total={len(all_records)} new={new_count} errors={len(errors)} discovered={len(discovered)} queue_left={len(queue)}")

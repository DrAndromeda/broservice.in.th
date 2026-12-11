#!/usr/bin/env python3
"""Restore missing tables on RU/TH/HE core pages from EN counterparts (translated headers/cells
via dictionary; prices, numbers, brand names kept verbatim). Adds data-label for mobile cards."""
import os, re, html as H

ROOT = "/Users/andromeda/.openclaw/workspace/broservice-site"
CORE = ["index.html", "about/index.html", "contacts/index.html", "privacy/index.html",
        "baan-tai-koh-phangan/index.html", "chaloklum-koh-phangan/index.html",
        "haad-rin-koh-phangan/index.html", "srithanu-koh-phangan/index.html", "thong-sala-koh-phangan/index.html"]

DICT = {
 "ru": {
  "Service":"Услуга","Response":"Реакция","Coverage":"Покрытие","Typical price":"Обычная цена","Notes":"Заметки",
  "Same day":"В тот же день","Island-wide":"По всему острову","1-24 hours":"1–24 часа","Same-day":"В тот же день",
  "Water Delivery":"Доставка воды","Plumber":"Сантехник","Electrician":"Электрик","AC Service":"Сервис кондиционеров",
  "House Cleaning":"Уборка дома","Handyman":"Мастер на все руки","Phone Repair":"Ремонт телефонов","Property Rental":"Аренда жилья",
  "Plumber callout":"Вызов сантехника","House cleaning (2-bed)":"Уборка дома (2 спальни)","AC cleaning":"Чистка кондиционера",
  "AC installation":"Установка кондиционера","Water delivery 19L":"Доставка воды 19 л","Electrician callout":"Вызов электрика",
 },
 "th": {
  "Service":"บริการ","Response":"ตอบกลับ","Coverage":"พื้นที่ให้บริการ","Typical price":"ราคาทั่วไป","Notes":"หมายเหตุ",
  "Same day":"วันเดียวกัน","Island-wide":"ครอบคลุมทั่วเกาะ","1-24 hours":"1–24 ชั่วโมง","Same-day":"วันเดียวกัน",
  "Water Delivery":"ส่งน้ำดื่ม","Plumber":"ช่างประปา","Electrician":"ช่างไฟฟ้า","AC Service":"บริการแอร์",
  "House Cleaning":"ทำความสะอาดบ้าน","Handyman":"ช่างซ่อมทั่วไป","Phone Repair":"ซ่อมโทรศัพท์","Property Rental":"เช่าที่พัก",
 },
 "he": {
  "Service":"שירות","Response":"תגובה","Coverage":"כיסוי","Typical price":"מחיר טיפוסי","Notes":"הערות",
  "Same day":"אותו היום","Island-wide":"כל האי","1-24 hours":"1–24 שעות","Same-day":"אותו היום",
  "Water Delivery":"משלוח מים","Plumber":"שרברב","Electrician":"חשמלאי","AC Service":"שירותי מזגנים",
  "House Cleaning":"ניקיון בתים","Handyman":"הנדימן","Phone Repair":"תיקון טלפונים","Property Rental":"השכרת נכסים",
 },
}

def translate_cell(text, lang):
    d = DICT.get(lang, {})
    out = text
    for en in sorted(d, key=len, reverse=True):
        out = out.replace(en, d[en])
    return out

def extract_table(html):
    m = re.search(r"<table[^>]*>.*?</table>", html, re.S)
    return m.group(0) if m else None

def translate_table(table_html, lang):
    # translate text nodes only (between > and <), skip tags/attrs
    def repl(m):
        txt = m.group(1)
        if not txt.strip(): return m.group(0)
        return ">" + translate_cell(txt, lang) + "<"
    out = re.sub(r">([^<>]+)<", repl, table_html)
    # add data-label to body cells from header row
    headers = re.findall(r"<th[^>]*>(.*?)</th>", out, re.S)
    headers = [re.sub(r"<[^>]+>", "", h).strip() for h in headers]
    if headers:
        rows = re.split(r"(?=<tr)", out)
        new_rows = []
        for i, r in enumerate(rows):
            if i == 0 or "<th" in r:
                new_rows.append(r); continue
            cells = re.split(r"(?=<td)", r)
            fixed = []
            ci = 0
            for c in cells:
                if c.lstrip().startswith("<td"):
                    label = headers[ci] if ci < len(headers) else ""
                    if "data-label" not in c:
                        c = re.sub(r"<td", f'<td data-label="{H.escape(label)}"', c, count=1)
                    ci += 1
                fixed.append(c)
            new_rows.append("".join(fixed))
        out = "".join(new_rows)
    return out

def main():
    changed = []
    for lang in ("ru", "th", "he"):
        for core in CORE:
            en_path = os.path.join(ROOT, core)
            loc_rel = f"{lang}/{core}"
            loc_path = os.path.join(ROOT, loc_rel)
            if not os.path.exists(loc_path): continue
            loc_html = open(loc_path, encoding="utf-8").read()
            if "<table" in loc_html: continue
            en_table = extract_table(open(en_path, encoding="utf-8").read())
            if not en_table:
                print("NO EN TABLE:", core); continue
            new_table = translate_table(en_table, lang)
            # insert before the CTA/closing of main content: before first <footer or before bs-blocks-wrap
            anchor = loc_html.find('bs-blocks-wrap')
            if anchor < 0:
                anchor = loc_html.lower().find("<footer")
            insert_at = loc_html.rfind("<div", 0, anchor)
            if insert_at < 0:
                print("NO ANCHOR:", loc_rel); continue
            new_html = loc_html[:insert_at] + f'<div class="bs-table-restore my-8"><h2 style="font-size:1.15rem" class="text-lg font-bold text-slate-900 mt-8 mb-3">{"Таблица услуг" if lang=="ru" else "Service table" if lang=="en" else "ตารางบริการ" if lang=="th" else "טבלת שירותים"}</h2>' + new_table + "</div>\n" + loc_html[insert_at:]
            open(loc_path, "w", encoding="utf-8").write(new_html)
            changed.append(loc_rel)
    print(f"tables restored: {len(changed)}")
    for c in changed: print(" ", c)

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Add FAQ accordion (<details class="faq-details">) to the 6 district pages (EN + locales
that lack FAQ) using facts already present on the page: service table prices, response claims."""
import os, re

ROOT = "/Users/andromeda/.openclaw/workspace/broservice-site"
DISTRICTS = ["baan-tai", "chaloklum", "haad-rin", "srithanu", "thong-sala"]

TITLES = {
 "en": "Frequently Asked Questions — {name}",
 "ru": "Частые вопросы — {name}",
 "th": "คำถามที่พบบ่อย — {name}",
 "he": "שאלות נפוצות — {name}",
}
Q = {
 "en": [
   ("How fast can you reach {name}?", "BroService covers all of Koh Phangan island-wide. Most service calls in {name} are answered the same day; urgent plumbing and electrical work is typically attended within 1–24 hours depending on the job."),
   ("What does a typical service call cost in {name}?", "Reference prices are listed in the table above: plumber callout from ฿500, house cleaning for a 2-bedroom home ฿800–1,200. Final quotes are confirmed in chat before any work starts."),
   ("Which languages does the team speak?", "English, Russian and Thai. Send your request in Telegram or WhatsApp and describe the issue — photos help us bring the right parts the first time."),
   ("Do you work island-wide or only in {name}?", "Island-wide: Thong Sala, Srithanu, Chaloklum, Haad Rin, Baan Tai and every village in between. {name} requests go through the same booking flow."),
 ],
 "ru": [
   ("Как быстро вы приедете в {name}?", "BroService работает по всему острову Ко Панган. Большинство заявок в районе {name} обрабатываются в тот же день; срочная сантехника и электрика — обычно в течение 1–24 часов в зависимости от задачи."),
   ("Сколько стоит обычный выезд в {name}?", "Ориентировочные цены — в таблице выше: вызов сантехника от ฿500, уборка дома с 2 спальнями ฿800–1,200. Итоговая смета подтверждается в чате до начала работ."),
   ("На каких языках общается команда?", "Английский, русский и тайский. Опишите проблему в Telegram или WhatsApp — фотографии помогут привезти нужные детали с первого раза."),
   ("Вы работаете только в {name} или по всему острову?", "По всему острову: Тонг Сала, Шритану, Чалоклум, Хаад Рин, Бантай и все деревни между ними. Заявки из района {name} идут через тот же порядок оформления."),
 ],
 "th": [
   ("มาถึง {name} ได้เร็วแค่ไหน?", "BroService ให้บริการครอบคลุมทั่วเกาะพะงัน คำขอส่วนใหญ่ใน {name} จะได้รับการตอบกลับภายในวันเดียวกัน งานประปาและไฟฟ้าฉุกเฉินทั่วไปภายใน 1–24 ชั่วโมงขึ้นอยู่กับงาน"),
   ("ค่าบริการทั่วไปใน {name} เท่าไหร่?", "ราคาอ้างอิงอยู่ในตารางด้านบน: ช่างประปาเริ่มต้น ฿500 ทำความสะอาดบ้าน 2 ห้องนอน ฿800–1,200 ราคาสุดท้ายยืนยันในแชทก่อนเริ่มงานทุกครั้ง"),
   ("ทีมงานสื่อสารภาษาอะไรได้บ้าง?", "อังกฤษ รัสเซีย และไทย ส่งคำขอทาง Telegram หรือ WhatsApp พร้อมรูปภาพจะช่วยให้เตรียมอุปกรณ์ได้ถูกต้องตั้งแต่ครั้งแรก"),
   ("ให้บริการเฉพาะ {name} หรือทั่วเกาะ?", "ทั่วเกาะพะงัน: ทองศาลา ศรีธนู เฉลิมโลก หาดริ้น บ้านใต้ และทุกหมู่บ้าน คำขอจาก {name} ใช้ขั้นตอนเดียวกัน"),
 ],
 "he": [
   ("תוך כמה זמן תוכלו להגיע ל{name}?", "BroService מכסה את כל האי קו פנגן. רוב הקריאות ב{name} נענות באותו היום; עבודות אינסטלציה וחשמל דחופות מגיעות בדרך כלל תוך 1–24 שעות, תלוי במשימה."),
   ("כמה עולה קריאה טיפוסית ב{name}?", "מחירי ייחוס מופיעים בטבלה למעלה: שרברב מ־฿500, ניקיון בית עם 2 חדרי שינה ฿800–1,200. המחיר הסופי מאושר בצ׳אט לפני תחילת העבודה."),
   ("באילו שפות הצוות מדבר?", "אנגלית, רוסית ותאית. שלחו בקשה בטלגרם או בווטסאפ ותארו את הבעיה — תמונות עוזרות להביא את החלקים הנכונים בפעם הראשונה."),
   ("האם אתם עובדים רק ב{name} או בכל האי?", "בכל האי: თონგ სალა, סריתאנו, צ׳אלוקלום, האד רין, באן טאי וכל כפר בדרך. בקשות מ{name} עוברות באותו תהליך הזמנה."),
 ],
}
NAMES = {"baan-tai": "Baan Tai", "chaloklum": "Chaloklum", "haad-rin": "Haad Rin", "srithanu": "Srithanu", "thong-sala": "Thong Sala"}

def faq_block(lang, name):
    items = "".join(
        f'<details class="faq-details"><summary>{q.format(name=name)}</summary><p>{a.format(name=name)}</p></details>'
        for q, a in Q[lang])
    return ('<div class="bs-district-faq my-10">'
            f'<h2 style="font-size:1.15rem" class="text-xl font-bold text-slate-900 mt-8 mb-3">{TITLES[lang].format(name=name)}</h2>'
            + items + "</div>\n")

def main():
    changed = []
    for lang in ("en", "ru", "th", "he"):
        for d in DISTRICTS:
            rel = f"{d}-koh-phangan/index.html" if lang == "en" else f"{lang}/{d}-koh-phangan/index.html"
            p = os.path.join(ROOT, rel)
            if not os.path.exists(p): continue
            html = open(p, encoding="utf-8").read()
            if "bs-district-faq" in html or "faq-details" in html: continue
            name = NAMES[d] if lang == "en" else NAMES[d]
            block = faq_block(lang, name)
            anchor = html.find("bs-blocks-wrap")
            if anchor < 0:
                anchor = html.lower().find("<footer")
            insert_at = html.rfind("<div", 0, anchor)
            if insert_at < 0:
                print("NO ANCHOR", rel); continue
            open(p, "w", encoding="utf-8").write(html[:insert_at] + block + html[insert_at:])
            changed.append(rel)
    print(f"faq blocks added: {len(changed)}")
    for c in changed: print(" ", c)

if __name__ == "__main__":
    main()

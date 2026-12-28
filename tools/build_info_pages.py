#!/usr/bin/env python3
"""Info-category page builder.

Rebuilds /info/ pages from structured per-page data (tools/info_content/*.json)
while preserving the existing site chrome:
  - the page's own <head> prelude up to (but excluding) the JSON-LD block,
    with title/description/canonical/hreflang normalised,
  - the existing <header>...</header> and <footer>...</body> block verbatim,
and replacing only the <main>...</main> content with a unique article:
  H1 -> Direct Answer -> H2 sections with H3 subsections -> comparison table
  -> visible FAQ (matching FAQPage JSON-LD) -> CTA -> related links.

Usage:
  python3 tools/build_info_pages.py --check          # audit only (no writes)
  python3 tools/build_info_pages.py --pages info/shops/index.html [--pages ...]
  python3 tools/build_info_pages.py --all             # every page that has data

Data file format (tools/info_content/<lang>/<slug>.json):
{
  "title": "...", "description": "...", "h1": "...",
  "direct_answer": ["para1", "para2"],          # 50-90 words for snippets
  "sections": [                                  # >=5 sections, H2 -> H3 -> <p>/<ul>
     {"h2": "...", "paras": ["...", ...], "h3s": [{"h3": "...", "paras": [...], "bullets": [...]}]}
  ],
  "table": {"caption": "...", "head": ["A","B"], "rows": [["..",".."]]},
  "faq": [{"q": "...", "a": "..."}],              # exactly what is rendered + JSON-LD
  "related": [{"href": "../ferries/", "label": "..."}],   # internal links (checked)
  "images": [{"src": "../../assets/images/x.webp", "alt": "...", "caption": "..."}]
}
Words target: >=1500 in <main> for articles, >=800 minimum accepted by audit
but flagged here as thin. The builder refuses to write pages whose <main>
word count is below 800 (or below 1200 when --strict-min 1200 is passed).
"""
import argparse, html, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOMAIN = "https://broservice.in.th"
LANGS = ["en", "ru", "th", "he"]
GENERIC = [
    "Welcome to the comprehensive guide", "What You Need to Know",
    "Advanced Local Perspectives & Practical Guidance", "Need Immediate Assistance?",
    "BroService 2027 Process & Workflow", "Comprehensive Deep-Dive",
    "Everything you need to know about this topic on Koh Phangan updated for 2027",
]
CTA = {
    "en": ("Need help with this?", "Message BroService on Telegram — we answer in English/Russian and help with bookings, urgent requests and local advice on Koh Phangan.", "Open Telegram", "WhatsApp"),
    "ru": ("Нужна помощь по этой теме?", "Напишите BroService в Telegram — отвечаем по-русски и по-английски, помогаем с бронированием, срочными вопросами и местными советами на Ко Пангане.", "Открыть Telegram", "WhatsApp"),
    "th": ("ต้องการความช่วยเหลือเรื่องนี้ไหม?", "ส่งข้อความถึง BroService ทาง Telegram — เราตอบเป็นภาษาอังกฤษและรัสเซีย ช่วยจองบริการ คำขอเร่งด่วน และให้คำแนะนำในท้องถิ่นบนเกาะพะงัน", "เปิด Telegram", "WhatsApp"),
    "he": ("צריכים עזרה בנושא?", "שלחו הודעה ל-BroService בטלגרם — אנו עונים באנגלית וברוסית ועוזרים בהזמנות, בקשות דחופות וייעוץ מקומי בקו פנגן.", "פתח טלגרם", "WhatsApp"),
}
UI = {
    # status keys follow the live fact-check taxonomy (Kim, 2026-12-09):
    # verified_active / event_confirmed / schedule_unconfirmed / temporarily_closed /
    # permanently_closed / renamed / needs_verification (+ legacy regular/occasional/seasonal aliases)
    "en": dict(hub="Info Hub", stats_t="Key figures", price_t="Prices & fees (checked)", steps_t="How it works", check_t="Checklist", at_glance="At a glance", prices_note="Orientation figures checked Dec 2026 — confirm the current price before you pay.", hero_caption="", direct="Quick Answer", faq="Frequently Asked Questions", table="Comparison", related="Related guides", toc="On this page",
               regular="Regular", occasional="Occasional", seasonal="Seasonal", unconfirmed="Not confirmed",
               verified_active="Verified active", event_confirmed="Event confirmed", schedule_unconfirmed="Schedule not confirmed", needs_verification="Needs verification",
               temporarily_closed="Temporarily closed", permanently_closed="Permanently closed", renamed="Renamed",
               not_confirmed="Schedule not confirmed — check the venue's official announcements.", last_checked="Last checked",
               weekly_t="Weekly party schedule", venues_t="Party venues", festivals_t="Major parties & festivals", east_t="East Coast weekends: Haad Yuan & Haad Wai Nam", access_t="Getting there",
               maps_l="Map", official_l="Official page", entry_l="Entry", music_l="Music", area_l="Area", days_l="Days", time_l="Time", day_l="Day", venue_l="Venue",
               today_l="Today", empty_day="No regular party listed", reviews_l="What visitors say", next_l="Tomorrow",
               weekly_glance="Weekly schedule at a glance", venues_glance="All places at a glance", month_scheme="Party month scheme",
               sources_t="Sources", sources_intro="Checked against these sources — confirm details with the operator before you rely on them.") ,
    "ru": dict(hub="Инфо-хаб", stats_t="Главные цифры", price_t="Цены и сборы (проверено)", steps_t="Как это работает", check_t="Чек-лист", at_glance="Кратко", prices_note="Ориентировочные цифры, проверены в декабре 2026 — уточняйте актуальную цену перед оплатой.", hero_caption="", direct="Краткий ответ", faq="Частые вопросы", table="Сравнение", related="Связанные руководства", toc="На этой странице",
               regular="Регулярно", occasional="Иногда", seasonal="Сезонно", unconfirmed="Не подтверждено",
               verified_active="Подтверждено: работает", event_confirmed="Событие подтверждено", schedule_unconfirmed="Расписание не подтверждено", needs_verification="Требуется проверка",
               temporarily_closed="Временно закрыто", permanently_closed="Закрыто", renamed="Переименовано",
               not_confirmed="Расписание не подтверждено — проверяйте официальные анонсы заведения.", last_checked="Проверено",
               weekly_t="Расписание вечеринок по дням недели", venues_t="Площадки и заведения", festivals_t="Крупные вечеринки и фестивали", east_t="Выходные на восточном побережье: Haad Yuan и Haad Wai Nam", access_t="Как добраться",
               maps_l="Карта", official_l="Официальная страница", entry_l="Вход", music_l="Музыка", area_l="Район", days_l="Дни", time_l="Время", day_l="День", venue_l="Место",
               today_l="Сегодня", empty_day="Регулярных вечеринок не заявлено", reviews_l="Что говорят гости", next_l="Завтра",
               weekly_glance="Недельное расписание — одним взглядом", venues_glance="Все места одним списком", month_scheme="Схема месяца вечеринок",
               sources_t="Источники", sources_intro="Информация сверена с этими источниками — перед тем как на неё полагаться, уточняйте детали у оператора."),
    "th": dict(hub="ศูนย์ข้อมูล", stats_t="ตัวเลขสำคัญ", price_t="ราคาและค่าธรรมเนียม (ตรวจสอบแล้ว)", steps_t="ขั้นตอนการทำ", check_t="รายการเตรียมตัว", at_glance="สรุปโดยย่อ", prices_note="ตัวเลขโดยประมาณ ตรวจสอบเมื่อเดือนธันวาคม 2026 — โปรดยืนยันราคาปัจจุบันก่อนชำระเงิน", hero_caption="", direct="คำตอบโดยย่อ", faq="คำถามที่พบบ่อย", table="การเปรียบเทียบ", related="คู่มือที่เกี่ยวข้อง", toc="ในหน้านี้",
               regular="เป็นประจำ", occasional="เป็นครั้งคราว", seasonal="ตามฤดูกาล", unconfirmed="ยังไม่ยืนยัน",
               verified_active="ยืนยันว่าเปิดอยู่", event_confirmed="ยืนยันอีเวนต์แล้ว", schedule_unconfirmed="ยังไม่ยืนยันตาราง", needs_verification="ต้องตรวจสอบ",
               temporarily_closed="ปิดชั่วคราว", permanently_closed="ปิดถาวร", renamed="เปลี่ยนชื่อแล้ว",
               not_confirmed="ตารางยังไม่ได้รับการยืนยัน — ตรวจสอบประกาศอย่างเป็นทางการของสถานที่.", last_checked="ตรวจสอบล่าสุด",
               weekly_t="ตารางปาร์ตี้รายสัปดาห์", venues_t="สถานที่จัดปาร์ตี้", festivals_t="ปาร์ตี้และเทศกาลใหญ่", east_t="สุดสัปดาห์ชายฝั่งตะวันออก: Haad Yuan และ Haad Wai Nam", access_t="การเดินทาง",
               maps_l="แผนที่", official_l="เพจทางการ", entry_l="ค่าเข้า", music_l="ดนตรี", area_l="พื้นที่", days_l="วัน", time_l="เวลา", day_l="วัน", venue_l="สถานที่",
               today_l="วันนี้", empty_day="ไม่มีปาร์ตี้ประจำที่ประกาศไว้", reviews_l="ผู้มาเยือนพูดว่าอย่างไร", next_l="พรุ่งนี้",
               weekly_glance="ตารางรายสัปดาห์โดยสรุป", venues_glance="สถานที่ทั้งหมดโดยสรุป", month_scheme="แผนภาพเดือนปาร์ตี้",
               sources_t="แหล่งที่มา", sources_intro="ข้อมูลตรวจสอบกับแหล่งเหล่านี้ — โปรดยืนยันรายละเอียดกับผู้ให้บริการก่อนนำไปใช้."),
    "he": dict(hub="מרכז מידע", stats_t="מספרי מפתח", price_t="מחירים ועמלות (נבדק)", steps_t="איך זה עובד", check_t="רשימת בדיקה", at_glance="בקצרה", prices_note="מספרי הכוונה שנבדקו בדצמבר 2026 — אשרו את המחיר הנוכחי לפני התשלום.", hero_caption="", direct="תשובה קצרה", faq="שאלות נפוצות", table="השוואה", related="מדריכים קשורים", toc="בעמוד זה",
               regular="קבוע", occasional="מזדמן", seasonal="עונתי", unconfirmed="לא אושר",
               verified_active="אומת כפעיל", event_confirmed="האירוע אושר", schedule_unconfirmed="הלוח לא אושר", needs_verification="דורש אימות",
               temporarily_closed="סגור זמנית", permanently_closed="סגור", renamed="שונה שם",
               not_confirmed="הלוח לא אושר — בדקו את ההכרזות הרשמיות של המקום.", last_checked="נבדק לאחרונה",
               weekly_t="לוח מסיבות שבועי", venues_t="מקומות למסיבות", festivals_t="מסיבות ופסטיבלים מרכזיים", east_t="סופי שבוע בחוף המזרחי: Haad Yuan ו-Haad Wai Nam", access_t="איך מגיעים",
               maps_l="מפה", official_l="הדף הרשמי", entry_l="כניסה", music_l="מוזיקה", area_l="אזור", days_l="ימים", time_l="שעה", day_l="יום", venue_l="מקום",
               today_l="היום", empty_day="לא רשומה מסיבה קבועה", reviews_l="מה אומרים המבקרים", next_l="מחר",
               sources_t="מקורות", sources_intro="המידע נבדק מול מקורות אלה — אשרו פרטים מול המפעיל לפני שאתם מסתמכים עליהם."),
}
# Map internal evidence statuses onto the fact-check taxonomy for display.
STATUS_ALIAS = {
    "confirmed-regular": "verified_active",
    "confirmed-occasional": "event_confirmed",
    "unconfirmed": "schedule_unconfirmed",
    "regular": "verified_active",
    "occasional": "event_confirmed",
}
# Kendall fix (2026-12-09): permanently/temporarily closed places must never appear in a live schedule.
CLOSED_STATUSES = {"permanently_closed", "temporarily_closed"}
DAY_KEYS = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]
DAY_NAMES = {
    "en": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
    "ru": ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"],
    "th": ["จ.", "อ.", "พ.", "พฤ.", "ศ.", "ส.", "อา."],
    "he": ["יום ב׳", "יום ג׳", "יום ד׳", "יום ה׳", "יום ו׳", "שבת", "יום א׳"],
}


def status_label(ui, status):
    key = STATUS_ALIAS.get(status, status)
    return ui.get(key) or ui["unconfirmed"]


def display_status(status):
    return STATUS_ALIAS.get(status, status or "schedule_unconfirmed")



def _ps_day_items(days):
    out = {}
    for k in DAY_KEYS:
        items = []
        for it in days.get(k, []):
            st = display_status(it.get("status", "schedule_unconfirmed"))
            if st in CLOSED_STATUSES:
                continue
            items.append((it, st))
        out[k] = items
    return out


def _ps_maps_link(ui, url):
    return f' <a class="psv-map-inline" href="{esc(url)}" target="_blank" rel="noopener">\U0001F5FA {esc(ui["maps_l"])}</a>'


def render_ps_week_table(data, lang):
    ws = data.get("weekly_schedule")
    if not ws:
        return []
    ui = UI[lang]; names = DAY_NAMES[lang]; by_day = _ps_day_items(ws.get("days", {}))
    out = ['<h3 class="psv-subh">' + esc(ui.get("weekly_glance", "Weekly schedule")) + '</h3>']
    out.append(f'<p class="text-slate-700 leading-relaxed mb-3">{esc(ws.get("at_a_glance", ""))}</p>')
    out.append('<div class="psv-table-wrap"><table class="psv-table psv-week-table"><thead><tr>'
               f'<th>{esc(ui["day_l"])}</th><th>{esc(ui["venue_l"])}</th><th>{esc(ui["time_l"])}</th></tr></thead><tbody>')
    for k, nm in zip(DAY_KEYS, names):
        items = by_day.get(k, [])
        if not items:
            out.append(f'<tr><td class="psv-daycell">{esc(nm)}</td><td colspan="2" class="psv-empty">{esc(ui["empty_day"])}</td></tr>')
            continue
        for i, (it, st) in enumerate(items):
            daycell = f'<td class="psv-daycell" rowspan="{len(items)}">{esc(nm)}</td>' if i == 0 else ''
            cell = esc(it.get("venue", "")) + (f' — {esc(it["format"])}' if it.get("format") else '')
            cell += f' <span class="ps-badge ps-badge--{esc(st)}">{esc(status_label(ui, st))}</span>'
            if it.get("maps_url"):
                cell += _ps_maps_link(ui, it["maps_url"])
            out.append(f'<tr>{daycell}<td class="psv-week-venue">{cell}</td><td class="psv-week-time">{esc(it.get("time", ""))}</td></tr>')
    out.append('</tbody></table></div>')
    return out


def render_ps_venues_table(data, lang):
    items = data.get("venues") or []
    if not items:
        return []
    ui = UI[lang]
    out = ['<h3 class="psv-subh">' + esc(ui.get("venues_glance", "All places")) + '</h3>']
    out.append('<div class="psv-table-wrap"><table class="psv-table psv-venues-table"><thead><tr>'
               f'<th>{esc(ui["venue_l"])}</th><th>{esc(ui["area_l"])}</th><th>{esc(ui["days_l"])}</th><th>{esc(ui["time_l"])}</th></tr></thead><tbody>')
    for it in items:
        st = display_status(it.get("status", "schedule_unconfirmed"))
        if st in CLOSED_STATUSES and not it.get("historical"):
            continue
        tt = it.get("time") or "—"
        if it.get("end_time"):
            tt = f"{tt}–{it['end_time']}"
        name = esc(it.get("name", ""))
        if it.get("maps_url"):
            name += _ps_maps_link(ui, it["maps_url"])
        out.append(f'<tr><td>{name} <span class="ps-badge ps-badge--{esc(st)}">{esc(status_label(ui, st))}</span></td>'
                   f'<td>{esc(it.get("area", ""))}</td><td>{esc(it.get("days", ""))}</td><td>{esc(tt)}</td></tr>')
    out.append('</tbody></table></div>')
    return out


def render_ps_month_diagram(data, lang):
    tb = data.get("table") or {}
    rows = tb.get("rows") or []
    if not rows:
        return []
    ui = UI[lang]
    out = ['<div class="psv-month-diagram" role="img" aria-label="' + esc(ui.get("month_scheme", "Party month")) + '">']
    for i, row in enumerate(rows):
        if i:
            out.append('<div class="psv-month-arrow" aria-hidden="true">→</div>')
        out.append(f'<div class="psv-month-box"><div class="psv-month-title">{esc(row[0] if len(row)>0 else "")}</div>'
                   f'<div class="psv-month-nights">{esc(row[1] if len(row)>1 else "")}</div><div class="psv-month-feel">{esc(row[2] if len(row)>2 else "")}</div></div>')
    out.append('</div>')
    return out

def render_weekly(data, lang, v2=False):
    ws = data.get("weekly_schedule")
    if not ws:
        return []
    ui = UI[lang]
    names = DAY_NAMES[lang]
    days = ws.get("days", {})
    if v2:
        out = ['<section id="ps-weekly" class="ps-weekly ps-v2-week">']
        out.append(f'<h2 class="text-xl font-bold text-slate-900 mt-10 mb-3">{esc(ui["weekly_t"])}</h2>')
        if ws.get("intro"):
            out.append(f'<p class="text-slate-700 leading-relaxed mb-4">{esc(ws["intro"])}</p>')
        # READABILITY (Kim 2026-12-10): open tables, no hidden-behind-click days
        out.extend(render_ps_week_table(data, lang))
        out.extend(render_ps_venues_table(data, lang))
        out.extend(render_ps_month_diagram(data, lang))
        if ws.get("note"):
            out.append(f'<p class="text-slate-700 leading-relaxed mt-3">{esc(ws["note"])}</p>')
        _any_unc = any(st in ("schedule_unconfirmed", "needs_verification", "unconfirmed")
                       for _items in _ps_day_items(ws.get("days", {})).values() for _it, st in _items)
        if _any_unc:
            out.append(f'<p class="ps-note">{esc(ui["not_confirmed"])}</p>')
        out.append("</section>")
        return out
        out.append('<nav class="psv-week-chips" aria-label="' + esc(ui["weekly_t"]) + '">')
        for k, nm in zip(DAY_KEYS, names):
            out.append(f'<a class="psv-chip" data-psv-chip="{esc(k)}" href="#psv-{k}">{esc(nm)}</a>')
        out.append("</nav>")
        any_unconfirmed = False
        for k, nm in zip(DAY_KEYS, names):
            items = []
            for it in days.get(k, []):
                st = display_status(it.get("status", "schedule_unconfirmed"))
                if st in CLOSED_STATUSES:
                    continue
                if st in ("schedule_unconfirmed", "needs_verification", "unconfirmed"):
                    any_unconfirmed = True
                items.append((it, st))
            out.append(f'<details class="psv-day" id="psv-{k}" data-day="{k}">')
            out.append(f'<summary><span>{esc(nm)}</span><span class="psv-count">{len(items)}</span><span class="psv-today-badge" hidden> · {esc(ui["today_l"])}</span></summary>')
            if not items:
                out.append(f'<p class="ps-empty">{esc(ui["empty_day"])}</p>')
            else:
                out.append('<ul class="ps-day-list">')
                for it, st in items:
                    out.append('<li class="ps-day-item">')
                    out.append(f'<span class="ps-venue">{esc(it.get("venue", ""))}</span>')
                    if it.get("time"):
                        out.append(f' <span class="ps-time">{esc(it["time"])}</span>')
                    if it.get("format"):
                        out.append(f'<span class="ps-format">{esc(it["format"])}</span>')
                    out.append(f'<span class="ps-badge ps-badge--{esc(st)}">{esc(status_label(ui, st))}</span>')
                    if it.get("maps_url"):
                        out.append(f' <a class="ps-map-link" href="{esc(it["maps_url"])}" target="_blank" rel="noopener">{esc(ui["maps_l"])}</a>')
                    out.append("</li>")
                out.append("</ul>")
            out.append("</details>")
        if any_unconfirmed:
            out.append(f'<p class="ps-note">{esc(ui["not_confirmed"])}</p>')
        if ws.get("note"):
            out.append(f'<p class="text-slate-700 leading-relaxed mt-3">{esc(ws["note"])}</p>')
        out.append('<script>(function(){try{var keys=["sun","mon","tue","wed","thu","fri","sat"];var ti=new Date().getDay();var today=keys[ti];var next=keys[(ti+1)%7];document.querySelectorAll(".psv-day").forEach(function(el){var d=el.getAttribute("data-day");if(d===today||d===next)el.open=true;if(d===today){el.classList.add("is-today");var b=el.querySelector(".psv-today-badge");if(b)b.hidden=false;}});document.querySelectorAll("[data-psv-chip]").forEach(function(a){if(a.getAttribute("data-psv-chip")===today)a.classList.add("is-today-chip");a.addEventListener("click",function(){var t=document.getElementById("psv-"+a.getAttribute("data-psv-chip"));if(t)t.open=true;});});}catch(e){}})();</script>')
        out.append("</section>")
        return out
    out = ['<section id="ps-weekly" class="ps-weekly">']
    out.append(f'<h2 class="text-xl font-bold text-slate-900 mt-10 mb-3">{esc(ui["weekly_t"])}</h2>')
    if ws.get("intro"):
        out.append(f'<p class="text-slate-700 leading-relaxed mb-4">{esc(ws["intro"])}</p>')
    out.append('<nav class="ps-chips" aria-label="' + esc(ui["weekly_t"]) + '">')
    for k, nm in zip(DAY_KEYS, names):
        out.append(f'<a href="#ps-{k}">{esc(nm)}</a>')
    out.append("</nav>")
    out.append('<div class="ps-days">')
    any_unconfirmed = False
    for k, nm in zip(DAY_KEYS, names):
        items = days.get(k, [])
        out.append(f'<div class="ps-day" id="ps-{k}" data-day="{k}">')
        out.append(f'<h3 class="ps-day-name">{esc(nm)}<span class="ps-today-badge" hidden> · {esc(ui["today_l"])}</span></h3>')
        if not items:
            out.append(f'<p class="ps-empty">{esc(ui["empty_day"])}</p>')
        else:
            out.append('<ul class="ps-day-list">')
            for it in items:
                st = display_status(it.get("status", "schedule_unconfirmed"))
                if st in CLOSED_STATUSES:
                    continue  # closed venues never appear in a live schedule (fact-check rule)
                if st in ("schedule_unconfirmed", "needs_verification", "unconfirmed"):
                    any_unconfirmed = True
                out.append('<li class="ps-day-item">')
                out.append(f'<span class="ps-venue">{esc(it.get("venue", ""))}</span>')
                if it.get("time"):
                    out.append(f' <span class="ps-time">{esc(it["time"])}</span>')
                if it.get("format"):
                    out.append(f'<span class="ps-format">{esc(it["format"])}</span>')
                out.append(f'<span class="ps-badge ps-badge--{esc(st)}">{esc(status_label(ui, st))}</span>')
                if it.get("maps_url"):
                    out.append(f' <a class="ps-map-link" href="{esc(it["maps_url"])}" target="_blank" rel="noopener">{esc(ui["maps_l"])}</a>')
                out.append("</li>")
            out.append("</ul>")
        out.append("</div>")
    out.append("</div>")
    if any_unconfirmed:
        out.append(f'<p class="ps-note">{esc(ui["not_confirmed"])}</p>')
    if ws.get("note"):
        out.append(f'<p class="text-slate-700 leading-relaxed mt-3">{esc(ws["note"])}</p>')
    out.append('<script>(function(){try{var d=["sun","mon","tue","wed","thu","fri","sat"][new Date().getDay()];var el=document.querySelector(".ps-day[data-day=\\""+d+"\\"]");if(el){el.classList.add("is-today");var b=el.querySelector(".ps-today-badge");if(b)b.hidden=false;}}catch(e){}})();</script>')
    out.append("</section>")
    return out


def render_cards(items, lang, anchor, title_key, v2=False):
    if not items:
        return []
    ui = UI[lang]
    out = [f'<section id="{anchor}" class="ps-cards-section">']
    out.append(f'<h2 class="text-xl font-bold text-slate-900 mt-10 mb-3">{esc(ui[title_key])}</h2>')
    out.append('<div class="ps-cards">')
    visible_items = []
    for it in items:
        st = display_status(it.get("status", "schedule_unconfirmed"))
        if st in CLOSED_STATUSES and not it.get("historical"):
            continue  # closed venues excluded from live lists; historical mention only if explicitly flagged
        visible_items.append((it, st))
    for it, st in visible_items:
        out.append('<article class="ps-card">')
        if it.get("image"):
            im = it["image"]
            if v2:
                out.append(render_picture(im, css_class="psv-card-img"))
            else:
                out.append(f'<img class="ps-card-img" src="{esc(im["src"])}" alt="{esc(im.get("alt", it.get("name", "")))}" loading="lazy">')
        out.append(f'<h3 class="ps-card-name">{esc(it.get("name", ""))}</h3>')
        out.append(f'<span class="ps-badge ps-badge--{esc(st)}">{esc(status_label(ui, st))}</span>')
        if it.get("desc"):
            out.append(f'<p class="ps-card-desc">{esc(it["desc"])}</p>')
        meta = []
        if it.get("area"):
            meta.append((ui["area_l"], it["area"]))
        if it.get("days"):
            meta.append((ui["days_l"], it["days"]))
        tt = it.get("time")
        if tt:
            if it.get("end_time"):
                tt = f"{tt}–{it['end_time']}"
            meta.append((ui["time_l"], tt))
        if it.get("entry"):
            meta.append((ui["entry_l"], it["entry"]))
        if it.get("music"):
            meta.append((ui["music_l"], it["music"]))
        if it.get("checked"):
            meta.append((ui["last_checked"], it["checked"]))
        if meta:
            if v2:
                out.append('<p class="psv-meta">' + " · ".join(f'<span class="ps-meta-label">{esc(lab)}:</span> {esc(val)}' for lab, val in meta) + "</p>")
            else:
                out.append('<ul class="ps-meta">')
                for lab, val in meta:
                    out.append(f'<li><span class="ps-meta-label">{esc(lab)}:</span> {esc(val)}</li>')
                out.append("</ul>")
        if v2 and it.get("reviews"):
            out.append('<details class="psv-reviews">')
            out.append(f'<summary>{esc(ui.get("reviews_l", "Reviews"))} ({len(it["reviews"])})</summary>')
            for rev in it["reviews"]:
                source = esc(rev.get("source", ""))
                date = esc(rev.get("date", ""))
                attribution = " · ".join(x for x in [source, date] if x)
                out.append(f'<blockquote><p>“{esc(rev.get("text", ""))}”</p>')
                if attribution:
                    out.append(f'<cite>{attribution}</cite>')
                out.append("</blockquote>")
            out.append("</details>")
        links = []
        if it.get("maps_url"):
            links.append(f'<a href="{esc(it["maps_url"])}" target="_blank" rel="noopener">{esc(ui["maps_l"])}</a>')
        if it.get("official_url"):
            links.append(f'<a href="{esc(it["official_url"])}" target="_blank" rel="noopener">{esc(ui["official_l"])}</a>')
        if links:
            out.append('<p class="ps-card-links">' + " · ".join(links) + "</p>")
        if st in ("schedule_unconfirmed", "needs_verification", "unconfirmed"):
            out.append(f'<p class="ps-note">{esc(ui["not_confirmed"])}</p>')
        out.append("</article>")
    out.append("</div></section>")
    return out


def render_east(data, lang):
    ec = data.get("east_coast")
    if not ec:
        return []
    ui = UI[lang]
    out = ['<section id="ps-east" class="ps-east">']
    out.append(f'<h2 class="text-xl font-bold text-slate-900 mt-10 mb-3">{esc(ui["east_t"])}</h2>')
    for para in ec.get("paras", []):
        out.append(f'<p class="text-slate-700 leading-relaxed mb-4">{esc(para)}</p>')
    if ec.get("access"):
        out.append(f'<h3 class="text-lg font-bold text-slate-900 mt-6 mb-2">{esc(ui["access_t"])}</h3>')
        out.append('<ul class="list-disc pl-5 space-y-2 mb-4">')
        for a in ec["access"]:
            txt = f"{a.get('title', '')}: {a.get('text', '')}".strip(": ")
            extra = f' {esc(ui["not_confirmed"])}' if a.get("status") in ("unconfirmed", "schedule_unconfirmed", "needs_verification") else ""
            out.append(f"<li>{esc(txt)}{extra}</li>")
        out.append("</ul>")
    out.append("</section>")
    return out


PS_VISUAL_VERSION = "2"


def _pic_srcs(im):
    src = im.get("src", "")
    jpg = im.get("jpg", "")
    if src.endswith(".webp") and jpg and jpg != src:
        return src, jpg
    if src.endswith(".webp"):
        # topic-photos webp has no jpg twin on disk: serve the same webp as fallback
        # instead of a nonexistent .jpg (Kim 2026-12-11 unique photos).
        if "topic-photos/webp/" in src:
            return src, src
        return src, src[: -len(".webp")] + ".jpg"
    return src, jpg or src


def render_picture(im, css_class="", loading="lazy", eager=False):
    webp, jpg = _pic_srcs(im)
    q = f"?v={PS_VISUAL_VERSION}" if re.match(r"^(\.\./)+assets/", webp) and "?" not in webp and "?" not in jpg else ""
    alt = esc(im.get("alt", ""))
    cls = f' class="{esc(css_class)}"' if css_class else ""
    fetch = ' fetchpriority="high"' if eager else ""
    return (
        f'<picture><source srcset="{esc(webp)}{q}" type="image/webp">'
        f'<img{cls} src="{esc(jpg)}{q}" alt="{alt}" width="800" height="533"'
        f' loading="{loading}"{fetch} decoding="async" style="width:100%;height:auto;border-radius:12px;"></picture>'
    )


def render_ps_hero(data):
    im = data.get("hero_image")
    if not im:
        return []
    out = ['<figure class="ps-hero">']
    out.append(render_picture(im, css_class="ps-hero-img", loading="eager", eager=True))
    if im.get("caption"):
        out.append(f'<figcaption style="font-size:.85rem;color:#64748b;margin-top:.4rem">{esc(im["caption"])}</figcaption>')
    out.append("</figure>")
    return out


def render_ps_gallery(data):
    gal = data.get("gallery") or []
    if not gal:
        return []
    out = ['<div class="ps-gallery">']
    for im in gal:
        out.append('<figure class="ps-gallery-item">')
        out.append(render_picture(im, css_class="ps-gallery-img"))
        if im.get("caption"):
            out.append(f'<figcaption style="font-size:.85rem;color:#64748b;margin-top:.4rem">{esc(im["caption"])}</figcaption>')
        out.append("</figure>")
    out.append("</div>")
    return out


def esc(s):
    return html.escape(str(s), quote=True)


def slug_of(rel):
    p = rel.replace("\\", "/")
    parts = [x for x in p.split("/") if x]
    if parts[-1] == "index.html":
        parts = parts[:-1]
    return parts[-1] if parts else ""


def lang_of(rel):
    parts = rel.replace("\\", "/").split("/")
    return parts[0] if parts and parts[0] in ("ru", "th", "he") else "en"


def url_path(rel):
    p = rel.replace("\\", "/")
    if p.endswith("/index.html"):
        p = p[: -len("/index.html")] + "/"
    elif p == "index.html":
        p = "/"
    else:
        p = "/" + p
    if not p.startswith("/"):
        p = "/" + p
    return p


_EN_WORDS_CACHE = None


def en_rendered_words():
    """EN rendered <main> word counts per slug, computed from EN datasets through the
    same render+main_words pipeline. Used as the per-page baseline for the relative
    word-count floor (locales run ~0.8-0.9x EN tokens for equal content)."""
    global _EN_WORDS_CACHE
    if _EN_WORDS_CACHE is not None:
        return _EN_WORDS_CACHE
    out = {}
    d = ROOT / "tools" / "info_content" / "en"
    if d.exists():
        for f in sorted(d.glob("*.json")):
            if f.stem == "info":
                continue
            try:
                data = json.loads(f.read_text(encoding="utf-8"))
            except Exception:
                continue
            rel = f"info/{f.stem}/index.html"
            doc = rebuild(rel, data)
            out[f.stem] = main_words(doc, "en")
    _EN_WORDS_CACHE = out
    return out


def word_floor(rel, strict_min):
    """Minimum rendered words for a page: EN pages use strict_min as-is; other locales
    use max(1000, 0.78 * EN rendered words for the same slug) so equal-content
    translations are not failed for typographic compactness."""
    lang = lang_of(rel)
    if lang == "en":
        return strict_min
    slug = slug_of(rel)
    base = en_rendered_words().get(slug)
    if not base:
        return strict_min
    return max(1000, int(base * 0.78))


def main_words(doc, lang=None):
    m = re.search(r"<main\b[^>]*>(.*?)</main>", doc, re.S | re.I)
    body = m.group(1) if m else ""
    body = re.sub(r"<script.*?</script>|<style.*?</style>", " ", body, flags=re.S | re.I)
    text = html.unescape(re.sub(r"<[^>]+>", " ", body))
    if lang == "th":
        # Thai has no spaces between words: count words by segmenting syllable clusters.
        # A Thai word = sequence of base chars + following combining marks; spaces only
        # separate phrases. Approximation: 1 word per 4 non-space chars is WRONG for mixed
        # latin/digits, so count: latin/digit tokens normally, Thai clusters / 1.6 as words.
        total = 0
        thai = re.compile(r"[\u0e01-\u0e5b]")
        for tok in text.split():
            if thai.search(tok):
                n = len(thai.findall(tok))
                total += max(1, round(n / 3.2))
            else:
                total += 1
        return total
    return len(text.split())


PS_V2_CSS = """<style>
.psv-week-chips{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 12px}
.psv-chip{font-size:.82rem;font-weight:800;padding:7px 12px;border-radius:999px;background:#fff7ed;color:#9a3412;border:1px solid #fed7aa;text-decoration:none}
.psv-chip.is-today-chip{background:#e88800;color:#fff;border-color:#e88800}
.psv-day{border:1px solid #e2e8f0;border-radius:10px;margin:0 0 8px;background:#fff;overflow:hidden}
.psv-day>summary{display:flex;align-items:center;gap:8px;cursor:pointer;font-weight:800;color:#0f172a;padding:10px 12px;list-style:none}
.psv-day>summary::-webkit-details-marker{display:none}
.psv-day>summary:before{content:'▸';color:#e88800;font-size:1rem}
.psv-day[open]>summary:before{content:'▾'}
.psv-day.is-today{border-color:#e88800;box-shadow:0 0 0 2px rgba(232,136,0,.18)}
.psv-count{display:inline-flex;align-items:center;justify-content:center;min-width:1.55rem;height:1.55rem;padding:0 .4rem;border-radius:999px;background:#f1f5f9;color:#475569;font-size:.82rem;font-weight:800}
.psv-today-badge{color:#c47000;font-size:.82rem;font-weight:800}
.psv-day .ps-day-list{padding:0 12px 10px}
.psv-card-img{width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;border-radius:10px;margin:0 0 10px;display:block}
#content .psv-meta{margin:6px 0 2px;font-size:.76rem;color:#334155;line-height:1.35}
.psv-meta .ps-meta-label{color:#64748b;font-weight:800}
.psv-reviews{margin:8px 0 2px;padding:8px 10px;background:#fff7ed;border:1px solid #fed7aa;border-radius:10px}
.psv-reviews>summary{font-weight:800;color:#9a3412;cursor:pointer;font-size:.85rem}
.psv-reviews blockquote{margin:8px 0 0;padding:0}
.psv-reviews blockquote:last-child{margin-bottom:0}
.psv-reviews p{margin:0;color:#7c2d12;font-size:.85rem;line-height:1.4}
.psv-reviews cite{display:block;margin-top:3px;color:#9a3412;font-size:.78rem;font-style:normal;font-weight:700}
.psv-table-wrap{overflow-x:auto}
.psv-table{width:100%;border-collapse:collapse;background:#fff;border-radius:8px;overflow:hidden;box-shadow:0 1px 3px rgba(0,0,0,.1)}
.psv-table th{background:#e88800;color:#fff;padding:10px;text-align:left}
.psv-table td{padding:9px 10px;border-top:1px solid #f1f5f9}
.ps-cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px;align-items:start}
@media(min-width:821px){.ps-cards{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:820px){.ps-cards{grid-template-columns:1fr}.psv-meta{font-size:.72rem}}
.ps-card-desc{display:-webkit-box;-webkit-line-clamp:4;-webkit-box-orient:vertical;overflow:hidden}
.psv-subh{font-size:1.05rem;font-weight:800;color:#0f172a;margin:18px 0 8px}
.psv-week-table td,.psv-venues-table td{vertical-align:top}
.psv-daycell{font-weight:800;color:#9a3412;background:#fff7ed;white-space:nowrap;width:1%}
.psv-empty{color:#64748b;font-style:italic}
.psv-week-venue{line-height:1.45}
.psv-week-time{white-space:nowrap;color:#334155}
.psv-map-inline{font-size:.8rem;font-weight:700;color:#0369a1;text-decoration:none;white-space:nowrap}
.psv-month-diagram{display:flex;flex-wrap:wrap;align-items:stretch;gap:8px;margin:14px 0 4px}
.psv-month-box{flex:1 1 150px;background:#fff7ed;border:1px solid #fed7aa;border-radius:10px;padding:10px 12px}
.psv-month-title{font-weight:900;color:#9a3412;font-size:.9rem}
.psv-month-nights{font-size:.82rem;font-weight:700;color:#431407;margin:3px 0}
.psv-month-feel{font-size:.8rem;color:#7c2d12;line-height:1.35}
.psv-month-arrow{align-self:center;font-weight:900;color:#c47000;font-size:1.1rem}
.ps-gallery{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:16px 0}
.ps-gallery-item{margin:0}
.ps-gallery-img{width:100%;height:100%;object-fit:cover;aspect-ratio:4/3;border-radius:10px;display:block}
@media(max-width:700px){.ps-gallery{grid-template-columns:1fr}.psv-week-time{white-space:normal}.psv-month-arrow{transform:rotate(90deg);width:100%;text-align:center}}
/* scoped heading fix for party-schedule v2: template inline CSS sets h1/h2/h3 font-weight:normal AFTER Tailwind utilities; no CDN on this page */
article h1{font-weight:900!important;letter-spacing:-.02em}
article h2{font-weight:800!important}
article h3{font-weight:700!important}

</style>"""

INFO_V2_CSS = """<style>
.iv2-hero{margin:0 0 16px}
.iv2-hero-img{width:100%;height:auto;aspect-ratio:16/8;object-fit:cover;border-radius:14px;display:block}
.iv2-cap{font-size:.85rem;color:#64748b;margin:.4rem 0 0}
.iv2-stats{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:16px 0 4px}
.iv2-stat{background:#fff7ed;border:1px solid #fed7aa;border-radius:12px;padding:12px 14px;text-align:center}
.iv2-stat-v{font-size:1.35rem;font-weight:900;color:#9a3412;line-height:1.15}
.iv2-stat-k{font-size:.8rem;font-weight:700;color:#431407;margin-top:2px;line-height:1.35}
@media(max-width:820px){.iv2-stats{grid-template-columns:repeat(2,1fr)}}
@media(max-width:420px){.iv2-stats{grid-template-columns:1fr}}
.iv2-steps{display:flex;flex-wrap:wrap;align-items:stretch;gap:8px;margin:14px 0 6px}
.iv2-step{flex:1 1 140px;background:#fff7ed;border:1px solid #fed7aa;border-radius:10px;padding:10px 12px}
.iv2-step-n{font-size:.78rem;font-weight:900;color:#9a3412}
.iv2-step-t{font-weight:900;color:#0f172a;font-size:.92rem;margin:2px 0}
.iv2-step-d{font-size:.82rem;color:#334155;line-height:1.4}
.iv2-arrow{align-self:center;font-weight:900;color:#c2410c;font-size:1.1rem}
@media(max-width:700px){.iv2-arrow{transform:rotate(90deg);width:100%;text-align:center}}
.iv2-check{list-style:none;padding:0;margin:10px 0 4px}
.iv2-check li{position:relative;padding:.35rem .5rem .35rem 1.9rem;border-bottom:1px solid #f1f5f9;line-height:1.45}
.iv2-check li:before{content:'☐';position:absolute;inset-inline-start:.4rem;top:.3rem;color:#c2410c;font-weight:900}
.iv2-note{font-size:.82rem;color:#64748b;font-style:italic;margin:6px 0 0}
table.iv2-table{width:100%;border-collapse:collapse;background:#fff;border-radius:8px;overflow:hidden;box-shadow:0 1px 3px rgba(0,0,0,.1)}
table.iv2-table th{background:#e88800;color:#fff;padding:10px;text-align:left}
table.iv2-table td{padding:9px 10px;border-top:1px solid #f1f5f9;vertical-align:top}
.iv2-table-wrap{overflow-x:auto}
.iv2-h2{font-size:1.25rem;font-weight:800;color:#0f172a;margin:28px 0 10px}
article h1{font-weight:900!important;letter-spacing:-.02em}
article h2{font-weight:800!important}
article h3{font-weight:700!important}
.iv2-cta{background:linear-gradient(135deg,#fff7ed,#ffedd5);border:1px solid #fed7aa;border-radius:16px;padding:22px 20px;margin:30px 0 8px;text-align:center}
.iv2-cta h2{font-size:1.25rem;font-weight:800;color:#0f172a;margin:0 0 8px}
.iv2-cta p{color:#475569;line-height:1.55;margin:0 auto 14px;max-width:640px}
.iv2-cta-btns{display:flex;flex-wrap:wrap;gap:10px;justify-content:center}
.iv2-btn{display:inline-flex;align-items:center;gap:8px;font-weight:700;padding:11px 22px;border-radius:999px;text-decoration:none;transition:background .15s}
.iv2-btn-tg{background:#e88800;color:#fff;box-shadow:0 2px 8px rgba(232,136,0,.35)}
.iv2-btn-tg:hover{background:#c47000;color:#fff}
.iv2-btn-wa{background:#fff;color:#1f2937;border:1px solid #cbd5e1}
.iv2-btn-wa:hover{background:#f8fafc;color:#1f2937}
.iv2-related{margin:22px 0 2px}
.iv2-related ul{list-style:none;padding:0;margin:8px 0 0;display:grid;gap:8px}
.iv2-related li{background:#fff;border:1px solid #e2e8f0;border-radius:10px;padding:10px 14px}
.iv2-related a{color:#b45309;font-weight:700;text-decoration:none}
.iv2-related a:hover{text-decoration:underline}
main#content a, article a{color:#b45309}
main#content a:hover, article a:hover{color:#9a3412}
.toc{background:linear-gradient(135deg,#fff7ed,#ffffff);border:1px solid #fed7aa;border-inline-start:5px solid #e88800;border-radius:14px;padding:16px 18px 14px;margin:14px 0 20px;box-shadow:0 2px 10px rgba(154,52,18,.08)}
.toc h2{font-size:1.08rem!important;font-weight:900;color:#9a3412;margin:0 0 10px;letter-spacing:.01em}
.toc ul{list-style:none;counter-reset:tocn;padding:0;margin:0;display:flex;flex-wrap:wrap;gap:7px}
.toc li{counter-increment:tocn}
.toc li a{display:inline-flex;align-items:center;gap:7px;background:#fff;border:1px solid #fed7aa;color:#7c2d12;font-weight:700;font-size:.86rem;text-decoration:none;padding:6px 12px 6px 8px;border-radius:999px;transition:all .15s;line-height:1.3}
.toc li a:before{content:counter(tocn);display:inline-flex;align-items:center;justify-content:center;min-width:20px;height:20px;border-radius:999px;background:#e88800;color:#fff;font-size:.72rem;font-weight:900;padding:0 5px}
.toc li a:hover{background:#ffedd5;border-color:#fdba74;color:#9a3412;transform:translateY(-1px)}
.toc li a:focus-visible{outline:2px solid #e88800;outline-offset:2px}
.toc li a.is-active{background:#e88800 !important;color:#fff !important;border-color:#c2410c !important}
.toc li a.is-active:before{background:#fff;color:#c2410c}
@media(max-width:640px){.toc ul{flex-direction:column;gap:6px}.toc li a{width:100%}}
/* Right-column TOC layout (like 4-20 aside.toc-d): desktop >=1024px two columns */
.bs-layout{display:block}
@media(min-width:1024px){
 .bs-layout{display:grid;grid-template-columns:minmax(0,1fr) 280px;gap:28px;align-items:start;max-width:1280px;margin:0 auto}
 .bs-layout>.bs-maincol{min-width:0}.bs-layout>.bs-maincol>article{min-width:0}
 .toc-col{position:sticky;top:120px;align-self:start;height:fit-content;max-height:calc(100vh - 144px);overflow-y:auto;margin-top:150px}
 .toc-col .toc{margin:0}
 .bs-layout>.bs-maincol{grid-column:1}.bs-layout>.toc-col{grid-column:2;width:280px;justify-self:start}
 .toc-col .toc ul{flex-direction:column;flex-wrap:nowrap;gap:6px}
 .toc-col .toc li a{width:100%;box-sizing:border-box}
}
@media(max-width:1023px){.toc-col{display:contents}.toc-col .toc{margin:14px 0 20px}}
.bs-related-full{max-width:1280px;margin:6px auto 34px;padding:0 15px;box-sizing:border-box}
.bs-related-full .iv2-related{margin:0}
.bs-faq-full{max-width:1280px;margin:6px auto 10px;padding:0 15px;box-sizing:border-box}.bs-faq-full .faq-section{max-width:none !important;width:100%}
@media(min-width:1024px){.bs-related-full{grid-column:1 / -1}.bs-faq-full{grid-column:1 / -1;max-width:none;margin:6px 0 10px;padding:0}}
</style>"""


TOC_CSS = """<style>
.toc{background:rgba(255,255,255,.72);backdrop-filter:blur(6px);border:1px solid rgba(254,215,170,.75);border-inline-start:4px solid rgba(232,136,0,.85);border-radius:12px;padding:10px 12px 9px;margin:12px 0 18px;box-shadow:0 1px 6px rgba(154,52,18,.05)}
.toc h2{font-size:.82rem!important;font-weight:800;color:#9a3412;margin:0 0 7px;letter-spacing:.02em;text-transform:uppercase;opacity:.85}
.toc ul{list-style:none;counter-reset:tocn;padding:0;margin:0;display:flex;flex-wrap:wrap;gap:5px}
.toc li{counter-increment:tocn}
.toc li a{display:inline-flex;align-items:center;gap:6px;background:rgba(255,255,255,.55);border:1px solid rgba(254,215,170,.8);color:#7c2d12;font-weight:600;font-size:.78rem;text-decoration:none;padding:4px 10px 4px 6px;border-radius:999px;transition:all .15s;line-height:1.25}
.toc li a:before{content:counter(tocn);display:inline-flex;align-items:center;justify-content:center;min-width:17px;height:17px;border-radius:999px;background:rgba(232,136,0,.85);color:#fff;font-size:.66rem;font-weight:800;padding:0 4px}
.toc li a:hover{background:rgba(255,237,213,.85);border-color:#fdba74;color:#9a3412}
.toc li a:focus-visible{outline:2px solid #e88800;outline-offset:2px}
.toc li a.is-active{background:rgba(232,136,0,.92) !important;color:#fff !important;border-color:rgba(194,65,12,.9) !important}
.toc li a.is-active:before{background:#fff;color:#c2410c}
@media(max-width:640px){.toc ul{flex-direction:column;gap:5px}.toc li a{width:100%}}
/* Right-column TOC layout (like 4-20 aside.toc-d): desktop >=1024px two columns */
.bs-layout{display:block}
@media(min-width:1024px){
 .bs-layout{display:grid;grid-template-columns:minmax(0,1fr) 280px;gap:28px;align-items:start;max-width:1280px;margin:0 auto}
 .bs-layout>.bs-maincol{min-width:0}.bs-layout>.bs-maincol>article{min-width:0}
 .toc-col{position:sticky;top:120px;align-self:start;height:fit-content;max-height:calc(100vh - 144px);overflow-y:auto;margin-top:150px}
 .toc-col .toc{margin:0}
 .bs-layout>.toc-col{width:280px}
 .bs-layout>.bs-maincol{grid-column:1}.bs-layout>.toc-col{grid-column:2;width:280px;justify-self:start}
 .bs-related-full{grid-column:1 / -1}
 .bs-faq-full{grid-column:1 / -1;max-width:none;margin:6px 0 10px;padding:0}
}
@media(max-width:1023px){.toc-col{display:contents}.toc-col .toc{margin:12px 0 18px}}
.bs-related-full{max-width:1280px;margin:6px auto 34px;padding:0 15px;box-sizing:border-box}
.bs-related-full .iv2-related{margin:0}
.bs-faq-full{max-width:1280px;margin:6px auto 10px;padding:0 15px;box-sizing:border-box}
.bs-faq-full .faq-section{max-width:none !important;width:100%}
</style>"""


def _iv2(src, jpg, alt, caption=None, cls="iv2-hero-img", eager=False):
    im = {"src": src, "jpg": jpg, "alt": alt}
    pic = render_picture(im, css_class=cls, loading=("eager" if eager else "lazy"), eager=eager)
    cap = f'<figcaption class="iv2-cap">{esc(caption)}</figcaption>' if caption else ""
    return f'<figure class="iv2-hero">{pic}{cap}</figure>'


def render_iv2_stats(data, ui, lang):
    stats = data.get("stats") or []
    if not stats:
        return []
    out = [f'<h2 class="iv2-h2">{esc(ui.get("stats_t", "Key figures"))}</h2>', '<div class="iv2-stats">']
    for st in stats:
        v = st.get("v", "")
        k = st.get("k", "")
        out.append(f'<div class="iv2-stat"><div class="iv2-stat-v">{esc(v)}</div><div class="iv2-stat-k">{esc(k)}</div></div>')
    out.append("</div>")
    return out


def render_iv2_steps(data, ui, lang):
    steps = data.get("steps") or []
    if not steps:
        return []
    out = [f'<h2 class="iv2-h2">{esc(ui.get("steps_t", "How it works"))}</h2>', '<div class="iv2-steps">']
    for i, st in enumerate(steps, 1):
        if i > 1:
            out.append('<div class="iv2-arrow" aria-hidden="true">→</div>')
        t = st.get("t", "")
        d = st.get("d", "")
        out.append(f'<div class="iv2-step"><div class="iv2-step-n">{i}.</div><div class="iv2-step-t">{esc(t)}</div><div class="iv2-step-d">{esc(d)}</div></div>')
    out.append("</div>")
    return out


def render_iv2_checklist(data, ui, lang):
    items = data.get("checklist") or []
    if not items:
        return []
    out = [f'<h2 class="iv2-h2">{esc(ui.get("check_t", "Checklist"))}</h2>', '<ul class="iv2-check">']
    for it in items:
        out.append(f"<li>{esc(it)}</li>")
    out.append("</ul>")
    return out


def render_iv2_prices(data, ui, lang):
    pr = data.get("prices") or {}
    rows = pr.get("rows") or []
    if not rows:
        return []
    head = pr.get("head") or []
    caption = pr.get("caption") or ui.get("price_t", "Prices & fees")
    out = [f'<h2 class="iv2-h2">{esc(caption)}</h2>', '<div class="iv2-table-wrap"><table class="iv2-table">']
    if head:
        out.append("<thead><tr>" + "".join(f"<th>{esc(h)}</th>" for h in head) + "</tr></thead>")
    out.append("<tbody>")
    for row in rows:
        out.append("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in row) + "</tr>")
    out.append("</tbody></table></div>")
    note = pr.get("note") or ui.get("prices_note", "")
    if note:
        out.append(f'<p class="iv2-note">{esc(note)}</p>')
    return out


def render_article(data, lang, rel):
    ui = UI[lang]
    out = ['<div class="wrap" style="padding: 30px 15px; text-align: left; width: 100%; box-sizing: border-box;">']
    if slug_of(rel) != "info":
        if data.get("breadcrumbs"):
            _home = {"en": "Home", "ru": "Главная", "th": "หน้าหลัก", "he": "דף הבית"}.get(lang, "Home")
            _depth = len([x for x in str(Path(rel).parent).split("/") if x and x != "."])
            _pad = "../" * max(1, _depth)
            out.append(
                f'<nav class="breadcrumbs" aria-label="Breadcrumb" style="font-size:13px;margin:0 0 14px;color:#595959">'
                f'<a href="{_pad}">{esc(_home)}</a> › <a href="../">{esc(ui["hub"])}</a> › '
                f'<span aria-current="page">{esc(data["h1"])}</span></nav>'
            )
        else:
            out.append('<div class="mb-6"><a href="../" class="text-xs font-bold hover:underline" style="color:#b45309">← ' + esc(ui["hub"]) + "</a></div>")
    out.append('<article class="bg-white rounded-3xl border border-slate-200 shadow-sm p-8 sm:p-12 mb-10">')
    _pill = {'en':'Koh Phangan Verified Service','ru':'Проверено на Ко Пангане','th':'บริการยืนยันแล้วที่เกาะพะงัน','he':'שירות מאומת בקו פנגן'}.get(lang,'Koh Phangan Verified Service')
    out.append(f'<div class="hero-pill"><span class="pulse-dot"></span> {esc(_pill)}</div>')
    out.append(f'<h1 class="gradient-h1" style="font-size:2rem;font-weight:900;letter-spacing:-.02em;line-height:1.15;margin:0 0 14px">{esc(data["h1"])}</h1>')
    _is_ps = slug_of(rel) == "party-schedule"
    if _is_ps:
        out.extend(render_ps_hero(data))
    elif data.get("hero_image"):
        _him = data["hero_image"]
        out.append(INFO_V2_CSS)
        out.append(_iv2(_him.get("src", ""), _him.get("jpg", ""), _him.get("alt", ""), _him.get("caption"), eager=True))
    out.append('<div class="direct-answer-box">')
    out.append(f'<h2 style="font-size:1.05rem;font-weight:800;color:#0f5f96;margin:0 0 6px">⚡ {esc(ui["direct"])}</h2>')
    for para in data.get("direct_answer", []):
        out.append(f'<p style="margin:0 0 8px">{esc(para)}</p>')
    out.append("</div>")
    _iv2_on = (not _is_ps) and any(data.get(k) for k in ("stats", "steps", "checklist", "prices", "gallery"))
    if _iv2_on and not data.get("hero_image"):
        out.append(INFO_V2_CSS)
    # TOC (rendered into right column on desktop via _toc_html; see layout wrapper at end)
    _toc_out = []
    if data.get("sections") or data.get("weekly_schedule") or data.get("venues") or data.get("festivals") or data.get("east_coast") or _iv2_on:
        _toc_out.append(TOC_CSS)
        _toc_out.append(f'<nav class="toc" aria-label="{esc(ui["toc"])}"><h2>{esc(ui["toc"])}</h2><ul>')
        if data.get("weekly_schedule"):
            _toc_out.append(f'<li><a href="#ps-weekly">{esc(ui["weekly_t"])}</a></li>')
        if data.get("venues"):
            _toc_out.append(f'<li><a href="#ps-venues">{esc(ui["venues_t"])}</a></li>')
        if data.get("festivals"):
            _toc_out.append(f'<li><a href="#ps-festivals">{esc(ui["festivals_t"])}</a></li>')
        if data.get("east_coast"):
            _toc_out.append(f'<li><a href="#ps-east">{esc(ui["east_t"])}</a></li>')
        if _iv2_on:
            if data.get("stats"):
                _toc_out.append(f'<li><a href="#iv2-stats">{esc(ui.get("stats_t", "Key figures"))}</a></li>')
            if data.get("prices"):
                _toc_out.append(f'<li><a href="#iv2-prices">{esc(ui.get("price_t", "Prices & fees"))}</a></li>')
            if data.get("steps"):
                _toc_out.append(f'<li><a href="#iv2-steps">{esc(ui.get("steps_t", "How it works"))}</a></li>')
        
    # Inject live rain radar for weather page
    if slug_of(rel) == "weather":
        out.append("""<div class="weather-radar-container my-6" style="border-radius: 16px; overflow: hidden; border: 1px solid #e2e8f0; background: #f8fafc; padding: 16px;">
  <h3 style="margin-top: 0; margin-bottom: 12px; font-size: 18px; font-weight: 700; color: #1e293b;">🛰️ Live Rain Radar & Precipitation Map</h3>
  <p style="font-size: 14px; color: #64748b; margin-bottom: 12px;">Real-time rain radar for Koh Phangan and the Gulf of Thailand powered by RainViewer.</p>
  <div style="position: relative; width: 100%; min-height: 22rem;">
    <iframe src="https://www.rainviewer.com/map.html?loc=9.74,100.03,8&oCS=1&oAP=0&c=3&o=83&lm=1&layer=radar&sm=1&sn=1" title="Live rain radar map of Koh Phangan" loading="eager" referrerpolicy="strict-origin-when-cross-origin" allow="fullscreen" class="block w-full border-0 rounded-xl" style="height:min(34rem, 56svh); min-height:22rem;"></iframe>
  </div>
</div>""")

    for i, s in enumerate(data.get("sections", []), 1):
            _toc_out.append(f'<li><a href="#s{i}">{esc(s["h2"])}</a></li>')
        if _iv2_on and data.get("checklist"):
            _toc_out.append(f'<li><a href="#iv2-checklist">{esc(ui.get("check_t", "Checklist"))}</a></li>')
        _toc_out.append("</ul>")
        _toc_out.append("</nav>")
        _toc_out.append("""<script>(function(){var links=[].slice.call(document.querySelectorAll('nav.toc a[href^="#"]'));if(!links.length)return;var map={};links.forEach(function(a){map[a.getAttribute('href').slice(1)]=a;});var secs=Object.keys(map).map(function(id){return document.getElementById(id);}).filter(Boolean);function setActive(id){links.forEach(function(a){a.classList.remove('is-active');a.removeAttribute('aria-current');});var a=map[id];if(a){a.classList.add('is-active');a.setAttribute('aria-current','true');}}if(!('IntersectionObserver' in window)){window.addEventListener('scroll',function(){var y=scrollY+160,cur=null;secs.forEach(function(s){if(s.getBoundingClientRect().top+scrollY<=y)cur=s.id;});if(cur)setActive(cur);},{passive:true});return;}var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)setActive(e.target.id);});},{rootMargin:'-120px 0px -55% 0px',threshold:0});secs.forEach(function(s){io.observe(s);});})();</script>""")
    # party-schedule visual gallery: schematic month map right after TOC, before the weekly grid
    if _is_ps:
        out.append(PS_V2_CSS)
        out.extend(render_ps_gallery(data))
    elif data.get("gallery"):
        out.extend(render_ps_gallery(data))
    if _iv2_on:
        if data.get("stats"):
            out.append('<section id="iv2-stats">')
            out.extend(render_iv2_stats(data, ui, lang))
            out.append("</section>")
        if data.get("prices"):
            out.append('<section id="iv2-prices">')
            out.extend(render_iv2_prices(data, ui, lang))
            out.append("</section>")
        if data.get("steps"):
            out.append('<section id="iv2-steps">')
            out.extend(render_iv2_steps(data, ui, lang))
            out.append("</section>")
    # party-schedule style extended blocks (optional; backward compatible)
    out.extend(render_weekly(data, lang, v2=_is_ps))
    out.extend(render_cards(data.get("venues"), lang, "ps-venues", "venues_t", v2=_is_ps))
    out.extend(render_cards(data.get("festivals"), lang, "ps-festivals", "festivals_t", v2=_is_ps))
    if _is_ps:
        out.extend(render_east(data, lang))
        if data.get("calendar_note"):
            out.append(f'<p class="ps-note ps-cal-note">{esc(data["calendar_note"])}</p>')
        _v2_table = data.get("table")
        if _v2_table:
            out.append(f'<section id="ps-prices"><h2 class="text-xl font-bold text-slate-900 mt-10 mb-3">{esc(_v2_table.get("caption") or ui["table"])}</h2>')
            out.append('<div class="psv-table-wrap"><table class="psv-table">')
            out.append('<thead><tr>')
            for h in _v2_table["head"]:
                out.append(f'<th>{esc(h)}</th>')
            out.append("</tr></thead><tbody>")
            for row in _v2_table["rows"]:
                out.append("<tr>" + "".join(f'<td>{esc(c)}</td>' for c in row) + "</tr>")
            out.append("</tbody></table></div></section>")
    else:
        out.extend(render_east(data, lang))
    if not _is_ps and data.get("calendar_note"):
        out.append(f'<p class="ps-note ps-cal-note">{esc(data["calendar_note"])}</p>')
    img_i = 0
    images = data.get("images", [])
    
    # Inject live rain radar for weather page
    if slug_of(rel) == "weather":
        out.append("""<div class="weather-radar-container my-6" style="border-radius: 16px; overflow: hidden; border: 1px solid #e2e8f0; background: #f8fafc; padding: 16px;">
  <h3 style="margin-top: 0; margin-bottom: 12px; font-size: 18px; font-weight: 700; color: #1e293b;">🛰️ Live Rain Radar & Precipitation Map</h3>
  <p style="font-size: 14px; color: #64748b; margin-bottom: 12px;">Real-time rain radar for Koh Phangan and the Gulf of Thailand powered by RainViewer.</p>
  <div style="position: relative; width: 100%; min-height: 22rem;">
    <iframe src="https://www.rainviewer.com/map.html?loc=9.74,100.03,8&oCS=1&oAP=0&c=3&o=83&lm=1&layer=radar&sm=1&sn=1" title="Live rain radar map of Koh Phangan" loading="eager" referrerpolicy="strict-origin-when-cross-origin" allow="fullscreen" class="block w-full border-0 rounded-xl" style="height:min(34rem, 56svh); min-height:22rem;"></iframe>
  </div>
</div>""")

    for i, s in enumerate(data.get("sections", []), 1):
        out.append(f'<section id="s{i}"><h2 class="text-xl font-bold text-slate-900 mt-8 mb-3">{esc(s["h2"])}</h2>')
        _html_blocks = s.get("html_blocks") or []
        for para in s.get("paras", []):
            # Trusted first-party HTML blocks in JSON render raw; normal paras stay escaped.
            if isinstance(para, str) and para.lstrip().startswith("<") and ("chart-bars" in para or "switchChart" in para or "bs-chart-wrap" in para or "bs-bars" in para or "bsSwitchChart" in para or "Monthly price matrix" in para or "Матрица цен по месяцам" in para or "ตารางราคาแยกตามเดือน" in para or "מטריצת מחירים לפי חודש" in para):
                out.append(para)
            else:
                out.append(f'<p class="text-slate-700 leading-relaxed mb-4">{esc(para)}</p>')
        for _hb in _html_blocks:
            out.append(_hb)
        for sub in s.get("h3s", []):
            out.append(f'<h3 class="text-lg font-bold text-slate-900 mt-6 mb-2">{esc(sub["h3"])}</h3>')
            for para in sub.get("paras", []):
                out.append(f'<p class="text-slate-700 leading-relaxed mb-4">{esc(para)}</p>')
            if sub.get("bullets"):
                out.append('<ul class="list-disc pl-5 space-y-2 mb-4">')
                for b in sub["bullets"]:
                    out.append(f"<li>{esc(b)}</li>")
                out.append("</ul>")
        if img_i < len(images):
            im = images[img_i]; img_i += 1
            out.append(f'<figure class="my-6"><img src="{esc(im["src"])}" alt="{esc(im.get("alt",""))}" loading="lazy" style="width:100%;height:auto;border-radius:12px;">')
            if im.get("caption"):
                out.append(f'<figcaption style="font-size:.85rem;color:#64748b;margin-top:.4rem">{esc(im["caption"])}</figcaption>')
            out.append("</figure>")
        out.append("</section>")
    if _iv2_on and data.get("checklist"):
        out.append('<section id="iv2-checklist">')
        out.extend(render_iv2_checklist(data, ui, lang))
        out.append("</section>")
    table = data.get("table")
    if _is_ps and data.get("gallery"):
        # gallery already rendered after TOC; monthly schematic table follows sections (existing order preserved)
        pass
    if table and not _is_ps:
        out.append(f'<h2 class="text-xl font-bold text-slate-900 mt-10 mb-3">{esc(table.get("caption") or ui["table"])}</h2>')
        out.append('<div style="overflow-x:auto"><table style="width:100%;border-collapse:collapse;background:#fff;border-radius:8px;overflow:hidden;box-shadow:0 1px 3px rgba(0,0,0,.1)">')
        out.append('<thead><tr style="background:#e88800;color:#fff">')
        for h in table["head"]:
            out.append(f'<th style="padding:10px;text-align:left">{esc(h)}</th>')
        out.append("</tr></thead><tbody>")
        for row in table["rows"]:
            out.append("<tr>" + "".join(f'<td style="padding:9px 10px;border-top:1px solid #f1f5f9">{esc(c)}</td>' for c in row) + "</tr>")
        out.append("</tbody></table></div>")
    faq = data.get("faq", [])
    _faq_out = []
    if faq:
        _faq_out.append('<section class="faq-section">')
        _faq_out.append(f'<h2 class="text-xl font-bold text-slate-900 mt-10 mb-3">{esc(ui["faq"])}</h2>')
        for item in faq:
            _faq_out.append(f'<details class="faq-details"><summary><span class="faq-q-text">{esc(item["q"])}</span></summary><div class="faq-answer"><p>{esc(item["a"])}</p></div></details>')
        _faq_out.append("</section>")
    # Sources block (Kim 2026-12-11 #29962/#30096): every info article cites 4-5 checked sources.
    _sources = data.get("sources") or []
    if _sources:
        out.append('<section class="iv2-sources">')
        out.append(f'<h2 class="text-xl font-bold text-slate-900 mt-10 mb-2">{esc(ui.get("sources_t", "Sources"))}</h2>')
        if ui.get("sources_intro"):
            out.append(f'<p class="text-slate-600 text-sm mb-3">{esc(ui["sources_intro"])}</p>')
        out.append('<ul class="list-disc pl-5 space-y-1 text-sm">')
        for s in _sources:
            _u = s.get("url", "")
            _t = s.get("title", _u)
            _p = s.get("publisher", "")
            _lab = _t + (f" — {esc(_p)}" if _p else "")
            out.append(f'<li><a href="{esc(_u)}" target="_blank" rel="noopener nofollow">{_lab}</a></li>')
        out.append("</ul></section>")
    # CTA
    cta_t, cta_b, cta_btn, cta_wa = CTA[lang]
    out.append(INFO_V2_CSS)
    out.append('<div class="iv2-cta">')
    out.append(f'<h2>{esc(cta_t)}</h2>')
    out.append(f'<p>{esc(cta_b)}</p>')
    out.append('<div class="iv2-cta-btns">')
    out.append(f'<a class="iv2-btn iv2-btn-tg" href="https://t.me/BroService_kpg_bot" target="_blank" rel="noopener">✈️ {esc(cta_btn)} @BroService_kpg_bot</a>')
    out.append(f'<a class="iv2-btn iv2-btn-wa" href="https://wa.me/+66808705704" target="_blank" rel="noopener">{esc(cta_wa)}</a>')
    out.append("</div></div>")
    related = data.get("related", [])
    _related_out = []
    if related:
        _related_out.append(f'<div class="iv2-related"><h2 style="font-size:1.15rem;font-weight:900;color:#0f172a;margin:0 0 12px">{esc(ui["related"])}</h2><ul>')
        for r in related:
            _related_out.append(f'<li><a href="{esc(r["href"])}">{esc(r["label"])}</a></li>')
        _related_out.append("</ul></div>")
    out.append("</article></div>")
    _body = "\n".join(out)
    if _toc_out:
        _toc_html = "\n".join(_toc_out)
        # _body ends with </article></div> (wrap closed). Template closes maincol, then aside sibling, then layout.
        _rel_html = ("\n".join(_related_out) if _related_out else "")
        _faq_html = ("\n".join(_faq_out) if _faq_out else "")
        _full = ""
        if _faq_html: _full += f'<div class="bs-faq-full">{_faq_html}</div>'
        if _rel_html: _full += f'<div class="bs-related-full">{_rel_html}</div>'
        return f'<div class="bs-layout"><div class="bs-maincol">{_body}</div><aside class="toc-col">{_toc_html}</aside>{_full}</div>'
    return _body + ("\n".join(_faq_out) if _faq_out else "") + ("\n".join(_related_out) if _related_out else "")


def faq_jsonld(faq):
    if not faq:
        return ""
    entities = []
    for item in faq:
        entities.append({"@type": "Question", "name": item["q"], "acceptedAnswer": {"@type": "Answer", "text": item["a"]}})
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": entities}, ensure_ascii=False) + "</script>\n"


def article_jsonld(data, rel, lang):
    canon = DOMAIN + url_path(rel)
    obj = {"@context": "https://schema.org", "@type": "Article", "headline": data["h1"], "description": data.get("description", ""), "inLanguage": lang, "mainEntityOfPage": {"@type": "WebPage", "@id": canon}, "author": {"@type": "Organization", "name": "BroService", "url": DOMAIN + "/"}}
    _cites = [{"@type": "WebPage", "name": s.get("title", ""), "url": s.get("url", "")} for s in (data.get("sources") or []) if s.get("url")]
    if _cites:
        obj["citation"] = _cites
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>\n"


def breadcrumb_jsonld(data, rel, lang):
    if not data.get("breadcrumbs"):
        return ""
    canon = DOMAIN + url_path(rel)
    hub = DOMAIN + ("/info/" if lang == "en" else f"/{lang}/info/")
    home_name = {"en": "Home", "ru": "Главная", "th": "หน้าหลัก", "he": "דף הבית"}.get(lang, "Home")
    hub_name = {"en": "Info Hub", "ru": "Инфо-хаб", "th": "ศูนย์ข้อมูล", "he": "מרכז מידע"}.get(lang, "Info Hub")
    items = [
        {"@type": "ListItem", "position": 1, "name": home_name, "item": DOMAIN + "/"},
        {"@type": "ListItem", "position": 2, "name": hub_name, "item": hub},
        {"@type": "ListItem", "position": 3, "name": data["h1"], "item": canon},
    ]
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}, ensure_ascii=False) + "</script>\n"


def normalize_relative_links(html_text, rel):
    """Fix relative links in the preserved root-authored chrome.

    The header/footer were authored for site-root pages, so links such as
    ``ac-service-koh-phangan/`` and ``./info/`` resolve incorrectly from
    ``info/<slug>/`` (they need two more ``../``) or from ``ru/info/<slug>/``
    (three).  Links inside the freshly rendered article (related guides such as
    ``../visa-assistance/``, hub back-link ``../``, TOC anchors, images) are
    already correct relative to the page and must NOT be re-anchored.  So this
    rewrites hrefs only inside <header> and <footer>, prefixing the missing
    number of ``../`` segments, and leaves everything else untouched.
    """
    page_dir = str(Path(rel).parent)  # e.g. info/visas or info
    depth = len([x for x in page_dir.split("/") if x and x != "."])
    if depth == 0:
        return html_text
    pad = "../" * depth

    def repl(m):
        quote, href = m.group(1), m.group(2)
        if href.startswith(("http", "//", "mailto:", "tel:", "data:", "javascript:", "#")):
            return m.group(0)
        clean = href
        while clean.startswith("../"):
            clean = clean[3:]
        if clean == ".":
            clean = ""
        elif clean.startswith("./"):
            clean = clean[2:]
        if clean.startswith("/"):
            return m.group(0)
        new_href = "./" if href == "./" else pad + clean
        return f'href={quote}{new_href}{quote}'

    def fix_block(block):
        return re.sub(r"href=([\"'])(.*?)\1", repl, block)

    html_text = re.sub(r"(<header\b.*?</header>)", lambda m: fix_block(m.group(1)), html_text, flags=re.S | re.I)
    html_text = re.sub(r"(<footer\b.*?</body>)", lambda m: fix_block(m.group(1)), html_text, flags=re.S | re.I)
    # Re-anchor asset URLs in freshly rendered article content by page depth.
    # Localized JSON assets are often written with EN depth (../../assets) but localized
    # pages live one level deeper (ru/info/<slug>/), so ../../assets resolves to /<lang>/assets (404).
    def _fix_asset_url(m):
        attr, quote, url = m.group(1), m.group(2), m.group(3)
        if url.startswith(("http", "//", "data:", "/")):
            return m.group(0)
        clean = url
        while clean.startswith("../"):
            clean = clean[3:]
        if clean.startswith("./"):
            clean = clean[2:]
        if not clean.startswith("assets/"):
            return m.group(0)
        return f"{attr}={quote}{pad}{clean}{quote}"
    html_text = re.sub(r"(src|srcset)=([\"'])([^\"']+)\2", lambda m: _fix_asset_url(m) if m.group(1) == "src" else m.group(0), html_text)
    # srcset may contain multiple URLs; normalize asset entries in srcset too.
    def _fix_srcset(m):
        quote, val = m.group(1), m.group(2)
        parts = []
        for part in val.split(","):
            item = part.strip()
            if not item:
                continue
            bits = item.split()
            u = bits[0]
            if u.startswith(("http", "//", "data:", "/")):
                parts.append(item); continue
            clean = u
            while clean.startswith("../"):
                clean = clean[3:]
            if clean.startswith("./"):
                clean = clean[2:]
            if clean.startswith("assets/"):
                bits[0] = pad + clean
                parts.append(" ".join(bits))
            else:
                parts.append(item)
        return f"srcset={quote}{', '.join(parts)}{quote}"
    html_text = re.sub(r"srcset=([\"'])([^\"']+)\1", _fix_srcset, html_text)
    return html_text


def dedupe_info_nav(header):
    """Keep exactly one /info/ item in desktop nav and in mobile drawer.

    The site-wide menu surgery (2026-12-09) put a single localized Info item
    into every header; generated info pages preserve header chrome verbatim,
    so guard here against any historical double-insert reappearing.
    """
    item_re = re.compile(r'<li[^>]*>\s*<a href="[^"]*/info/"[^>]*>.*?</a>\s*</li>', re.I | re.S)
    def _dedup(seg):
        state = {"seen": False}
        def repl(m):
            if not state["seen"]:
                state["seen"] = True
                return m.group(0)
            return ""
        return item_re.sub(repl, seg)
    navm = re.search(r'<nav\b.*?</nav>', header, re.S | re.I)
    if navm:
        header = header.replace(navm.group(0), _dedup(navm.group(0)), 1)
    drawm = re.search(r'<div class="mobile-drawer".*?</ul>', header, re.S | re.I)
    if drawm:
        header = header.replace(drawm.group(0), _dedup(drawm.group(0)), 1)
    return header

# ── EN chrome localization for non-EN info pages ─────────────────────────
# Header/footer chrome is copied verbatim from the current page file, which
# was authored in EN. For RU/TH/HE info pages this left the whole header/footer
# in English (audit 1C, 2026-12-09). The mapping below localizes the fixed EN
# chrome strings per language at rebuild time. Service pages already carry
# their own localized chrome and are not built by this script. Applied only
# inside <header>...</header> and <footer>...</body> blocks, never to <main>.
CHROME_I18N = {
    "ru": {
        "One local team. Every everyday job. Done right.": "Одна местная команда. Все бытовые задачи. Качественно и быстро.",
        "Your Local Service Team on Koh Phangan.": "Ваша местная служба сервиса на Ко Пхангане.",
        "🏠 Services": "🏠 Услуги",
        "📖 Info": "📖 Инфо",
        "🚰 Water": "🚰 Вода",
        "🛵 Bike": "🛵 Байк",
        "🧹 Cleaning": "🧹 Уборка",
        "❄️ AC": "❄️ Кондиционер",
        "🔧 Plumber": "🔧 Сантехник",
        "⚡ Electric": "⚡ Электрик",
        "🔨 Handyman": "🔨 Мастер",
        "✉️ Contacts": "✉️ Контакты",
        "🚰 Water Delivery": "🚰 Доставка воды",
        "🔧 Plumber": "🔧 Сантехник",
        "❄️ AC Service": "❄️ Кондиционеры",
        "🛵 Bike Service": "🛵 Байк-сервис",
        "🌸 Flower Delivery": "🌸 Доставка цветов",
        ">Services<": ">Услуги<",
        ">Contact<": ">Контакты<",
        "📋 Contact page": "📋 Контакты",
        ">Info<": ">Инфо<",
        ">Services<": ">Услуги<",
        ">Contacts<": ">Контакты<",
        "🗺️ Sitemap": "🗺️ Карта сайта",
        "⚡ Available 8AM-8PM": "⚡ Работаем 8:00–20:00",
        "🌴 Koh Phangan, Thailand": "🌴 Ко Пханган, Таиланд",
        "Areas We Serve": "Районы обслуживания",
        "· All rights reserved": "· Все права защищены",
    },
    "th": {
        "One local team. Every everyday job. Done right.": "ทีมท้องถิ่นเดียว จบทุกงานในบ้าน ทำได้ดีและรวดเร็ว",
        "Your Local Service Team on Koh Phangan.": "ทีมบริการท้องถิ่นบนเกาะพะงัน",
        "🏠 Services": "🏠 บริการ",
        "📖 Info": "📖 ข้อมูล",
        "🚰 Water": "🚰 น้ำดื่ม",
        "🛵 Bike": "🛵 มอเตอร์ไซค์",
        "🧹 Cleaning": "🧹 ทำความสะอาด",
        "❄️ AC": "❄️ แอร์",
        "🔧 Plumber": "🔧 ช่างประปา",
        "⚡ Electric": "⚡ ช่างไฟ",
        "🔨 Handyman": "🔨 ช่างซ่อมทั่วไป",
        "✉️ Contacts": "✉️ ติดต่อ",
        "🚰 Water Delivery": "🚰 บริการส่งน้ำดื่ม",
        "❄️ AC Service": "❄️ บริการแอร์",
        "🛵 Bike Service": "🛵 บริการมอเตอร์ไซค์",
        "🌸 Flower Delivery": "🌸 บริการส่งดอกไม้",
        ">Services<": ">บริการ<",
        ">Contact<": ">ติดต่อ<",
        "📋 Contact page": "ติดต่อ",
        ">Info<": ">ข้อมูล<",
        ">Contacts<": ">ติดต่อ<",
        "🗺️ Sitemap": "🗺️ แผนผังเว็บไซต์",
        "⚡ Available 8AM-8PM": "⚡ เปิดบริการ 8:00–20:00 น.",
        "🌴 Koh Phangan, Thailand": "🌴 เกาะพะงัน ประเทศไทย",
        "Areas We Serve": "Areas",
        "· All rights reserved": "· สงวนลิขสิทธิ์",
    },
    "he": {
        "One local team. Every everyday job. Done right.": "צוות מקומי אחד. כל עבודות הבית. נעשה כמו שצריך.",
        "Your Local Service Team on Koh Phangan.": "צוות השירותים המקומי שלכם בקוה פנגן.",
        "🏠 Services": "🏠 שירותים",
        "📖 Info": "📖 מידע",
        "🚰 Water": "🚰 מים",
        "🛵 Bike": "🛵 אופנוע",
        "🧹 Cleaning": "🧹 ניקיון",
        "❄️ AC": "❄️ מיזוג",
        "🔧 Plumber": "🔧 אינסטלטור",
        "⚡ Electric": "⚡ חשמלאי",
        "🔨 Handyman": "🔨 הנדימן",
        "✉️ Contacts": "✉️ צור קשר",
        "🚰 Water Delivery": "🚰 אספקת מים",
        "❄️ AC Service": "❄️ שירות מיזוג אוויר",
        "🛵 Bike Service": "🛵 שירות אופנועים",
        "🌸 Flower Delivery": "🌸 משלוח פרחים",
        ">Services<": ">שירותים<",
        ">Contact<": ">צור קשר<",
        "📋 Contact page": "צור קשר",
        ">Info<": ">מידע<",
        ">Contacts<": ">צור קשר<",
        "🗺️ Sitemap": "🗺️ מפת האתר",
        "⚡ Available 8AM-8PM": "⚡ פתוח 8:00–20:00",
        "🌴 Koh Phangan, Thailand": "🌴 קוה פנגן, תאילנד",
        "Areas We Serve": "Areas",
        "· All rights reserved": "· כל הזכויות שמורות",
    },
}


def localize_chrome(block, lang):
    """Replace EN header/footer chrome strings with the lang versions."""
    mapping = CHROME_I18N.get(lang)
    if not mapping:
        return block
    for en in sorted(mapping, key=len, reverse=True):
        block = block.replace(en, mapping[en])
    return block


def rebuild(rel, data):
    path = ROOT / rel
    src = path.read_text(encoding="utf-8")
    lang = lang_of(rel)
    direction = ' dir="rtl"' if lang == "he" else ""
    # header + footer from the current file (verbatim chrome)
    hm = re.search(r"<header\b.*?</header>", src, re.S | re.I)
    fm = re.search(r"<footer\b.*?</body>", src, re.S | re.I)
    if not hm or not fm:
        raise ValueError(f"{rel}: chrome header/footer not found")
    header, footer = dedupe_info_nav(hm.group(0)), fm.group(0)
    header = localize_chrome(header, lang)
    footer = localize_chrome(footer, lang)
    slug = slug_of(rel)
    prefix = "" if lang == "en" else "/" + lang
    if slug == "info":
        hub_rel = "info/index.html" if lang == "en" else f"{lang}/info/index.html"
    else:
        hub_rel = f"info/{slug}/index.html" if lang == "en" else f"{lang}/info/{slug}/index.html"
    canon_path = url_path(hub_rel)
    canon = DOMAIN + canon_path
    alt_links = []
    for l in LANGS:
        p = "" if l == "en" else "/" + l
        dest = "/info/" if slug == "info" else f"/info/{slug}/"
        alt_links.append(f'<link rel="alternate" hreflang="{l}" href="{DOMAIN}{p}{dest}">')
    alt_links.append(f'<link rel="alternate" hreflang="x-default" href="{DOMAIN}{"/info/" if slug=="info" else f"/info/{slug}/"}">')
    # css assets are referenced relatively in the old files (e.g. ../../assets/...).
    # Keep them by reusing the first stylesheet <link>s / <style> already in head:
    head_old = re.search(r"<head>(.*?)</head>", src, re.S | re.I).group(1)
    style_match = re.search(r"<style>.*?</style>", head_old, re.S | re.I)
    style_block = style_match.group(0) if style_match else ""
    # append any further <style> blocks verbatim (hero/drawer styles etc.)
    _extra_styles = [m.group(0) for m in re.finditer(r"<style[^>]*>.*?</style>", head_old, re.S | re.I)]
    if len(_extra_styles) > 1:
        style_block = style_block + "\n" + "\n".join(_extra_styles[1:])
    # HEAD pages carry several <style> blocks AND a concatenated CSS
    # <link> chain; a regex that stops at the first ">" truncates the
    # chain and drops styles/scripts when re-saved. Preserve verbatim.
    _css_raw = "".join(re.findall(r'<link[^>]+rel="stylesheet"[^>]*?/>|<link[^>]+rel="stylesheet"[^>]*>', head_old))
    css_links = "".join(re.findall(r'<link[^>]+rel="stylesheet"[^>]*>', _css_raw)) if _css_raw else ""
    # styles: keep ALL <style> blocks in document order (was: first only)
    _all_styles = re.findall(r"<style[^>]*>.*?</style>", head_old, re.S | re.I)
    icon_link = "".join(re.findall(r'<link[^>]+rel="icon"[^>]*>', head_old))
    # Assets in the old <head> are relative to a different depth; re-anchor them.
    _depth = len([x for x in str(Path(rel).parent).split("/") if x and x != "."])
    _pad = "../" * _depth
    def _fix_asset(m):
        href = m.group(2)
        if href.startswith(("http", "//", "data:")):
            return m.group(0)
        clean = href
        while clean.startswith("../"):
            clean = clean[3:]
        if clean.startswith("./"):
            clean = clean[2:]
        return m.group(0).replace(href, _pad + clean, 1)
    css_links = re.sub(r"href=([\"\'])(.*?)\1", _fix_asset, css_links)
    icon_link = re.sub(r"href=([\"\'])(.*?)\1", _fix_asset, icon_link)
    generic_css = css_links or f'<link rel="stylesheet" href="{_pad}assets/css/common.css">'
    if "bs-advanced.css" not in generic_css:
        _chain = (
            f'<link rel="stylesheet" href="{_pad}assets/css/common-mobfix.css">'
            f'<link rel="stylesheet" href="{_pad}assets/css/bs-agency4.css">'
            f'<link rel="stylesheet" href="{_pad}assets/css/bs-420-features.css?v=20261211f2">'
            f'<link rel="stylesheet" href="{_pad}assets/css/bs-container-fix.css">'
            f'<link rel="stylesheet" href="{_pad}assets/css/bs-mainbg.css">'
            f'<link rel="stylesheet" href="{_pad}assets/css/bs-typography-polish.css">'
            f'<link rel="stylesheet" href="{_pad}bs-advanced.css?v=20261212c">'
        )
        generic_css = _chain
    hub_path = "/ru/info/" if lang == "ru" else "/th/info/" if lang == "th" else "/he/info/" if lang == "he" else "/info/"
    _og_src = ""
    if data.get("hero_image"):
        _og_src = data["hero_image"].get("src", "") or ""
    if not _og_src and data.get("images"):
        _og_src = data["images"][0].get("src", "") or ""
    if _og_src.startswith(("http://", "https://")):
        og_image = _og_src
    elif _og_src:
        _base = url_path(rel)
        _parts = [x for x in _base.split("/") if x]
        for _seg in _og_src.split("/"):
            if _seg in ("", "."):
                continue
            elif _seg == "..":
                if _parts:
                    _parts.pop()
            else:
                _parts.append(_seg)
        og_image = "https://broservice.in.th/" + "/".join(_parts)
    else:
        og_image = "https://broservice.in.th/assets/images/hero.jpg"
    head = f"""<!DOCTYPE html>
<html lang="{lang}"{direction}>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=5.0">
<title>{esc(data['title'])}</title>
<meta name="description" content="{esc(data.get('description',''))}">
<meta name="robots" content="index,follow">
{icon_link}
{style_block}
{generic_css}
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{esc(data['title'])}">
<meta property="og:description" content="{esc(data.get('description',''))}">
<meta property="og:type" content="article">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{og_image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(data['title'])}">
<meta name="twitter:description" content="{esc(data.get('description',''))}">
<meta name="twitter:image" content="{og_image}">
{chr(10).join(alt_links)}
{article_jsonld(data, hub_rel, lang)}{faq_jsonld(data.get("faq", []))}{breadcrumb_jsonld(data, rel, lang)}</head>
<body>
"""
    # normalise language switch inside header: keep as-is (chrome has its own links)
    footer = footer.replace("</body>", f'<script src="{_pad}bs-advanced.js?v=20261212" defer></script>\n</body>', 1) if "bs-advanced.js" not in footer else footer
    doc = head + header + "\n<main id=\"content\">\n" + render_article(data, lang, rel) + "\n</main>\n" + footer
    doc = normalize_relative_links(doc, rel)
    _tw_cfg = "<script>tailwind.config = { corePlugins: { preflight: false } };</script>"
    if "cdn.tailwindcss.com" in doc and "preflight: false" not in doc:
        doc = doc.replace('<script src="https://cdn.tailwindcss.com/"></script>', '<script src="https://cdn.tailwindcss.com/"></script>\n' + _tw_cfg, 1)
    if not doc.rstrip().endswith("</html>"):
        doc = doc.rstrip() + "\n</html>\n"
    # Info Hub slug ("info"): the 40-card grid + bottom + filter JS live in
    # tools/infohub_block.html and are injected here so regeneration never
    # wipes them (wiped twice: audit-r2 generator, then e44b122 rebuild).
    # NOTE: since 2026-12-11 the LIVE hub is the REDESIGN built by
    # tools/build_info_hub.py (hero + search + filters + 40 cards, all 4 langs).
    # Do NOT run this builder on slug "info" — it overwrites the redesign with
    # the old text-sections version. The infohub_block.html injection below is
    # now only a safety net for the legacy design.
    if slug_of(rel) == "info" and 'id="infohub-grid"' not in doc:
        _block_file = ROOT / "tools" / "infohub_block.html"
        if _block_file.exists():
            _block = _block_file.read_text(encoding="utf-8")
            doc = doc.replace("</main>", _block + "\n</main>", 1)
    return doc


def load_data(rel):
    lang, slug = lang_of(rel), slug_of(rel)
    f = ROOT / "tools" / "info_content" / lang / f"{slug}.json"
    if not f.exists():
        return None
    return json.loads(f.read_text(encoding="utf-8"))


def check_page(rel, doc, data):
    problems = []
    w = main_words(doc, lang_of(rel))
    body = re.sub(r"<script.*?</script>|<style.*?</style>", "", doc, flags=re.S)
    if len(re.findall(r"<h1\b", body)) != 1:
        problems.append("h1 count != 1")
    if 'id="s1"' not in doc and data.get("sections"):
        problems.append("missing section anchors")
    for g in GENERIC:
        if g.lower() in html.unescape(re.sub(r"<[^>]+>", " ", body)).lower():
            problems.append(f"generic phrase present: {g[:40]}")
    # heading skips inside main
    m = re.search(r"<main\b[^>]*>(.*?)</main>", doc, re.S | re.I)
    lv = [int(x) for x in re.findall(r"<h([1-6])\b", m.group(1) if m else "")]
    if any(b - a > 1 for a, b in zip(lv, lv[1:])):
        problems.append(f"heading skip {lv[:12]}")
    return problems, w


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pages", nargs="*", default=[])
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--strict-min", type=int, default=1200)
    args = ap.parse_args()

    if args.all:
        pages = []
        for lang in LANGS:
            d = ROOT / "tools" / "info_content" / lang
            if d.exists():
                for f in sorted(d.glob("*.json")):
                    slug = f.stem
                    rel = f"info/{slug}/index.html" if lang == "en" else f"{lang}/info/{slug}/index.html"
                    if slug == "info":
                        rel = "info/index.html" if lang == "en" else f"{lang}/info/index.html"
                    pages.append(rel)
    else:
        pages = args.pages

    failures = 0
    for rel in pages:
        data = load_data(rel)
        if data is None:
            print(f"SKIP(no data) {rel}")
            failures += 1
            continue
        path = ROOT / rel
        if not path.exists():
            print(f"MISSING FILE {rel}")
            failures += 1
            continue
        doc = rebuild(rel, data)
        problems, words = check_page(rel, doc, data)
        floor = word_floor(rel, args.strict_min)
        status = "OK " if not problems and words >= floor else "FAIL"
        if problems or words < floor:
            failures += 1
        print(f"{status} {rel} words={words} problems={problems or '-'}")
        # link existence for related + images
        for r in data.get("related", []):
            href = r["href"]
            if href.startswith(("http", "mailto:", "tel:", "#")):
                continue
            target = (path.parent / href)
            fs = target / "index.html" if target.is_dir() or str(target).endswith(("/", "\\")) else target
            if not fs.exists():
                print(f"  BROKEN related {href} -> {fs}")
                failures += 1
        for im in data.get("images", []):
            src = im["src"]
            if src.startswith("http"):
                continue
            if not (ROOT / src.replace("../../", "", 1) if src.startswith("../../") else path.parent / src).exists() and not (ROOT / re.sub(r"^(\.\./)+", "", src)).exists():
                print(f"  IMAGE not found under root: {src}")
        if not args.check and not problems and words >= floor:
            path.write_text(doc, encoding="utf-8")
            print(f"  wrote {rel}")
    print("done, failures =", failures)
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Koh Phangan events collector (todo.today public REST API).
Fetches today's public listing, normalizes events, dedupes by id and saves JSON.
Usage: python3 tools/events_collector.py
"""
import json, datetime, os, sys, subprocess
API = "https://todo.today/api/todo-today/v1/events"
OUT = os.path.join(os.path.dirname(__file__), "..", "data", "events_koh_phangan.json")
UA = "Mozilla/5.0 (compatible; BroServiceEvents/1.0)"
def fetch(url):
    out = subprocess.check_output(["curl", "-s", "-L", "--max-time", "30", "-A", UA, "-H", "Accept: application/json", url])
    return json.loads(out.decode("utf-8"))
def norm(e):
    return {
        "id": e.get("id"), "name": e.get("name"), "creator": e.get("creator_name"),
        "slug": e.get("slug"), "url": e.get("link"), "image": e.get("image"),
        "date_label": e.get("display_date"), "start": e.get("start_time"), "end": e.get("end_time"),
        "venue": e.get("venue"), "area": e.get("area"), "map": e.get("google_map"),
        "price": e.get("price_label"), "label": e.get("label"), "category_id": e.get("category_id"),
        "recurring": e.get("recurring_label"),
    }
def main():
    data = fetch(API)
    seen = {}; total = 0
    for sec in data.get("sections", []):
        for e in sec.get("events", []):
            total += 1
            ev = norm(e)
            if "/koh-phangan/" not in (ev.get("url") or ""):
                continue
            if ev["id"] and ev["id"] not in seen: seen[ev["id"]] = ev
    payload = {"collected_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
               "source": "https://todo.today/koh-phangan/", "api": API,
               "source_date": data.get("target_date"), "counts": {"raw": total, "unique": len(seen),
               "today": data.get("today_count"), "tomorrow": data.get("tomorrow_count")},
               "events": list(seen.values())}
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(payload, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps(payload["counts"], ensure_ascii=False))
    print("saved", os.path.abspath(OUT), "events", len(seen))
if __name__ == "__main__": main()

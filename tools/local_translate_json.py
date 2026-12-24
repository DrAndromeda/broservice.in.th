#!/usr/bin/env python3
"""Translate BroService JSON content using a local Ollama model (no cloud tokens).
Usage: local_translate_json.py <in.json> <out.json> <en|ru|th|he> [model]
"""
import json, sys, time, urllib.request, re

SKIP_KEYS = {"id", "type", "kind", "slug", "img", "src", "og_image", "photo", "href", "file"}
LANGINFO = {
 "ru": ("Russian", "Russian (русский)", "DJ = диджей (никогда не «джей-дж»); dance music = танцевальная музыка; sound system = звуковая система; PA system = PA-система; subwoofer = сабвуфер; DJ controller = DJ-контроллер; mixer = микшер; active speaker = активная акустическая колонка; monitor = сценический монитор; DJ booth = DJ-стойка; villa = вилла; beach = пляж; venue = площадка/заведение; quote = смета/расчёт; Request a Quote = Запросить расчёт стоимости; Check Availability = Проверить доступность; info hub = инфо-хаб."),
 "th": ("Thai", "Thai (ภาษาไทย)", "DJ = ดีเจ; dance music = เพลงแดนซ์; sound system = ระบบเสียง; PA system = ระบบ PA; subwoofer = ซับวูฟเฟอร์; DJ controller = คอนโทรลเลอร์ดีเจ; mixer = มิกเซอร์; active speaker = ลำโพงแอคทีฟ; monitor = มอนิเตอร์; DJ booth = โต๊ะดีเจ; villa = วิลล่า; beach = ชายหาด; venue = สถานที่จัดงาน; Request a Quote = ขอใบเสนอราคา; Check Availability = ตรวจสอบคิวว่าง; info hub = ศูนย์ข้อมูล."),
 "he": ("Hebrew", "Hebrew (עברית)", "DJ = די-ג'יי; dance music = מוזיקת דאנס; sound system = מערכת סאונד; PA system = מערכת PA; subwoofer = סאבוופר; DJ controller = בקר DJ; mixer = מיקסר; active speaker = רמקול אקטיבי; monitor = מוניטור; DJ booth = עמדת DJ; villa = וילה; beach = חוף; venue = מקום האירוע; Request a Quote = בקשו הצעת מחיר; Check Availability = בדקו זמינות; info hub = מרכז מידע."),
}

def post_ollama(model, prompt, num_predict=3000, timeout=900):
    body = {"model": model, "prompt": prompt, "stream": False, "think": False, "format": "json", "options": {"num_predict": num_predict}}
    req = urllib.request.Request("http://127.0.0.1:11434/api/generate", data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    r = json.loads(urllib.request.urlopen(req, timeout=timeout).read())
    return r["response"]

def flatten(obj, out):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in SKIP_KEYS: continue
            if isinstance(v, str): out.append((obj, k, v))
            else: flatten(v, out)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            if isinstance(v, str): out.append((obj, i, v))
            else: flatten(v, out)

def translate_chunk(model, strings, lang, attempt=1):
    name, native, gloss = LANGINFO[lang]
    prompt = (f"You are a professional translator for a Koh Phangan services website. Translate each string in this JSON array from English into {name}. "
              f"Rules: return ONLY a JSON object with one key \"translations\" whose value is an array of translated strings, same order and same count. "
              f"Keep numbers, currencies (THB), brand names, proper nouns, URLs and handles unchanged. Do not add explanations. "
              f"Glossary: {gloss}\n"
              f"Strings: {json.dumps(strings, ensure_ascii=False)}")
    txt = post_ollama(model, prompt, num_predict=max(2500, 120 * len(strings)))
    try:
        d = json.loads(txt)
        if isinstance(d, dict):
            arr = d.get("translations") or d.get("translated") or next((v for v in d.values() if isinstance(v, list)), None)
        else:
            arr = d
        if isinstance(arr, list) and len(arr) == len(strings):
            return [str(x) for x in arr]
    except Exception as e:
        pass
    if len(strings) > 1 and attempt <= 2:
        mid = len(strings) // 2
        return translate_chunk(model, strings[:mid], lang, attempt) + translate_chunk(model, strings[mid:], lang, attempt)
    if attempt < 4:
        return translate_chunk(model, strings, lang, attempt + 1)
    raise RuntimeError(f"bad translation chunk len for {lang}: {txt[:200]}")

def main():
    inp, outp, lang = sys.argv[1], sys.argv[2], sys.argv[3]
    model = sys.argv[4] if len(sys.argv) > 4 else "qwen3:8b"
    data = json.load(open(inp, encoding="utf-8"))
    items = []
    flatten(data, items)
    vals = [v for _, _, v in items]
    print(f"{len(vals)} strings, model {model}", flush=True)
    CH = 18
    translated = []
    start = 0
    pf = outp + ".partial.json"
    try:
        part = json.load(open(pf))
        if isinstance(part, dict) and "index" in part:
            start = part["index"]; translated = part["translations"][:start]
            print("resuming at", start, flush=True)
    except Exception:
        pass
    for i in range(start, len(vals), CH):
        chunk = vals[i:i+CH]
        t0 = time.time()
        tr = translate_chunk(model, chunk, lang)
        translated += tr
        print(f"chunk {i//CH+1}/{(len(vals)+CH-1)//CH} {len(chunk)} strings in {time.time()-t0:.0f}s", flush=True)
        json.dump({"index": i + len(chunk), "translations": translated}, open(pf, "w"), ensure_ascii=False)
    for (container, key, _), tr in zip(items, translated):
        container[key] = tr
    json.dump(data, open(outp, "w"), ensure_ascii=False, indent=1)
    print("written", outp)

if __name__ == "__main__":
    main()

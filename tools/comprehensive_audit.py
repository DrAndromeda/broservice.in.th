import os
import urllib.request
import ssl

def audit_site():
    root_dir = "/Users/andromeda/.openclaw/workspace/broservice-site"
    slugs = [
        "currency-exchange", "bike-rental", "car-rental", "housing-rental", "real-estate",
        "visa-assistance", "coworking", "studio-rental", "art-center", "gaming-zone",
        "emergency", "ferries", "telegram-chats", "money-exchange", "sim-cards", "visas",
        "taxi", "parties", "party-schedule", "places", "beaches", "water-activities",
        "sports-games", "massage-spa", "calendar", "cameras", "cafes", "shops", "faq",
        "kids", "insurance", "blog", "save-equipment", "pangan-dictionary", "centerpoint",
        "whats-new", "investments", "donation", "advertising"
    ]
    
    langs = ["", "ru", "th", "he"]
    total_checked = 0
    issues = []
    
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE

    print("=== STARTING COMPREHENSIVE INFO AUDIT ===")
    
    for lang in langs:
        lang_label = lang if lang else "en"
        for slug in slugs:
            total_checked += 1
            if lang:
                path = os.path.join(root_dir, lang, "info", slug, "index.html")
                url = f"https://broservice.in.th/{lang}/info/{slug}/"
            else:
                path = os.path.join(root_dir, "info", slug, "index.html")
                url = f"https://broservice.in.th/info/{slug}/"
                
            if not os.path.exists(path):
                issues.append(f"Missing file: {path}")
                continue
                
            with open(path, "r", encoding="utf-8") as f:
                content = f.read()
                
            # Check required elements
            if "t.me/BroService_kpg_bot" not in content:
                issues.append(f"Missing Telegram CTA in {url}")
            if "wa.me/+66808705704" not in content:
                issues.append(f"Missing WhatsApp CTA in {url}")
            if f"canonical" not in content:
                issues.append(f"Missing canonical tag in {url}")
                
            # Live check
            try:
                req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                res = urllib.request.urlopen(req, context=ctx, timeout=10)
                if res.status != 200:
                    issues.append(f"HTTP {res.status} for live URL {url}")
            except Exception as e:
                issues.append(f"Live fetch error for {url}: {e}")

    print(f"Total URL / files checked: {total_checked}")
    print(f"Total issues found: {len(issues)}")
    for issue in issues[:20]:
        print(f" - {issue}")
    if len(issues) > 20:
        print(f" ... and {len(issues) - 20} more issues.")

if __name__ == "__main__":
    audit_site()

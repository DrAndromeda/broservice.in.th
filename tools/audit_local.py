import os

def audit_local():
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
    total = 0
    missing = 0
    
    for lang in langs:
        for slug in slugs:
            total += 1
            path = os.path.join(root_dir, lang, "info", slug, "index.html") if lang else os.path.join(root_dir, "info", slug, "index.html")
            if not os.path.exists(path):
                missing += 1
                print(f"Missing: {path}")
                
    print(f"Total expected: {total}, Missing: {missing}")

if __name__ == "__main__":
    audit_local()

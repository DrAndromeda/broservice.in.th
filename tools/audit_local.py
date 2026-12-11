import os

def audit_local():
    root_dir = "/Users/andromeda/.openclaw/workspace/broservice-site"
    en_dir = os.path.join(root_dir, "tools", "info_content", "en")
    slugs = [f[:-5] for f in os.listdir(en_dir) if f.endswith(".json") and f != "info.json"]
    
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

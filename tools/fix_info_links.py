import os

def fix_links():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    root_site = os.path.dirname(base_dir)
    
    # Let's check subfolders like info/<category>/index.html
    # They are at depth 2 (root/info/cat/index.html -> relative to root needs ../../)
    # If they use ../water-delivery-koh-phangan instead of ../../water-delivery-koh-phangan, that causes broken links.
    
    langs = ["", "ru", "th", "he"]
    for lang in langs:
        info_dir = os.path.join(root_site, lang, "info") if lang else os.path.join(root_site, "info")
        if not os.path.exists(info_dir):
            continue
        
        for cat in os.listdir(info_dir):
            cat_dir = os.path.join(info_dir, cat)
            index_path = os.path.join(cat_dir, "index.html")
            if os.path.isfile(index_path):
                with open(index_path, "r", encoding="utf-8") as f:
                    html = f.read()
                
                # Fix relative links that assume depth 1 instead of depth 2
                # e.g., href="../water-delivery-koh-phangan/" -> href="../../water-delivery-koh-phangan/"
                # But let's be careful with ../../ru/info/ vs ../ru/info/
                fixed = html
                # Common services list
                services = [
                    "water-delivery-koh-phangan", "bike-service-koh-phangan", "cleaning-koh-phangan",
                    "ac-service-koh-phangan", "plumber-koh-phangan", "electrician-koh-phangan",
                    "handyman-koh-phangan", "property-rental-koh-phangan", "phone-tech-repair-koh-phangan",
                    "flower-delivery-koh-phangan", "thong-sala-koh-phangan", "srithanu-koh-phangan",
                    "haad-rin-koh-phangan", "baan-tai-koh-phangan", "chaloklum-koh-phangan", "privacy"
                ]
                
                for s in services:
                    fixed = fixed.replace(f'href="../{s}/"', f'href="../../{s}/"')
                    fixed = fixed.replace(f'href="../{s}"', f'href="../../{s}/"')
                
                fixed = fixed.replace('href="../info/"', 'href="../"')
                fixed = fixed.replace('href="../sitemap.xml"', 'href="../../sitemap.xml"')
                
                if fixed != html:
                    with open(index_path, "w", encoding="utf-8") as f:
                        f.write(fixed)
                    print(f"Fixed links in {index_path}")

if __name__ == "__main__":
    fix_links()

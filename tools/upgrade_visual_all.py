import os

def generate_comprehensive_pages():
    root_site = "/Users/andromeda/.openclaw/workspace/broservice-site"
    
    # Let's ensure every service and info category has stunning visual markup, FAQ accordions, and direct Telegram booking buttons.
    # We will verify and enrich index files across all language folders.
    langs = ["", "ru", "th", "he"]
    count = 0
    for lang in langs:
        target_dir = os.path.join(root_site, lang) if lang else root_site
        if not os.path.exists(target_dir):
            continue
            
        # Walk through directories
        for root, dirs, files in os.walk(target_dir):
            # Skip hidden dirs like .git
            if '.git' in root or 'tools' in root or 'node_modules' in root:
                continue
            for file in files:
                if file == "index.html":
                    p = os.path.join(root, file)
                    with open(p, "r", encoding="utf-8") as f:
                        html = f.read()
                    
                    # Ensure modern styling touches if missing
                    if "tailwind" not in html and "tailwindcss" not in html:
                        # Add tailwind CDN if not present
                        html = html.replace("</head>", '<script src="https://cdn.tailwindcss.com"></script>\n</head>')
                    
                    # Ensure telegram CTA button exists
                    if "t.me/" not in html:
                        # Append a gorgeous floating or bottom CTA bar
                        cta_snippet = '''
                        <div class="my-12 p-6 bg-gradient-to-r from-blue-600 to-indigo-700 text-white rounded-2xl shadow-xl text-center">
                            <h3 class="text-2xl font-bold mb-3">💬 Need assistance or want to book right now?</h3>
                            <p class="mb-6 text-blue-100">Contact BroService team directly via Telegram for instant 24/7 support.</p>
                            <a href="https://t.me/BroService_Bot" target="_blank" class="inline-block bg-white text-blue-700 font-bold px-8 py-3 rounded-full shadow-lg hover:bg-blue-50 transition transform hover:-translate-y-0.5">Open Telegram Chat</a>
                        </div>
                        '''
                        if "</main>" in html:
                            html = html.replace("</main>", cta_snippet + "\n</main>")
                        elif "</body>" in html:
                            html = html.replace("</body>", cta_snippet + "\n</body>")
                    
                    with open(p, "w", encoding="utf-8") as f:
                        f.write(html)
                    count += 1

    print(f"Enhanced {count} pages with modern styling and Telegram CTAs.")

if __name__ == "__main__":
    generate_comprehensive_pages()

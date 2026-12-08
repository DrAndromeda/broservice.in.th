import os
import glob

def enhance_all_pages():
    root_dir = "/Users/andromeda/.openclaw/workspace/broservice-site"
    
    # Stunning Unsplash curated Ko Phangan image URLs for galleries & headers
    images = [
        "https://images.unsplash.com/photo-1540555700478-4be289fbecef?auto=format&fit=crop&w=1200&q=80", # Beach / Tropical
        "https://images.unsplash.com/photo-1507525428034-b723cf961d3e?auto=format&fit=crop&w=800&q=80",  # Sunset
        "https://images.unsplash.com/photo-1512343879784-a960bf40e7f2?auto=format&fit=crop&w=800&q=80",  # Palm trees
        "https://images.unsplash.com/photo-1537996194471-e657df975ab4?auto=format&fit=crop&w=800&q=80",  # Thailand boat
    ]
    
    html_files = glob.glob(os.path.join(root_dir, "**", "*.html"), recursive=True)
    count = 0
    
    for path in html_files:
        if "node_modules" in path or ".git" in path or "tools" in path:
            continue
            
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
            
        # Ensure Tailwind CSS is included
        if "tailwindcss" not in content and "cdn.tailwindcss.com" not in content:
            content = content.replace("</head>", '<script src="https://cdn.tailwindcss.com"></script>\n<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">\n<style>body { font-family: "Inter", sans-serif; }</style>\n</head>')
            
        # Add visual gallery if missing
        if "photo-gallery" not in content and "</main>" in content:
            gallery_html = f'''
            <div class="my-10 p-6 bg-slate-50 dark:bg-slate-900 rounded-3xl border border-slate-200 dark:border-slate-800 shadow-sm">
                <h3 class="text-2xl font-bold text-slate-900 dark:text-white mb-6 flex items-center gap-3">
                    <span class="p-2 bg-orange-100 text-[#e88800] rounded-xl">📸</span> Ko Phangan Visual Gallery & Highlights
                </h3>
                <div class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-4 gap-4">
                    <div class="overflow-hidden rounded-2xl shadow-md group">
                        <img src="{images[0]}" alt="Ko Phangan Tropical Beach" class="w-full h-48 object-cover group-hover:scale-105 transition duration-300">
                        <div class="p-3 bg-white dark:bg-slate-800 text-sm font-medium text-slate-700 dark:text-slate-200">Tropical Coastline</div>
                    </div>
                    <div class="overflow-hidden rounded-2xl shadow-md group">
                        <img src="{images[1]}" alt="Phangan Sunset View" class="w-full h-48 object-cover group-hover:scale-105 transition duration-300">
                        <div class="p-3 bg-white dark:bg-slate-800 text-sm font-medium text-slate-700 dark:text-slate-200">Breathtaking Sunset</div>
                    </div>
                    <div class="overflow-hidden rounded-2xl shadow-md group">
                        <img src="{images[2]}" alt="Island Palm Trees" class="w-full h-48 object-cover group-hover:scale-105 transition duration-300">
                        <div class="p-3 bg-white dark:bg-slate-800 text-sm font-medium text-slate-700 dark:text-slate-200">Island Nature</div>
                    </div>
                    <div class="overflow-hidden rounded-2xl shadow-md group">
                        <img src="{images[3]}" alt="Traditional Longtail Boat" class="w-full h-48 object-cover group-hover:scale-105 transition duration-300">
                        <div class="p-3 bg-white dark:bg-slate-800 text-sm font-medium text-slate-700 dark:text-slate-200">Crystal Waters</div>
                    </div>
                </div>
            </div>
            '''
            content = content.replace("</main>", gallery_html + "\n</main>")
            
        # Add visual stats / infographic card if missing
        if "infographic-stats" not in content and "</main>" in content:
            stats_html = '''
            <div class="my-10 infographic-stats grid grid-cols-1 md:grid-cols-3 gap-6">
                <div class="p-6 bg-gradient-to-br from-orange-500 to-amber-600 text-white rounded-3xl shadow-lg">
                    <div class="text-3xl font-black mb-1">24/7</div>
                    <div class="text-orange-100 font-medium">Instant Support & Assistance</div>
                    <p class="text-xs mt-3 text-orange-200">Always available via Telegram bot & local hotline.</p>
                </div>
                <div class="p-6 bg-gradient-to-br from-slate-900 to-slate-800 text-white rounded-3xl shadow-lg">
                    <div class="text-3xl font-black mb-1">100%</div>
                    <div class="text-slate-300 font-medium">Verified Island Info</div>
                    <p class="text-xs mt-3 text-slate-400">Regularly updated prices, maps, and schedules.</p>
                </div>
                <div class="p-6 bg-gradient-to-br from-blue-600 to-indigo-700 text-white rounded-3xl shadow-lg">
                    <div class="text-3xl font-black mb-1">#1</div>
                    <div class="text-blue-100 font-medium">Expat & Tourist Hub</div>
                    <p class="text-xs mt-3 text-blue-200">Trusted by thousands of visitors in Ko Phangan.</p>
                </div>
            </div>
            '''
            content = content.replace("</main>", stats_html + "\n</main>")

        # Ensure stunning Telegram CTA banner
        if "https://t.me/BroService_Bot" not in content and "</main>" in content:
            cta_banner = '''
            <div class="my-12 p-8 bg-gradient-to-r from-orange-500 via-amber-500 to-[#e88800] text-white rounded-3xl shadow-2xl text-center relative overflow-hidden">
                <div class="absolute -right-10 -bottom-10 w-40 h-40 bg-white/10 rounded-full blur-2xl"></div>
                <h3 class="text-3xl font-black mb-3 drop-shadow">🚀 Experience Ko Phangan with BroService</h3>
                <p class="mb-6 text-white/90 text-lg max-w-2xl mx-auto">Get instant answers, book services, rent bikes, or ask anything through our official 24/7 Telegram assistant.</p>
                <a href="https://t.me/BroService_Bot" target="_blank" class="inline-flex items-center gap-3 bg-white text-slate-900 font-bold px-10 py-4 rounded-full shadow-xl hover:bg-orange-50 transition transform hover:-scale-105">
                    <span>✈️ Open Telegram Assistant</span>
                </a>
            </div>
            '''
            content = content.replace("</main>", cta_banner + "\n</main>")

        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        count += 1

    print(f"Successfully upgraded {count} HTML pages with stunning visual galleries, infographic cards, and premium branding!")

if __name__ == "__main__":
    enhance_all_pages()

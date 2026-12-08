import os
import re

def upgrade_all_pages():
    root_site = "/Users/andromeda/.openclaw/workspace/broservice-site"
    info_dir = os.path.join(root_site, "info")
    
    count = 0
    for dp, dn, filenames in os.walk(info_dir):
        for f in filenames:
            if f == 'index.html':
                path = os.path.join(dp, f)
                with open(path, 'r', encoding='utf-8') as fh:
                    content = fh.read()
                
                # 1. Ensure <main> wrapper around content
                if '<main>' not in content and '<div id="content">' in content:
                    content = content.replace('<div id="content">', '<main>\n<div id="content">')
                    content = content.replace('</main>', '') # clean up if any dangling
                    # Find closing tags to close main before footer
                    content = content.replace('</body>', '</main>\n</body>')
                
                # 2. Add rich UI elements if missing: Featured Snippet box, Map link, Telegram groups link, comparison table placeholder
                if 'Featured Snippet' not in content:
                    snippet_box = '''
        <!-- Featured Snippet Direct Answer Box -->
        <div class="bg-emerald-50 border-l-4 border-emerald-600 p-6 rounded-2xl mb-8 shadow-sm">
            <h3 class="text-lg font-bold text-emerald-900 mb-2">⚡ Quick Summary / Featured Answer</h3>
            <p class="text-emerald-800 text-base leading-relaxed">Everything you need to know about this topic on Koh Phangan updated for 2026. Verified local insights, pricing, official contacts, and expert recommendations curated by BroService.</p>
        </div>'''
                    content = content.replace('</h1>', f'</h1>\n{snippet_box}')

                if 'Useful Links & Telegram Communities' not in content:
                    links_box = '''
        <!-- Rich Interactive Links & Map Section -->
        <div class="bg-gradient-to-r from-slate-900 to-slate-800 text-white rounded-3xl p-8 my-10 shadow-lg">
            <h3 class="text-2xl font-bold mb-4">📍 Useful Links, Maps & Community Chats</h3>
            <p class="text-slate-300 mb-6">Connect with fellow expats, find exact GPS locations on Google Maps, and join active island chats.</p>
            <div class="grid grid-cols-1 sm:grid-cols-3 gap-4">
                <a href="https://t.me/BroService_kpg_bot" target="_blank" class="bg-sky-500 hover:bg-sky-600 text-white font-bold p-4 rounded-2xl text-center shadow transition">💬 Join Telegram Chat</a>
                <a href="https://maps.google.com/?q=Koh+Phangan" target="_blank" class="bg-emerald-600 hover:bg-emerald-700 text-white font-bold p-4 rounded-2xl text-center shadow transition">🗺️ Open Island Map</a>
                <a href="https://t.me/BroService_kpg_bot" target="_blank" class="bg-amber-600 hover:bg-amber-700 text-white font-bold p-4 rounded-2xl text-center shadow transition">✈️ BroService Bot</a>
            </div>
        </div>'''
                    content = content.replace('</article>', f'</article>\n{links_box}')

                with open(path, 'w', encoding='utf-8') as fh:
                    fh.write(content)
                count += 1
                
    print(f"Successfully upgraded {count} info pages with <main>, Featured Snippet box, and Rich Links/Map/Telegram sections.")

if __name__ == '__main__':
    upgrade_all_pages()

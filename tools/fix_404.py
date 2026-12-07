#!/usr/bin/env python3
"""Rebuild 404.html (and he/404.html) with real site header/footer skeleton."""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
idx = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()

# Extract header block (from <header> to </header>)
m = re.search(r"<header>(.*?)</header>", idx, re.S)
header_block = m.group(1) if m else ""

# Extract footer block (from <footer> to </footer>)
m = re.search(r"<footer>(.*?)</footer>", idx, re.S)
footer_block = m.group(1) if m else ""

css_links = list(dict.fromkeys(re.findall(r'<link rel="stylesheet" href="[^"]+">', idx)))

# Build script block (all <script> tags)
scripts = []
for s in re.findall(r"<script[^>]*>(.*?)</script>", idx, re.S):
    # strip comments
    scripts.append(s.strip())

PAGE_TEMPLATE = """<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=5.0">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{title}</title>
<meta name="description" content="Page not found. Browse BroService {loc} AC repair, bike service, cleaning, handyman, electrician, plumber, flower and water delivery on Koh Phangan.">
<meta name="robots" content="noindex,follow">
<link rel="icon" href="assets/images/favicon.ico">
{css}
{scripts}
</head>
<body>
{header}
<main id="content">
<section class="section">
<div class="container" style="text-align:center;padding:80px 20px;">
<h1>404</h1>
<h2 style="font-size:24px;margin-bottom:16px;">Page Not Found</h2>
<p style="color:#aaa;margin-bottom:28px;line-height:1.6;">The page you are looking for doesn't exist or has been moved.</p>
<a href="./" style="display:inline-block;background:#e88800;color:#1f1919;padding:12px 30px;border-radius:8px;font-weight:700;text-decoration:none;">Home</a>
</div>
</section>
</main>
{footer}
</body>
</html>
"""

def build(page_dir, title, lang, base, home):
    return PAGE_TEMPLATE.format(
        lang=lang, title=title, loc=base, home=home,
        css="\n".join(css_links),
        header=header_block, footer=footer_block,
        scripts="\n".join(scripts))

# index.html
build("index.html", "404 — Page Not Found | BroService", "en", "", "/")
# he/404.html
build("he/", "404 — Page Not Found | BroService", "he", "../", "/")
# root 404.html already exists; leave it? We'll overwrite both.
open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8").write(build(".", "404 — Page Not Found | BroService", "en", "", "/"))
open(os.path.join(ROOT, "he", "404.html"), "w", encoding="utf-8").write(build("he/", "404 — Page Not Found | BroService", "he", "../", "/"))

print("404.html rebuilt")
print("he/404.html rebuilt")

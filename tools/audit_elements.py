#!/usr/bin/env python3
"""Element presence audit: every page must keep its page skeleton intact.

Checks per page:
  DOCTYPE, <html lang>, <head>, <title>, meta description, viewport,
  <header> with a nav/menu, <main id>, <footer> with .footer-grid,
  .footer-bottom copyright, closing </body> and </html>,
  footer link targets (no adfoto.com.ua), broken-internal-link scan.

Run from repo root:  python3 tools/audit_elements.py
Exit code 1 when any element is missing.
"""
import glob
import os
import re
import sys

ROOT = os.getcwd()
SCAN = [p for p in sorted(glob.glob("**/*.html", recursive=True))
        if ".git" not in p and "backup" not in p.lower() and not p.endswith(".bak")]

REQUIRED = {
    "doctype":      r"^\s*<!DOCTYPE html",
    "html_open":    r"<html\b",
    "html_lang":    r"<html[^>]+lang=",
    "head":         r"<head\b",
    "title":        r"<title>\s*\S",
    "description":  r'<meta[^>]+name="description"[^>]+content="\s*\S',
    "viewport":     r'<meta[^>]+name="viewport"',
    "header":       r"<header\b",
    "menu":         r'class="[^"]*menu[^"]*"|id="menuToggle"|<nav\b',
    "main":         r"<main\b",
    "footer":       r"<footer\b",
    "footer_grid":  r'class="footer-grid"',
    "footer_links": r'class="footer-links"',
    "footer_copy":  r'class="footer-bottom"',
    "body_close":   r"</body>",
    "html_close":   r"</html>",
}

problems = []
for page in SCAN:
    src = open(page, encoding="utf-8").read()
    for name, pat in REQUIRED.items():
        if not re.search(pat, src, re.I | re.M):
            problems.append(f"{page}: missing {name}")

    # footer must not link to the old agency
    if "adfoto.com.ua" in src:
        problems.append(f"{page}: footer still links adfoto.com.ua")

    # element balance sanity: exactly one header/main/footer
    for tag in ("header", "main", "footer"):
        opens = len(re.findall(rf"<{tag}\b", src, re.I))
        closes = len(re.findall(rf"</{tag}>", src, re.I))
        if opens != 1 or closes != 1:
            problems.append(f"{page}: <{tag}> count open={opens} close={closes}")

    # internal link existence (skip anchors, mail, tel, externals)
    for href in re.findall(r'href="([^"]+)"', src):
        if href.startswith(("http", "//", "mailto:", "tel:", "#", "javascript:")):
            continue
        fs = os.path.normpath(os.path.join(os.path.dirname(page), href.split("#")[0].split("?")[0]))
        if fs.endswith("/"):
            fs += "index.html"
        if fs and not os.path.exists(fs):
            problems.append(f"{page}: dead link {href}")

print(f"element audit: {len(SCAN)} pages, {len(problems)} problems")
for p in problems:
    print(" ", p)
sys.exit(1 if problems else 0)

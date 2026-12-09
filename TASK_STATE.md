TASK_STATE.md - BroService SEO Finalization
============================================

Task: Complete all SEO/technical fixes and deploy broservice.in.th live
Status: ✅ DEPLOYED AND COMPLETE

WHAT WAS DONE:
1. ✅ JSON-LD FAQ blocks added to all service pages (7 pages on broservice.in.th)
   - ac-service-koh-phangan, bike-service-koh-phangan, cleaning-koh-phangan,
     electrician-koh-phangan, handyman-koh-phangan, plumber-koh-phangan,
     water-delivery-koh-phangan
   - Also added to he/ and ru/ variants where applicable

2. ✅ SEO titles optimized (all ≤70 characters)
   - Removed duplicate Flower Delivery titles (4×3 variants)
   - Removed duplicate Water Delivery titles (4×4 variants)
   - All 76 pages now have unique, descriptive titles within limit

3. ✅ Sitemap.xml — 77 URLs (100% coverage)
   - Previously 61/80, now complete with home page + all language variants

4. ✅ Broken links fixed
   - som-mue-thu-koh-phangan links in th/ and he/ pages
   - ../service/ → ../../service/ corrections

5. ✅ Footer heading hierarchy fixed
   - h4 → h2 in 76 files (including index.html, ru/, th/, he/, etc.)
   - CSS selectors updated from .footer-col h4 to .footer-col h2

6. ✅ Canonical & hreflang fixed on th/som-mue-thu page

7. ✅ Site deployed via SSH (port 740, user adfotoco@138.201.10.206)
   - All files synced to ~/public_html/broservice.in.th/

8. ✅ TODO_REPORT.md updated with new sections (13, 14, 19)

9. ✅ Page Elements Check Tool — tools/audit_elements.py
   - Run before every push to verify: DOCTYPE, <html lang>, <head>, <title>, meta description, viewport,
     <header> with nav/menu, <main id>, <footer>, .footer-grid, .footer-col h2, footer links not adfoto.com.ua

10. ✅ Page Structure Rules (MUST HAVE on every page):
    - <header> with logo (.logo), phone/links (.header-right), social icons (.social-icons)
    - <nav> with <ul class="menu"> containing all 9 service links
    - <main id="content"> wrapper
    - <footer> with <div class="footer-grid"> containing 5 <div class="footer-col"> blocks
    - Each .footer-col has <h2> heading + <ul class="footer-links">
    - Footer attribution: creativelab.in.th (NOT adfoto.com.ua)
    - CSS: .footer-col h2 selector (not h4)
    - Sticky CTA bar + menu toggle JS at page bottom
    - Language switcher in header and mobile drawer
    - Canonical + hreflang (en/ru/th/he) on every page
    - JSON-LD FAQPage on service pages + visible <section class="faq"><details> matching it

REMAINING ITEMS (minor, future):
- .htaccess 301 redirects from /index.html → / (owner approval needed)
- Crystalwater.ua/ua/: 7/12 pages have JSON-LD FAQ (kontakty returns 404)
- 404.html + he/404.html now include full header/footer/skeleton (previously missing from content audit)

CURRENT SITE LIVE:
https://broservice.in.th/

LAST COMMIT:
- Hash: f0365b9
- Message: "feat: complete SEO fixes - JSON-LD FAQ on all service pages, titles ≤70 chars, sitemap 100%, broken links fixed, heading hierarchy"
- Pushed to: new-origin (broservice.in.th)
## Info directory redesign — current work
1. Verified: old script produced 41 destinations × 4 locale files, but copied unrelated services into article bodies and changed existing services/blog indexes. Do not rerun it.
2. Live: EN hub renders; localized hubs currently show directory listings. Sample /info/shops/ paths return 404 for all locales; nested /info/info/shops/ paths return 403. Prior SCP retry was stopped after RU and TH copy messages; no HE completion. Do not retry recursive SCP or remove server files without approval.
3. Active: localized hub UI, source audit, and clean landing-page generation from localized editorial data. No deployment in this step.
4. Next: validate hub-to-category-to-item navigation and content in all four languages; only deploy a verified batch after separate authorization.
5. Verified locally: preserved old generated category files in a temporary backup; restored eight overwritten Services/Blog files to pre-generator git state. Original humidity and glossary drafts now render in 8 files (both topics × four locales), with tested internal links, canonical, hreflang and RTL; kept noindex.
6. In progress: localized hubs, six category indexes per locale, six more original topic drafts, and source research (separate concurrent work; no production writes).
7. Live verification: EN hub returns the generated hub, RU/TH/HE hubs return directory listings (not pages); all four /info/shops/ and /info/information/ return 404. Prior recursive copies wrote generated files under unwanted nested info/info and those files are mode 600 (403). No cleanup or server-side permissions changed pending approval. Source phangan.ru humidity and glossary pages fetched and paraphrased independently; glossary is community language, not purely Thai slang.
8. Responsive article sample (RU humidity): Chrome checked 360, 390, 1440 px, no horizontal document overflow after styling fix; breadcrumb visible in all viewport sizes. Further browser checks pending after hub/category files arrive.

INFO EN REWRITE — 2026-12-09 (this session)
============================================
- All 45 English /info/ pages rebuilt from JSON datasets via new
  tools/build_info_pages.py (commit 2a520de). Every EN page >=1200 words
  in <main>; hub = 1514 words. Structure: H1 -> Direct Answer -> H2/H3
  sections -> comparison table -> FAQ (details/summary faq-answer) -> CTA
  -> related links. Chrome (header/footer) link rebasing fixed by page
  depth; head assets rebased from page depth.
- Local verification: builder --all --check failures=0; audit_elements
  and audit_content filtered to EN info/ = zero findings.
- Deploy: server backup ~/backup-info-en-2026-12-09-024113.tgz created
  before upload; only info/ uploaded via tar --no-xattrs pipe; ._*
  deleted; dirs 755 / files 644. Server nested info/info untouched.
- Live verification (direct HTTP, base URLs without cache-busting):
  /info/ 200 words=1514; /info/visas/ 200 words=1487;
  /info/cameras/?cb=... 200 words=2207; /info/blog/ 1202;
  /info/whats-new/ 1206. FAQ markup present; no 403.
- Git: main ahead 2 vs origin/main (6b2520e visual upgrade + 2a520de EN
  rewrite). Push NOT done yet — pending Kim decision.
- Remaining for /info/: RU/TH/HE localization (135 pages, still thin
  ~92-word English stubs with English H1s); raise thin EN pages from
  ~1200 toward 1500+ words; add 2-4 images per page (currently 1-2).

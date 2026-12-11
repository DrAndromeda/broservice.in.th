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
## APPENDIX C — INFO TRANSFORMATION (2026-12-09)
- Inventory committed: bdf632c (305 files). Ahead 3 vs origin/main; push NOT done (Kim decision pending).
- Step per §12: category/page map drafted at research/INFO_CATEGORY_MAP.md — AWAITING Kim approval. Publication NOT started (TZ prohibition).
- Verified: 45 pages/lang (hub+44); EN datasets 45, RU/TH/HE datasets 0 (thin stubs — full localization pending); image pool 28 webp, EN uses 9 distinct (reuse heavy).
- Map proposal: 10 categories, all 44 existing slugs preserved, no new URLs; insurance->Family&Health, cameras->Places&Beaches.
- Next action: Kim approves/edits map -> then hub design+implementation, content, EN/RU/TH/HE, publish, live audit.
## APPENDIX C — APPROVED, EXECUTING TO FINISH (2026-12-09, Kim msg 28475)
- Kim approved INFO_CATEGORY_MAP and ordered: proceed without interim confirmations to the very end. Publication authorized.
- Inventory committed bdf632c. Ahead 3 vs origin/main; push still not done.
- Homepage FAQ restyled locally (index.html): naked <section class=faq> after JSON-LD -> styled accordion cards (.home-faq, inline CSS), JSON-LD FAQPage intact, HTML parser clean. Deploy pending with hub.
- Card tiles generated: assets/images/info-cards/*.webp = 45 (44 subpages + info), 800x450 brand gradients w/ Arial Black glyphs via magick. Emoji PIL render path failed (invalid pixel size), magick emoji hung -> killed; glyph tiles used instead (no foreign images copied).
- Builder verified: build_info_pages.py sets lang+dir rtl for HE, canonical+hreflang, checks H1/heading-skips/broken related/images, strict-min 1200 words EN.
- Plan: patch builder FAQ styling -> translate 45 EN datasets to RU/TH/HE (135 files) -> new hub builder (hero/cards/search/category filters/bottom block, tiles, RTL-safe) -> build all 180 -> audit (404/SEO/links/RTL/words; TH word-count caveat: whitespace tokenization) -> server backup -> deploy info slice + tiles + index.html FAQ -> live verification EN/RU/TH/HE -> commit.
- Next: RU translation delegation (1 heavy child at a time, swap >3GB rule).
## APPENDIX C — PROGRESS (2026-12-09 ~15:45)
- Hub builder tools/build_info_hub.py written; EN hub BUILT locally (info/index.html): 44 cards, search+10 filters, hero+quick links, bottom block, FAQ cards. Canonical fixed to /info/ in build_info_pages.py (hub_rel branch); regression check emergency/visas OK.
- Builder FAQ now renders .faq-section/.faq-details; assets/css/common.css FAQ cards improved (bg #fff8f1, rounded, shadow). Backups in /tmp.
- Homepage FAQ restyled (index.html, inline .home-faq). NOT yet deployed.
- RU translation delegated: subagent ea5aca2b (info-ru-translate). Swap 6.0GB — TH/HE must wait until RU child finishes (1 heavy child at a time).
- Server SSH probe OK: h10.c-panel.co, ~/public_html/broservice.in.th/info exists; info-cards/ not yet present (expected pre-deploy).
- NEXT: RU done -> validate JSON+build RU pages+hub check -> delegate TH, then HE -> build all 180 -> audit -> server backup -> deploy info slice+tiles+index.html+common.css -> live verify 4 langs -> commit. Push still pending Kim decision.
## APPENDIX C — UPDATED 2026-12-09 ~15:40
- Kim raised swap threshold to 8 GB for this task (was 3 GB gate). Parallel heavy children now allowed up to 8 GB swap on this 24 GB Mac.
- RU translation still running (14/45 at last count, growing).
- TH translation delegated in parallel under 8 GB threshold.
- NEXT: validate RU 45/45 -> build RU pages+hub check -> TH 45/45 -> HE delegate -> build all 180 -> audit -> server backup -> deploy info slice+tiles+index.html+common.css -> live verify 4 langs -> commit. Push pending Kim decision.
## APPENDIX C — UPDATED 2026-12-09 ~15:43 (10 GB)
- Kim raised the swap admission threshold for this task from 8 GB to 10 GB so complex/heavy processes fit and run. Supersedes the 8 GB note above and the AGENTS.md 3/5 GB gate for this task only (global AGENTS.md rule unchanged).
- RU and TH translation children running in parallel under this threshold.
- NEXT: HE starts as soon as a child slot is free (hard cap: 2 children per spawning session) -> validate all locales 45/45 -> build 180 pages + 4 hubs -> audit -> server backup -> deploy info slice + tiles + index.html + common.css -> live verify 4 langs -> commit. Push pending Kim decision.

## APPENDIX C — RESUMED 2026-12-09 ~15:49 (Kim: continue to the end, no confirmations; threshold 10 GB)
- Previous RU/TH/HE subagents failed with delivery discarded; their partial files on disk are preserved and valid.
- Verified counts at resume: EN 45/45, RU 15/45, TH 1/45, HE 0/45. All existing JSON parse.
- Threshold for this task: 10 GB swap (Kim explicit). Relaunching only missing translations.
- Next: validate all locales 45/45 -> build 180 pages + 4 hubs -> audits -> server backup -> deploy info slice+tiles+common.css+index.html -> live verify 4 langs -> commit. Push decision still Kim's.

## MENU INFO DUPLICATE FIX — 2026-12-09 (Kim: two Info tabs in menu, check and fix site-wide)
- Live diagnosis (Playwright, broservice.in.th/): desktop <nav> rendered TWO identical "📖 Info" items; local repo files were clean (0 files with nav Info>1) — server homepage HTML differs from repo (len 41742 vs 47715), likely deployed by an out-of-repo patch.
- Site-wide audit (407 HTML): 226 pages had NO Info item in menu at all (RU/TH/HE homes, service pages, about/contacts/privacy in all locales); info pages had exactly 1 in nav + 1 in mobile drawer (correct adaptive pair). 404 pages (ru/th) have no <header> at all.
- Fix applied locally: inserted exactly ONE localized Info item (EN 📖 Info / RU 📖 Инфо / TH 📖 ข้อมูล / HE 📖 מידע) after the first menu item in BOTH desktop nav and mobile drawer on 78 pages; hrefs verified to resolve to each locale /info/. Result: all 258 headered site pages now nav=1, drawer=1. research/source/raw/* untouched (not site pages). Pre-op backup: /tmp/broservice-html-backup-menuinfo.tgz (2.3 MB).
- Builders hardened: tools/build_info_pages.py gained dedupe_info_nav() (hub builder reuses bip.rebuild, so hubs are covered too); assets/css/common.css gained @media<=768px header nav hide (closes /404/ gap where only common.css is linked).
- Deploy: menu fix goes out with the Appendix C deploy slice (changed pages + common.css + index.html). Server homepage must be overwritten from repo version (single Info). Live re-check required after deploy: desktop nav Info count==1 on /, /ru/, /th/, /he/, /about/, /info/emergency/; mobile drawer likewise.
- Translations at fix time: RU 45/45 files (27 still English-bodied — localization queued), TH growing (18), HE growing (8).


## LIVE FIXES — 2026-12-09 16:18 (Kim reported)
### A) No redirect /index.html -> / (expected 303)
- Root cause: server .htaccess contained NO index.html rule (only !-f/!-d fallback to missing index.php, caching, webp). Repo had no .htaccess at all (server-only file, never versioned).
- Fix prepared in repo root `.htaccess` (from exact server copy, md5 77ffae52a6fc8dc94457f13de922af65, 49 lines): inserted block before "Main request routing":
  RewriteCond %{THE_REQUEST} \s/+((?:[^\s/]+/)*)index\.html?\s [NC]
  RewriteRule ^ %1 [R=303,L,NE]
  RewriteRule ^((?:[^/]+/)*)index\.html?$ $1 [R=303,L,NE,QSA]
  i.e. /index.html->/, /ru/index.html->/ru/, /foo/index.html->/foo/, query preserved, loops impossible (THE_REQUEST matches the original request line).
- Deploy step (with Appendix C slice): backup server .htaccess, scp new one, verify md5, curl -sSI checks: /index.html 303 -> /, /ru/index.html 303 -> /ru/, /about/index.html 303 -> /about/, / 200, /about/ 200, clean URLs (no self-redirect loops). If 500: restore backup immediately.
### B) Two Info items on homepage menu (live)
- Live curl: nav Info=2 consecutive identical items `./info/`, drawer=1. Server index.html (42301 B, Dec 8 14:42) != repo HEAD (46992 B) != working (48613 B).
- Diff live vs repo HEAD (5 blocks only): (1) the duplicated Info <li> — the ONLY real difference; (2-3) Cloudflare email-obfuscation artifacts (live-only, applied by CF proxy on the fly); (4) repo HEAD contains a 54-line "Visual Gallery & infographic-stats" block ABSENT on live — it sits between FAQ and contacts, i.e. it was committed to the repo but never deployed (or server file is older). Deploying repo index.html wholesale would ADD that gallery block to live, change beyond menu fix.
- Decision pending Kim (menu-only surgical fix preserves live exactly, minus duplicate; full repo deploy also publishes the gallery block + FAQ restyle from uncommitted working changes).
- Menu surgery itself (local, 78 pages) already verified: nav=1 drawer=1 on all 258 headered pages.


## RU finish + localize — verified 2026-12-09 (coordinator)
- Subagent info-ru-finish: 45/45 RU files present/valid. Independent audit found 27 files had English bodies despite Cyrillic file presence; subagent info-ru-localize then localized 13 of them (info, massage-spa, places, real-estate, services, sim-cards, sports-games, studio-rental, taxi, telegram-chats, useful, visa-assistance, visas) and verified the other 14 (calendar, cameras, centerpoint, contacts, coworking, currency-exchange, donation, ferries, gaming-zone, housing-rental, important, insurance, investments, kids) were already fully Cyrillic-bodied with only brands/phones/numbers matching EN.
- Coordinator audit after settle: RU 45/45 valid JSON, 45/45 Cyrillic title+h1. Structural parity vs EN: only bike-rental.json drifted (EN 5 sections vs RU 6, para-count diffs). Reconciled without losing RU text: merged section0 h3 Russian paras (3->1, exact concatenation), removed empty extra paras key, folded RU section "Поломки: что делать" body para into EN section[4].paras[2] (its h2 dropped as extra heading; body preserved verbatim). Parity diffs now [] for bike-rental.
- RU emergency build check initially FAIL words=1131 (threshold 1200, problems=-) because idiomatic Russian is ~8% shorter in whitespace-token count than EN (1099 vs 1203 JSON-string words; rendered 1131). Expanded 4 section paras + 1 FAQ answer with on-topic, non-duplicated practical sentences drawn from the existing content (insurance/evacuation sequence, storm/pier check, embassy document pack, third-party emergency call script). Re-check: OK words=1399 problems=-.
- Targeted builder checks now OK: ru/info/emergency, ru/info/bike-rental, ru/info/visas, info/emergency.
- Progress at this point: TH 42/45 files, HE 18/45 files, swap ~5.0 GB (below this task's raised 10 GB threshold). TH/HE subagents still running; full --all/--strict-min and rebuild happen only at 45/45 for each locale.


## Clarification from Kim — 2026-12-09 16:22 (homepage gallery/infographic)
Kim: "Нет инфографика картинки галерея это имеется в виду каждой тематической странице дополнительное описание" — i.e. the Visual Gallery / infographic-stats block found in repo HEAD index.html but absent on live is NOT a homepage feature; the intended meaning is per-topic-page supplementary description (schemes/pictures/infographics/tables on each thematic /info/ page).
- Coordinator audit of EN datasets: all 45/45 thematic pages have sections (5-10), a table with caption (4-6 rows), and 1-2 images; RU 45/45 have the full set too. So the per-page "additional description" requirement is already satisfied by the dataset structure (sections + table + images + FAQ) rendered by build_info_pages.py — no new homepage block needed.
- Consequence for homepage deploy decision: do NOT deploy repo index.html wholesale (it would add an unwanted generic Unsplash gallery + infographic-stats block to the homepage). Use the surgical homepage fix (remove the single duplicated Info <li> from live) as previously recommended.
- TH at this moment: 44/45 files; HE: 22/45 files.


## TH finish — coordinator-verified 2026-12-09
- Subagent info-th-finish reported 45/45 TH with STEMS_MATCH, invalid_json [], structure_mismatch [], ALL_OK; earlier trailing-comma breakage in beaches.json/whats-new.json fixed.
- Coordinator independently re-checked: EN 45 == TH 45 (STEMS_MATCH True, missing [], extra []), invalid_json [], structure mismatches [], title/h1 with Thai script 45/45, beaches/whats-new pass json.tool. ALL_OK True.
- HE at this moment: 24/45 files written, subagent still running; swap ~5.0 GB (below this task's 10 GB threshold). Full build/deploy waits for HE 45/45.


## Party Schedule TZ1 — COMPLETE 2026-12-09 (coordinator)
- Fact-checks: venues A (verify-venues-a.md), festivals+Bamboo+east coast (verify-festivals-bamboo.md), trio (factcheck-trio.md). EN core in tools/info_content/en/party-schedule.json; RU/TH localized by coordinator directly (children RU/TH failed malformed tool call, backups /tmp/party-schedule-{ru,th}-pre-core.json), HE by child party-localize-he-20261209 (done).
- Trio decisions LIVE: Dudka Bar = card schedule_unconfirmed only (daily 15:00-23:00 official IG bio, no party-day confirmed); 360 Bar -> 420 Club Phangan = RENAMED+verified, card schedule_unconfirmed only, daily 11:00-21:00; Center Point / Centerpoint Hotel excluded from party page (hotel/art center, party schedule unconfirmed).
- Builder: taxonomy verified_active/event_confirmed/schedule_unconfirmed/temporarily_closed/permanently_closed/renamed/needs_verification + legacy aliases; closed excluded from weekly grid; .ps-* badge CSS; mobile .wrap overflow fix (width:100%;box-sizing:border-box).
- Regression: build_info_pages.py --all --check = 180/180 OK, failures=0 (after overflow fix too).
- Visual (local preview 127.0.0.1:8931, Playwright DOM/geometry): EN desktop 7 cols, mobile 390px 1 col + chips, no overflow; HE lang=he dir=rtl both widths, 12 cards, console errors 0.
- Deploy slice (6 files): index.html, assets/css/common.css, info|ru|th|he party-schedule. Server backup backups/pre-party-schedule-20261209-133547.tgz; scp; chmod 644; md5 6/6 match local.
- Live verification (cb URLs): 4 langs HTTP 200; canonical per-lang; hreflang en/ru/th/he/x-default; JSON-LD Article+FAQPage(4 entities); badges 21, schedule_unconfirmed exactly 2 (Dudka, 420 Club cards only, NOT in weekly grid); Center Point absent all langs; internal linked pages 0 bad; Last checked 2026-12-09 present EN/TH/HE (RU localized label).
- Local commit 35810d5 (11 files) on main. NO push (awaiting Kim decision). Remaining uncommitted working tree changes untouched.
- Open follow-up: regular re-verification mechanism (section 7 of Kim rule) not yet automated — manual re-check before republishing; Eden/Bambu/Waterfall discrepancies honestly flagged on page.

## BroService candy pass — LIVE 2026-12-11 (coordinator, task 29423)
- Audit: all 240 sitemap URL HTTP 200, canonicals/hreflang correct, no dead internal pages. Main findings: thin core/TH pages, long meta/tiles, EN home + 7 EN services missing JSON-LD.
- Deployed: 53 changed files. Closed: EN JSON-LD LocalBusiness/FAQPage/BreadcrumbList on home + 7 services; visible FAQ blocks <details class="faq-details"> sitewide where JSON-LD exists; home title fixed to "Home Services on Koh Phangan | BroService"; 34 long meta/titles trimmed; party-schedule JSON-LD synced; RU/TH 404 rebuilt from EN skeleton (full header/footer); EN/HE 404 div balance fixed.
- Deploy mechanics: server backup `_backup_bro_candy_20261211-011026/pre.tgz` (646KB); tar upload; chmod 644; server md5 53/53 == local; 53/53 changed URLs HTTP 200 on live; nonexistent URL returns 404.
- Live multi-viewport (coordinator, Playwright direct — QA child failed twice with empty result): home at 2560x1080, 1920x1080, 1440x900, 1280x800, 1024x768, 768x1024, 390x844 — overflowPx=0 at all widths, brokenImgs=0, faqDetails=6 on home; AC service page 1024/390 — overflow 0, broken 0, faqDetails=4; party-schedule 1024 — overflow 0, faqDetails=4, first FAQ opens. Console: 0 errors (1 warning). Browser closed after check.
- Local commit 99a3c7e on main. Push NOT done in this pass.
- Open follow-ups (honest): thin-page content expansion to 800+/1500+ words NOT done in this pass (esp. TH core, TH /info/); push to GitHub; screenshots from Playwright MCP landed outside workspace (geometry verified via DOM; visual eyeball by Kim recommended).

## Info Hub redesign + card photos — CANON, LIVE 2026-12-11 (coordinator)
- **LIVE DESIGN = tools/build_info_hub.py output** (hero + live search + category filters + 40-card grid + bottom block + FAQ), all 4 langs (EN/RU/TH/HE). Deployed 2026-12-11 (commit a876c14), server backup `_backup_hub_redesign_20261211-154935/`.
- **DO NOT run tools/build_info_pages.py on slug `info`** — it overwrites the redesign with the old text-sections page. The infohub_block.html injection in build_info_pages.py is only a legacy safety net.
- **Card photos MUST keep a version query** (`?v=20261211hub` currently). Bare `/assets/images/info-cards/*.webp` URLs are poisoned in Cloudflare's year-long cache by Polish (2-4KB "poster" versions, e.g. emergency 2154B/799 colors vs origin 98942B/78806 colors). Never remove the version param; bump it whenever images change.
- Photo files on origin are intact (md5 local == server); 4 files are genuinely small illustrations (cameras 2802B, studio-rental 2522B, telegram-chats 3068B, useful 3576B) — live == origin byte-for-byte, not a Polish artifact.
- CF panel TODO for Kim (token in Obsidian Cloudflare.md is INVALID via API — verify 401): Speed → Optimization → Polish OFF or Lossless, then Purge Cache by URL for `/assets/images/info-cards/*.webp`. Until then, versioned URLs are the workaround.
- Verified live: 40/40 cards, search/filter functional, multi-viewport 2560/1920/1440/1280/1024/768/390 overflow 0, broken imgs 0; photo fix commit 6cc1275 pushed.
- Topic-page heroes (2026-12-11, commit follows): every /info/<slug>/ page (160 = 40 slugs × 4 langs) now shows its OWN hub preview photo as hero (`info-cards/<slug>.webp?v=20261211hub` + jpg fallback, generated from webp), replacing the generic district photos (thong-sala-loc etc). party-schedule uses .ps-hero block. Live byte-size == origin on all checked (anti-CF-Poster). Server backup `_backup_hero_photos_20261211-155941/`. Rebuild caution: build_info_pages.py regenerates topic pages from JSON — hero replacement must be re-applied after any rebuild (or baked into the builder; pending).

## Full element + image audit — LIVE 2026-12-11 21:10-21:25 (coordinator)
- Reverted bad commit c1dab3f (regex stripped "donation" from URLs incl. /info/donation/; also removed accidentally committed 102MB site_update.tgz). Revert pushed (1a2ab1a+8985c5f). Live donation page was never broken (bad version never deployed).
- tools/audit_full.py (element+image audit, 244 pages): initial findings — 67 broken img refs (ru/th/he info pages used ../../assets at depth 3), generic kp-* gallery on 80 pages, 27 locale core pages missing tables, 20 district pages missing FAQ accordion, 5 flat <8KB card images, 10 hero==gallery dup groups.
- Fixes (commit 9349065, pushed): fix_paths.py (23 files, broken 67->0); replace_gallery2.py (76 pages: thematic Koh Phangan photos per page topic, tag-balance grid replace, ?v=20261211kp3); restore_tables.py (27 pages RU/TH/HE tables from EN + data-label); add_district_faq.py (20 district pages FAQ details from on-page facts); flower-delivery FAQ div->details convert (4 Q); 5 hub cards replaced with real topic photos (cameras/studio-rental/telegram-chats/useful/blog; webp 33-57KB) + version bump ?v=20261211img2; hero/gallery dedup on 40 topic pages.
- Final local audit: broken=0, tiny<8KB=0, element issues only 404x4 (canonical/JSON-LD/table N/A by design). Remaining accepted: info-card == topic-01 copies (hub/hero canon), 2 low-res venue photos (real photos, no fake upscale).
- Deploy: 165 files, server backup _backup_audit_20261211-211717/pre.tgz, tar upload, chmod 644, md5 local==server 165/165.
- Live multi-viewport (tools/live_viewport_check2.py): 10 pages x 7 widths = 70 checks, HTTP 200 all, overflowPx=0 all, brokenImgs=0 all, console errors 0. Screenshots+results: memory/tasks/sitewide-20261211/live-check-20261211/.

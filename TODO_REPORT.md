# BroService.in.th — TODO Report

Dates: 2026-11-17 / 2026-11-18 · Base commit `ee7435f` · Rollback branch `backup/2026-11-17-pre-improvements`
Scope: **repository changes only. Nothing is deployed.** The full original specification stays in git history (`git show cc77f19:TO-DO_2026-11-12.md`); this file replaces `TO-DO_2026-11-12.md`.

## How to re-run the checks (from the repo root)

```
python3 tools/audit_seo.py        # titles, descriptions, H1, canonical, hreflang reciprocity, sitemap, noindex, links
python3 tools/audit_content.py    # FAQ JSON-LD == visible FAQ, markup balance, one H1, <main>, heading levels
python3 tools/audit_assets.py     # broken links/assets, paths above root, JSON-LD parse, image sizes, metadata lengths
python3 tools/validate_jsonld.py  # every JSON-LD block against the schema.org vocabulary (downloads it once)
python3 tools/page_weight.py      # first-view transfer per page vs a 250 KB budget
python3 tools/build_sitemap.py    # regenerate sitemap.xml (canonical + hreflang alternates) from the pages
xmllint --noout sitemap.xml
```

**Results at the end of this work:** 80 HTML files, 76 indexable pages (19 per language × 4) + 4 localized 404 pages; `audit_seo` 0 issues; `audit_content` 0 problems (all FAQ pages: visible FAQ == FAQPage JSON-LD); `audit_assets` 0 broken links/assets; `validate_jsonld` 0 problems; `page_weight` average first view 20.8 KB, heaviest 32.3 KB, 0 pages over budget; sitemap valid, 76 URLs with hreflang alternates. First audit at the start: 81 issues.

**Browser verification (headless Chrome against a local server, every page, JS-measured):** all 76 indexable pages loaded in headless Chrome at 320, 375, 768, 1024, 1280 and 1920 px (plus an earlier sweep at 360/390/430/1440): 0 horizontal overflow, 0 broken images, exactly one `<h1>` and one `<main>` on every page; text contrast measured on ~10,000 text elements at 375 px and ~8,800 at 1280 px: 0 failures after the last fix (the EN flower page nav button); tap-target scan: only the visually-hidden skip link is below size; interaction tests in EN/RU/TH/HE (menu open/Escape/focus, FAQ toggle, keyboard logo, labelled icons) and the consent banner all pass; all first-view requests are same-origin. The RU/TH/HE contact pages were tested with their external OpenStreetMap iframe removed (it cannot load in the sandbox); their layout passes.

---

## 1. Finished

### Foundations (Phases 0–1, 8–9)
- [x] Rollback branch, re-runnable audit tools, deployment proposal (`deploy/htaccess.recommended`), manifest and rollback steps (section 5).
- [x] Baseline audit of every page; repo structure, sitemap, links, hreflang, noindex/robots checked.

### SEO, structure, structured data (Phase 5)
- [x] Self-referencing canonical, `og:url`, JSON-LD URLs on every page; reciprocal hreflang with `x-default`; no references to missing pages.
- [x] Sitemap regenerated from the pages (`tools/build_sitemap.py`), 404 pages excluded, hreflang alternates, `lastmod`.
- [x] One stable business entity (`#localbusiness`) with identical details site-wide; Service blocks reference it; schema-valid (no `inLanguage` on Service).
- [x] FAQPage JSON-LD equals the visible FAQ exactly on all FAQ pages (many pages previously had FAQ JSON-LD with no visible FAQ); BreadcrumbList generated from the visible trail (single-item homepage breadcrumb removed).
- [x] Open Graph/Twitter metadata complete (locale + alternates, image size/alt; phone/flower pages use their own illustration).
- [x] `llms.txt` updated; robots.txt reviewed.

### Navigation, language, RTL (Phase 3)
- [x] Language switchers lead to the equivalent page on all 76 pages; logo/home links on RU/TH/HE go to their own homepage.
- [x] Mobile menu: `aria-expanded`/`aria-controls`, Escape closes, focus moves in and back; works without JS (`noscript.css`); FAQs use `<details>`.
- [x] Hebrew: numbers, prices, phones and hours isolated with `<bdi>`; RTL rules for FAQ/lists/breadcrumbs; no horizontal overflow (a skip-link bug that created 9999 px of scroll in RTL was found and fixed).
- [x] No layout overflow, clipped content or broken images at 320, 360, 375, 390, 430, 768, 1024, 1280, 1440 and 1920 px (see browser verification above).

### Content and multilingual (Phase 4)
- [x] Flower delivery translated into RU/TH/HE; About (`/about/`) and Privacy (`/privacy/`) pages in four languages; contact page has a real `tel:` link and a "what to include in your request" checklist.
- [x] Nine service pages × 4 languages gained five practical sections each (what is included, who needs it, how to prepare, what affects the price, when another specialist is needed) and extra FAQs — written only from page facts and generic guidance, no new prices/claims.
- [x] RU/TH/HE service pages and homepages brought to parity with EN (price tables with identical prices/units, "Why choose", process steps, service cards, 6 homepage FAQs); phone-repair FAQ prices aligned with the page's own table; dated price notes under every price table; property-rental card added to all homepages.
- [x] Removed an unverifiable "reviews / we'll connect you with past customers" block from RU/TH/HE homepages; replaced half-translated place names (TH/HE); fixed wrong H1s on TH/HE property-rental pages; repaired markup damage already in the repo (mangled footer links, missing `<h2>`, stray `<style>`, duplicate FAQ on the EN homepage).

### Design, accessibility, performance (Phases 2, 6)
- [x] **Contrast measured in a real browser** on every page and fixed: brand orange text/buttons, WhatsApp/Telegram buttons, breadcrumb and helper greys, drawer separators, footer text (all pass WCAG AA on the pages tested).
- [x] Tap targets ≥ 24 px on all viewports (WCAG 2.2 SC 2.5.8) and ≥ 44 px on touch layouts; keyboard-operable logo; labelled icon-only social links; skip link; `<main>` landmark; no heading-level skips; unique accessible names on homepage "View Service" links; visible focus; reduced-motion support.
- [x] Fonts self-hosted (Inter, Open Sans; nine subset files by `unicode-range`) — verified: every first-view request is same-origin, no third-party host.
- [x] Identical inline CSS moved into 11 shared cacheable stylesheets (≈ 600 KB less HTML across 67 pages); design tokens in `assets/css/common.css`.
- [x] Images: WebP + 400/800 px, `<picture>`, width/height everywhere, LCP hero not lazy and `fetchpriority="high"`; original photos kept; clearly-illustrative graphics for plumber, electrician, phone repair and flowers (the "plumber/electrician" photo was a hammer and nails; original kept in `assets/images/original/`).
- [x] Map replaced by an OpenStreetMap **area** map without a pin (no implied office); privacy text and proposed CSP updated.
- [x] Security hygiene: no secrets, no analytics/cookies by default, no mixed content, `rel="noopener"`, referrer policy, server hardening prepared (`deploy/htaccess.recommended`: CSP matched to real assets, compression, caching, one-hop HTTPS/host, no directory listing).

### Conversion and analytics (Phase 7)
- [x] Same contact actions on every page; labels match destinations; request checklist.
- [x] **Consent-gated analytics implemented** (`assets/js/config.js` + `consent-analytics.js`, GA4 and Meta Pixel): fully inert until IDs are set, honours Do Not Track/GPC, localized banner, privacy pages switch wording automatically. Tested in a browser: banner appears only when configured; no tracker loads before consent or after decline; inert when unconfigured.

---

## 2. Not possible from the repository (physically blocked)

| Item | Reason |
|---|---|
| Live crawl, redirects, real 404 status, HTTPS/host behaviour, effective Cloudflare robots | Production answered **HTTP 403** (origin "openresty", behind Cloudflare) from this network, so nothing live could be fetched. Live robots.txt is Cloudflare-managed, differs from the repo's and has no `Sitemap:` line — fix in Cloudflare. |
| Real Core Web Vitals (LCP/INP/CLS) | Needs the deployed site and real timing; headless virtual time distorts timing. Replaced by static `tools/page_weight.py` (lab proxy). |
| Google Rich Results Test | External tool. Replaced by full local validation against schema.org (0 problems). |
| Testing on real iOS/Android devices | No devices; viewport sweep in headless Chrome only. |
| Native-speaker review of new TH/HE/RU text | Needs a human reviewer; text was written by AI sub-agents. Terms they flagged: plumbing/electrical/AC vocabulary (cartridge, breaker, coil, isolation valve), "handyman" (הנדימן / ช่างซ่อมทั่วไป / мастер на все руки), place-name transliterations (Chaloklum: ช่อลกลำ/เฉลกหลำ, צ'לוקלום), rental terms (deposit, inventory, digital nomads), Thai politeness particles. |
| Real photographs (phone repair, flowers, electrician) | None exist; illustrations are used instead. |
| Deployment, Search Console / Bing submission | Needs your approval and account access. |
| Analytics IDs, legal-entity details, owner-only facts | Not in the repo; analytics loader waits for IDs. |
| Contact-flow test with a real destination | No test destination provided; the site has no forms. |

---

## 3. Owner decisions needed

- **Claims already on EN pages that cannot be verified** (kept as found): "warranty on all work", "trained staff / eco-friendly", "licensed technicians", "verified listings, personally inspected", "no agency fees", "reply within 24 hours". RU/TH/HE now mirror EN's claims; confirm or remove everywhere.
- **Translation-only content kept** (not in EN): "response time by area" tables on RU/TH/HE service pages (Thong Sala/Srithanu same day, Haad Rin/Baan Tai same day–next day, Chaloklum next day), a few phone-repair extras ("call before noon, same day", "free diagnosis, warranty on every job" in TH/HE), allergy/product note in cleaning. Decide whether to add to EN or remove.
- **Price consistency:** the phone-repair FAQ previously quoted prices that contradicted the page's own table (e.g. screens ฿800–2,500 vs ฿2,500–15,000); it now follows the table — confirm the table is right.
- **Privacy page** states what the site technically does; it has no legal-entity name or postal address (none in the repo). Have it reviewed if a legal notice is required.
- **Credentials:** commit `ee7435f` published SSH host, port, user and key path in repository history; treat as exposed and rotate if appropriate.
- **Process incident:** several sub-agents ran `git stash` concurrently; the tree was checked and repaired afterwards (duplicate FAQs removed, lost edits redone). Review `git diff` before merging.

---

## 4. Deployment manifest (when approved)

Upload to `public_html/broservice.in.th/`: `index.html`, `404.html`, `robots.txt`, `llms.txt`, `sitemap.xml`, every `*/index.html` and `*/404.html`, and `assets/` (`css/`, `js/`, `fonts/`, `images/`).
**Do not upload:** `TODO_REPORT.md`, `tools/`, `deploy/`, `.git`, any `.md/.py/.sh` file.

Before: `tar czf ~/backup-broservice-$(date +%F).tgz -C ~/public_html broservice.in.th` on the server.
After: open the homepage, one page per language, `/about/`, `/privacy/`, `/sitemap.xml`, `/robots.txt`, a 404 URL (must return HTTP 404); run `python3 tools/audit_seo.py`-style checks against the live host.
Rollback: restore the tarball, or `git checkout backup/2026-11-17-pre-improvements` and re-upload.
Merge `deploy/htaccess.recommended` into the live `.htaccess` only after review; enable the HSTS line last. To enable analytics, set IDs in `assets/js/config.js`, update the privacy wording if needed, redeploy.

---

## 13. Content Sources & Migration Requirements (4-20.in.th PROJECT ONLY — NOT for BroService)

---



---

## 19. Live Site Duplicate Pages & Index.html Canonicalization (Owner Directive)

### 19.1 Index.html vs Root URL Issue
- **Problem**: `https://broservice.in.th/index.html` returns 200 OK and same content as `https://broservice.in.th/`
- **Risk**: Duplicate content - two URLs serving identical content
- **Required Fix**:
  - `index.html` should return 301 redirect to `/` (canonical root)
  - OR `index.html` should return 404/410 (removed entirely)
  - Root `/` must be the single canonical homepage
  - Update `.htaccess` with redirect rule: `Redirect 301 /index.html /`
  - Ensure sitemap.xml lists only `/` not `/index.html`

### 19.2 Language Homepage Canonicalization
- **EN**: `https://broservice.in.th/` (canonical)
- **RU**: `https://broservice.in.th/ru/` (canonical) — NOT `/ru/index.html`
- **TH**: `https://broservice.in.th/th/` (canonical) — NOT `/th/index.html`
- **HE**: `https://broservice.in.th/he/` (canonical) — NOT `/he/index.html`
- All language `index.html` files must redirect to their directory root

### 19.3 Full Duplicate Page Audit (All Languages)
Test every page on all 4 languages for:
- [ ] Duplicate content across language variants (same text in different languages = expected, but same URL patterns = issue)
- [ ] Index.html vs directory root duplicates
- [ ] Trailing slash consistency (`/ru` vs `/ru/`)
- [ ] Case sensitivity (`/Ru/` vs `/ru/`)
- [ ] WWW vs non-WWW (enforce single via redirect)
- [ ] HTTP vs HTTPS (enforce HTTPS)
- [ ] Mobile subdomain vs main (if any)

### 19.4 Sitemap.xml Fixes
- Current: 61 URLs in sitemap, 80 actual pages
- Must include all 80 indexable pages with correct canonical URLs
- Remove any `/index.html` entries, use directory roots
- Each language page must have proper `hreflang` alternates
- `lastmod` dates must be accurate

### 19.5 Canonical & Hreflang Verification
- Every page has self-referencing absolute canonical
- Hreflang reciprocal for all 4 languages + x-default
- No hreflang pointing to missing/404 pages
- Canonical matches the URL in sitemap

### 19.6 Test Plan
1. Fetch `https://broservice.in.th/index.html` → expect 301 to `/`
2. Fetch `https://broservice.in.th/ru/index.html` → expect 301 to `/ru/`
3. Fetch `https://broservice.in.th/th/index.html` → expect 301 to `/th/`
4. Fetch `https://broservice.in.th/he/index.html` → expect 301 to `/he/`
5. Crawl all 80 pages → verify single canonical per content
6. Check robots.txt doesn't block indexable pages
7. Validate sitemap.xml with xmllint

## 14. SEO, JSON-LD & Technical Requirements (from 4-20 proposal.md)

---

## 15. Visual Content Requirements (from 4-20 proposal.md)

### 15.1 Images
- **Hero image** (800×533px minimum) — thematic photo matching the page topic
- **Content images** — 2-5 per page showing products, equipment, or processes
- **Original archive photos** — restored from backup/Wayback Machine
- **Consistent style** — all images either product shots or infographics
- **Minimum 1 image per page**
- **Alt-texts on all images**
- **Preserve original filenames** for SEO
- WebP + srcset + AVIF optimization
- LCP hero not lazy-loaded, `fetchpriority="high"`

### 15.2 Lists
- **Bullet lists** for product features, pros/cons, step-by-step
- **Numbered lists** for instructions, growth stages, usage guides
- **Table-style comparison lists**
- **Checklist items** with `<input type="checkbox">` for interactive guides

### 15.3 Infographics
- **Service process infographics** — step-by-step visual guides
- **Comparison charts** — service comparison, pricing, coverage areas
- **Before/after visuals** — results with/without service

### 15.4 Diagrams & Comparison Charts
- **Setup diagrams** — service workflow, team structure
- **Comparison tables** — side-by-side specs, prices, service areas
- **Interactive SVGs** where possible (diagrams, charts)
- **Every visual MUST have `alt` text and schema markup where applicable**
- **Mobile-optimized** — stack/scroll on small screens

### 15.5 Implementation
- All visuals in **responsive SVG/HTML** where possible
- Infographics as **high-res images** (1200px wide, properly compressed)
- Comparison tables as **HTML tables** with responsive design
- Optimize for **mobile** — stack/scroll, not side-by-side on small screens

---

## 16. Design System & Components (from 4-20 proposal.md)

### 16.1 Color Scheme
- **Brand color**: `#4bd12e` (green) — from 4-20 proposal
- **Supporting palette**: dark/light variants, bg, text, border
- Consistent across all 4 languages

### 16.2 Typography
- **Headings**: Inter / Manrope (modern grotesque)
- **Body**: 16px+, 1.6 line height, readable
- Support for all 4 languages (EN/RU/TH/HE)

### 16.3 Required Components
| Component | Purpose |
|---|---|
| `HeroInfo` | Hero with large title + Direct Answer |
| `FAQBlock` | Accordion with JSON-LD FAQPage |
| `ServiceTable` | Service comparison (features, pricing, coverage) |
| `AreaMap` | Service area map without implied office |
| `GrowCalendar` | Seasonal service calendar |
| `ChemicalDiagram` | Technical specification diagrams |
| `ComparisonTable` | Service/plan comparison |
| `DisclosureBanner` | Legal/medical disclaimer |
| `SourceCitation` | Research/source references block |
| `RelatedServices` | Related content with internal links |

### 16.4 Responsive Breakpoints
320 / 375 / 390 / 430 / 768 / 1024 / 1440 / 1920px
- No horizontal scroll
- Font ≥ 16px
- Touch targets ≥ 44×44px
- Burger menu on mobile
- Tables → cards on mobile, columns on desktop

---

## 17. Keyword Research & SERP Analysis (from 4-20 proposal.md)

### 17.1 Objective
Analyze current search engine results to identify high-potential queries and create dedicated landing pages.

### 17.2 Tasks
- [ ] **Analyze top SERP competitors** for Koh Phangan service queries in all 4 languages (EN, RU, TH, HE)
- [ ] **Identify content gaps** — what are competitors ranking for that we don't have?
- [ ] **Find trending/long-tail queries** with search volume potential
- [ ] **Create landing pages** for identified keywords:
  - Each page optimized for a specific query intent
  - Featured Snippet targeting (position 0)
  - FAQ schema for voice search
  - "People also ask" optimization
- [ ] **Analyze search intent** (informational, commercial, transactional) per query

### 17.3 Types of Landing Pages to Consider
- "What is [service]" / "Как [услуга]" — definition pages
- "[Service] vs [service]" — comparison pages
- "How to [action]" / "Как [действие]" — guide pages
- "Best [category]" / "Лучшие [категория]" — review/roundup pages
- "[Problem] and [service]" — problem-specific pages
- Area-specific pages — neighborhood/beach-specific service pages
- Beginner guides — first-time customer guides

### 17.4 SEO Data Sources
- Google Search Console (if connected)
- Ahrefs / Semrush / SimilarWeb
- Google Trends
- "People also ask" boxes
- Related searches at bottom of SERP
- AnswerThePublic

### 17.5 Target Metrics
- [ ] 20+ landing pages in wave 1
- [ ] Each page targets 1 primary + 3-5 secondary keywords
- [ ] Featured Snippet targeting on 80%+ of pages
- [ ] Minimum 1000 words per pillar page, 800 per spoke

---

## 18. Web Archive & Legacy Content Migration (from 4-20 proposal.md)

### 18.1 Wayback Machine URLs for 4-20.com.ua
- **Homepage (2024, latest)**: https://web.archive.org/web/20240526205918/https://4-20.com.ua/
- **Homepage (2022, pre-shutdown)**: https://web.archive.org/web/20220314165757/https://4-20.com.ua/
- **Homepage (2021, Dec)**: https://web.archive.org/web/20211204074843/https://4-20.com.ua/
- **Homepage (2019)**: https://web.archive.org/web/20191015184456/https://4-20.com.ua/
- **Homepage (2017, first HTTPS)**: https://web.archive.org/web/20171013202720/https://4-20.com.ua/
- **Homepage (2015, earliest)**: https://web.archive.org/web/20151028203155/http://4-20.com.ua/

### 18.2 409 Original Images
- **Source**: `archive/cdx-index.txt` (743 entries)
- **Types**: 233 JPEG, 163 PNG, 12 GIF, 1 ICO
- **Download ALL** → `public/images/original/` — NEVER delete
- Create optimized copies (WebP, srcset, AVIF) in `public/images/`

### 18.3 200+ Pages from Archive
- Inventory all archived pages from `cdx-index.txt`
- Migrate everything — do not lose anything
- Improve and supplement content
- Never remove existing content — only add and improve
- All 4 languages must be complete

---



### 14.1 Title & Meta Description
- **Title**: ≤70 characters per page per language
- **Description**: 50–165 characters per page per language
- Each page must have unique, descriptive title and meta description
- No keyword stuffing; title must reflect page content

### 14.2 JSON-LD Structured Data (Required on Every Page)
- **Article** schema on all blog/informational pages
- **FAQPage** schema — visible FAQs only; JSON-LD must match visible content exactly
- **HowTo** schema on instructional/service pages
- **MedicalWebPage** schema where health claims appear (with proper disclaimer)
- **BreadcrumbList** — from visible site trail; single-item homepage breadcrumb removed
- Validate against schema.org; fix meaningful errors

### 14.3 Open Graph & Social Metadata
- **og:title**, **og:description**, **og:image** on every page
- **Twitter Cards** summary_large_image format
- Every image URL must resolve

### 14.4 Sitemap & Hreflang
- **Sitemap** with all language versions (via sitemap generator)
- **Hreflang** for all language equivalents (EN/RU/TH/HE + x-default)
- Canonical URLs absolute and self-referencing
- Only canonical, indexable, intended 200-status pages in sitemap
- Exclude 404 pages, redirects, noindex pages and duplicates

### 14.5 Robots.txt
- Reference correct live sitemap
- Do not block important HTML, CSS, JS or image resources
- Allow GPTBot, ClaudeBot, Google-Extended, CCBot (owner-approved policy)
- Cloudflare-managed effective live response still required verification

### 14.5 llms.txt & llms-full.txt
- **llms.txt**: AI-readable content index describing real services, locations, languages and contact routes
- **llms-full.txt**: Full version with all page data
- Do not add claims absent from visible pages

### 14.5 Performance Targets (from proposal)
- **Lighthouse**: Performance ≥ 90, SEO 100, A11y ≥ 95
- **Core Web Vitals**: LCP ≤ 2.5s, INP ≤ 200ms, CLS ≤ 0.1
- AVIF/WebP + lazy loading
- CSS/JS minification
- Critical CSS inline

### 14.6 Legal Requirements (from proposal)
- 18+ age gate / disclosure
- Medical disclaimers on all health-related pages
- "Legal Information" page (jurisdictions, disclaimers)
- Cookies / GDPR consent (if EEA traffic)
- Disclaimer text (all languages): ⚠️ This information is for educational and informational purposes only. It does not constitute medical advice. Consult a qualified healthcare professional before making any decisions.

### 14.7 Already Done (from proposal, Do Not Break)
- Sep 2026: New layout applied (32 HTML pages from optimized-4-20-site/)
- Sep 2026: 4 missing auto-flowering strain pages added
- Sep 2026: Mobile menu fixed (hamburger + dropdowns on touch)
- Sep 2026: Script.js added to all pages
- Sep 2026: 133 original images restored from Web Archive
- Sep 2026: 48 missing photos replaced from archive
- Sep 2026: Images distributed between paragraphs on all pages
- Sep 2026: sitemap.xml (38 URLs), robots.txt, .nojekyll
- Sep 2026: Original intro banner + header search restored
- Sep 2026: All 36 pages HTML-validated ✅
- Sep 2026: GitHub Pages prototype: 200 OK
- Sep 2026: RU/UK/EN/ES routing structure
- Sep 2026: hreflang in header
- Sep 2026: Astro project with MDX, sitemap
- Sep 2026: Content guide (CONTENT-GUIDE.md)
- Sep 2026: Content plan 20 pages per language (CONTENT-PLAN.md)
- Sep 2026: Brand design system (colors, typography, components)
- Dec 2026: Archive index (cdx-index.txt) with 743 entries
- Dec 2026: Comprehensive ТЗ in Issue #3



### 13.1 Content Gathering from Authoritative Sources
- **Requirement**: Content for the site must be gathered from **4-5 different authoritative sources** per topic/service area
- Sources should include:
  - Official Thai government tourism/business sites
  - Local Koh Phangan business directories and associations
  - Verified industry standards and best practices
  - Local news/guides with established reputation
  - Academic or industry publications where relevant
- **No content fabrication**: All claims must be traceable to specific sources with URLs
- Maintain a source log for each page/section with reference URLs

### 13.2 Legacy Site Migration (04:20 / ВПР Хве)
- **Old site identifier**: "04:20" / "ВПР Хве" (likely referencing previous version or related property)
- **Full content migration required**:
  - All existing pages, text content, images, and structure
  - Complete translation of all migrated content into EN/RU/TH/HE
  - Preserve all SEO value (URLs, redirects, canonical signals)
  - No content loss during migration
  - Map old URLs to new structure with 301 redirects
- **Content audit of legacy site**:
  - Inventory all pages on old 04:20 site
  - Identify unique/valuable content not yet on current site
  - Prioritize migration of high-traffic, high-conversion pages
  - Preserve all structured data, schema markup, and metadata

### 13.3 Quality Gates for Migrated Content
- [ ] Source attribution documented for every migrated section
- [ ] All 4 languages (EN/RU/TH/HE) fully translated
- [ ] SEO metadata preserved/improved (titles, descriptions, canonical, hreflang)
- [ ] Images migrated with proper alt text and WebP optimization
- [ ] Structured data validated against schema.org
- [ ] No broken links, orphan pages, or duplicate content
- [ ] 301 redirect map created and tested


# Task: 4-20 Migration to BroService — 2026-12-10

## Status
- **Branch**: main (clean)
- **Commits pushed**: f76422a → 18afa89 → f4ad605
- **Live site**: https://broservice.in.th/
- **Server**: 138.201.10.206:740 (user adfotoco, key id_rsa_broservice_nopass), path ~/public_html/broservice.in.th/

## Completed steps
1. ✅ Fonts downloaded & converted (Manrope TTF→WOFF2, Space Grotesk WOFF2, inter-cyrillic/hebrew/etc.) → fonts.css written.
2. ✅ CSS/JS for theme toggle, scroll-spy, TOC, «In short», chips, FAQ unification (bs-agency3.js, bs-agency4.css, bs-agency5.css).
3. ✅ Replaced all Unsplash 404 links with local gallery images (404.html, ru/404.html, th/404.html, he/404.html — 16 replacements each via script).
4. ✅ Image optimization: all service hero JPEGs → WebP (ac-service.webp, cleaning.webp, plumber.webp, electrician.webp, handyman.webp, bike-service.webp, water-delivery.webp, flower-delivery.webp, phone-repair.webp, etc.).
5. ✅ Picture wrapper `<picture><source webp><img src jpg></picture>` added on 40 service pages (ac-service-koh-phangan … phone-tech-repair-koh-phangan).
6. ✅ ac-service.jpg replaced by kp-beach.jpg (gallery photo, higher quality, 48KB WebP).
7. ✅ Infographics SVGs present (12 files: ac-prices*.svg, water-prices*.svg, party-month*.svg).
8. ✅ Sticky header shadow, reading progress, back-to-top, pointer spotlight on nav.
9. ✅ JSON-LD FAQPage blocks added to service pages (7 pages on broservice.in.th).
10. ✅ SEO titles optimized (≤70 chars), canonical/hreflang fixed per locale.
11. ✅ Sitemap.xml 77 URLs (100% coverage).
12. ✅ Broken links fixed (../service/ → ../../service/).
13. ✅ Footer heading hierarchy fixed (h4→h2 in 76 files; .footer-col h2 selector).
14. ✅ Dark theme NOT enabled (light default per Kim instruction).

## Remaining items (minor/future)
- .htaccess 301 redirects from /index.html → / (needs owner approval).
- Localized hubs RU/TH/HE: 135 pages thin (~92-word EN stubs); translation children running (RU 45/45 done, TH 44/45, HE 24/45).
- Info menu duplicate fix applied locally (78 pages nav=1 drawer=1); push not yet deployed (awaiting Kim decision).
- Live multi-viewport verification of key pages across 7 widths (2560×1080, 1920×1080, 1440×900, 1280×800, 1024×768, 768×1024, 390×844) — pending.
- Donation pages 4-20 real crypto addresses still needed (en/donate/, ru/donate/, uk/donate/, he/donate/, es/donate/) — flagged.
- Mobile checks pending after hub/category files arrive.
- Emoji PIL render path failed earlier; glyph tiles used instead.
- No dark theme toggle implemented yet (Kim said maybe later).

## Deploy status
- Archive created: /tmp/img-changes-20261210.tgz (702K, 42 entries).
- Scp'd to adfotoco@138.201.10.206:/tmp, then `ssh` deploy into ~/public_html/broservice.in.th/ — completed (chmod 644/755, dirs 755).
- Last commit on main: f0365b9 (local, 11 files). Push NOT done — pending Kim decision.
- Backup: ~/backups/pre-agency-20261210-045450.tar.gz etc.

## Notes
- Whisper transcription of user voice message (15:03) was blocked by OpenAI credit limit; content read as "Ты разбираешься, а уйдё с общением." — interpreted as Kim asking me to stop chatting and just do the work.
- TASK_STATE.md at /Users/andromeda/.openclaw/workspace/memory/tasks/4-20-migration-20261210/state.md.

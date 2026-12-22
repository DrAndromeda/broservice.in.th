# TASK_STATE — TZ BroService 22.12.2026: проекты + услуги Koh Phangan

## ВАЖНО (from AGENTS.md/Kim rules)
- Live-проверка обязательна (broservice.in.th), мультивьюпорт 7 ширин.
- Бэкап перед правками; деплой tar+scp+chmod 644+md5; после push проверить live.
- Не выдумывать факты/цены/отзывы. Ким = владелец.
- Channel: этот WebChat + зеркало в Telegram.

## АУДИТ (завершён 22.12 ~06:10)
- Стек: статический HTML, EN корень, /ru /th /he подпапки, HE dir="rtl".
- Хром сайта: header+nav+drawer+footer+usp-bar+sticky-cta (см. water-delivery EN).
- Деплой: tar → scp на сервер → chmod 644 → md5 local==server. Сервер: broservice (см. ~/Downloads/OpenClaw/01-backups/ журналы).
- info-страницы генерятся tools/build_info_pages.py из tools/info_content/{en,ru,th,he}/<slug>.json (44 слага × 4 языка). Формат JSON: title, description, h1, direct_answer, sections, table, faq, related, images.
- ВНИМАНИЕ: build_info_pages.py НЕ запускать на слаге "info" (перезапишет редизайн хаба) — правило из TASK_STATE прежней задачи.
- Карточки-фото: /assets/images/info-cards/<slug>.webp обязательны с ?v= параметром (CF Polish портит кэш; v=20261211hub актуальный).

## НАЙДЕННЫЕ ПРОБЛЕМЫ (существующие EN проектные страницы)
- /info/4-20-project/ — ВЫДУМАННЫЕ цены (800-1200 THR/г!), отзывы 4.8/5 (127), «диспенсери», RU-текст в EN странице. Реальный 4-20.in.th = ОБРАЗОВАТЕЛЬНЫЙ справочник (63 статьи, RU/UK/EN/ES/HE), НЕ магазин.
- /info/forma-architecture/, /info/creativelab-agency/, /info/crystalwater-project/, /info/broservice-project/ — EN only, нет hreflang/canonical/full chrom, выдуманные детали.
- sitemap.xml уже ссылается на ru/th/he версии проектных страниц → сейчас это 404 на live. Требуется создать.
- Данные контакты BroService: WhatsApp +66 80-870-5704, Telegram @BroService_kpg_bot, LINE @broservice, info@broservice.in.th, FB/IG broservice.kohphangan. Часы: 8:00-20:00 ежедневно (по EN канону).
- 4-20: НЕ ссылаться на старые домены (4-20.com.ua) — только 4-20.in.th (правило ТЗ §16).

## ПЛАН
1. [x] Аудит
2. [x] Факты (live-домены 200: forma, creativelab, 4-20.in.th, crystalwater.kiev.ua, broservice)
3. [ ] Структура URL + контент-планы
4. [ ] EN страницы (переделать 4 проектных + создать 3 услуги)
5. [ ] RU/TH/HE (12 переводов проектных + 12 услуг) — 28 страниц
6. [ ] SEO: canonical, hreflang, OG, schema, sitemap
7. [ ] Тесты локальные: html-валидность, hreflang-симметрия, ссылки
8. [ ] Мультивьюпорт локально (Playwright, 7 ширин)
9. [ ] Деплой tar+scp, live-проверка всех URL × 4 языка
10. [ ] Коммит+push, отчёт

## URL СТРУКТУРА
Проекты (в /info/, существующие слаги):
- /info/4-20-project/ (+ru/th/he) — переделка
- /info/forma-architecture/ (+ru/th/he) — переделка
- /info/creativelab-agency/ (+ru/th/he) — переделка
- /info/crystalwater-project/ (+ru/th/he) — переделка
- /info/broservice-project/ (+ru/th/he) — переделка
Услуги (в корне, как существующие услуги):
- /well-drilling-koh-phangan/ (+ru/th/he)
- /sound-healing-koh-phangan/ (+ru/th/he)
- /private-yoga-koh-phangan/ (+ru/th/he)

Формат: каждая страница = полный хром (header/nav/drawer/footer/sticky-CTA) на базе water-delivery шаблона, hreflang 5 ссылок, canonical, OG, JSON-LD (Service+FAQPage+BreadcrumbList), FAQ <details>, unique content, таблицы с data-label для мобильных карточек.

## ФАКТЫ (проверено 22.12.2026)
- FORMA: architecture & design-build studio on Koh Phangan; villa design, construction, interiors, project management. Домен forma.in.th (200).
- CreativeLAB: creative marketing agency, Koh Phangan → Koh Samui, Koh Tao; ads, social, photo, video. Домен creativelab.in.th (200). Также «Website by creativelab.in.th» в футере BroService.
- 4-20: fact-based cannabis reference (63 статьи, 65 источников, 5 языков RU/UK/EN/ES/HE); cannabinoids, terpenes, growing, consumption, law, tools, FAQ. Домен 4-20.in.th (200). НЕ магазин.
- Crystal Water: производитель/доставка очищенной воды Бровары/Киев (MODX, RU/UA версии). Домен crystalwater.kiev.ua (200).
- BroService: услуги для домов на Koh Phangan; контакты выше; «Your Local Service Team on Koh Phangan».
- Новые услуги (well drilling, sound healing, private yoga): подтверждённых данных о реальном исполнителе НЕТ → страницы строим как информационно-предварительные: «запросить оценку/консультацию», роль BroService = coordination/arranging, без цен/гарантий/расписаний. Это допускает ТЗ §16.

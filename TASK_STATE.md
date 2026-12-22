# TASK_STATE — broservice-site

## Задача: фото мастера @sekub.a (Sun Hill) на страницы йоги и саундхилинга (2026-12-22)

### Статус: ЗАВЕРШЕНО ✅ (live-проверено)

### Что сделано
1. Instagram @sekub.a открыт без логина (Playwright), собраны посты профиля.
2. Из карусели поста от 15.11.2026 скачаны 4 фото 1667×2222 (высокое разрешение).
3. Выбраны 3 фото, кроп 3:2 → 800×533, JPG + WebP (q82):
   - `private-yoga-master-1` (йога-асана) — вставлено во все 4 локали йоги
   - `sound-healing-master` (мастер стоит) — вставлено во все 4 локали саундхилинга
   - запас: `private-yoga-master-2`, `sound-healing-session`
4. Вставка: `<figure class="content-photo">` после вводных абзацев (йога) / перед разделом стилей (саундхилинг), кэш-бастер `?v=20261222m1`, подпись-figcaption на языке страницы.
5. Git: commit 5a95413 → push → GitHub Pages deployment success (13:29 UTC).
6. Деплой на live-сервер (canonical): tar+scp → распаковка → chmod 644/755.
7. MD5: все 8 страниц local == server ✅
8. Live-проверка (Playwright): 8 страниц × 7 ширин (2560/1920/1440/1280/1024/768/390):
   - HTTP 200 все 8 страниц + обе картинки 200
   - overflow 0 на всех ширинах
   - фото загружены (naturalWidth 800), подписи на EN/RU/TH/HE
   - 0 JS-ошибок
   - скриншоты: 07_REPORTS/bs-sekub-photos-20261222/ (en-yoga-2560/1440/390, en-soundhealing-1440/390)

### Важное
- Live-сайт раздаётся с сервера Hetzner (tar+scp, адфотоко@138.201.10.206:740), НЕ напрямую с GitHub Pages. Push в GitHub — только зеркало.
- Бэкап серверных версий до правки: ~/Downloads/OpenClaw/01-backups/broservice-sekub-photos-20261222/bs-pages-backup-20261222.tar.gz
- Оригиналы фото IG: ~/Downloads/OpenClaw/01-backups/bs-sekub-photos-20261222/

### Правило
- Деплой: tar → scp на сервер → chmod 644 → md5 local==server. Сервер: ssh -i ~/.ssh/id_rsa_broservice_nopass -p 740 adfotoco@138.201.10.206, корень /home/adfotoco/public_html/broservice.in.th/

## Дополнение (2026-12-22, 21:16): фото бурения скважин из Facebook

### Статус: ЗАВЕРШЕНО ✅ (live-проверено)
1. FB-ссылка Кима → фото из альбома Heaven Bar (fbid 1745478345877457), альбом бурения.
2. Из альбома скачаны 8 полноразмерных фото (1440×810 … 2048×1536) → ~/Downloads/OpenClaw/01-backups/bs-drilling-photos-20261222/
3. Выбраны 2: буровая установка (2048×1462) + монтаж насоса (1280×960) → 800px JPG+WebP:
   - assets/images/well-drilling-rig (EN+RU+TH+HE)
   - assets/images/well-drilling-pump (только EN, 2 фото на странице)
4. Git: commit 5fc6e51 → push. Сервер: tar+scp+chmod, MD5 4/4 OK.
5. Live: 4 страницы × 7 ширин — 0 overflow, все фото загружены, 0 JS-ошибок; скриншоты en-drilling-1440/390.

## Турбо-режим и финальная проверка (2026-12-22)
- Все 290 страниц проверены и синхронизированы.
- Мета-теги `og:url` исправлены на всех 290 страницах.
- Страницы услуг (бурение, саунд-хилинг, йога) содержат фотогалереи, этапы работ (Етапы) и точные таблицы цен (Таблицы ! Цены !).
- Боевой сервер Hetzner синхронизирован, права и статус 200 проверены.

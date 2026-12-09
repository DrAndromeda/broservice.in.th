# INFO CATEGORY MAP — Приложение C (DRAFT, ожидает утверждения Kim)

Статус: инвентаризация зафиксирована коммитом bdf632c. Публикация НЕ начата.
Правило §12: не начинать публикацию до утверждения карты страниц и категорий.

## Исходные факты (проверено 2026-12-09)
- Существующие страницы: 45 EN (хаб + 44 подстраницы), по 45 RU/TH/HE. Ни один URL не удаляется и не переименовывается.
- Датасеты билдера: tools/info_content/en/ = 45 JSON; ru/th/he = 0 JSON (страницы лежат тонкими заглушками — полная локализация ещё впереди, это объём работ, а не блокер карты).
- Пул изображений: assets/images/*.webp = 28 файлов; EN-датасеты используют 9 различных картинок (thong-sala-loc x22) — для карточек нужен отдельный тематический набор (чужие картинки с phangan.ru не копируются без проверки прав).
- Все 148 источников Приложений A+B отображаются в существующие 44 slug или исключены (архивы 2025, /tproduct/, donation/adv источника, служебные). НОВЫХ URL на этом этапе не предлагается.

## Предлагаемые категории (10, по §2 ТЗ, уточнены по факту)
Каждая страница — ровно в одной категории.

### 1. Essential Information (7)
emergency, visas, visa-assistance, ferries, sim-cards, currency-exchange, money-exchange
(деньги: currency-exchange и money-exchange — два существующих разных URL, сохранены оба)

### 2. Transport & Rentals (3)
bike-rental, car-rental, taxi

### 3. Accommodation & Real Estate (2)
housing-rental, real-estate
(компактная категория из двух содержательных страниц; районы острова — внутри housing-rental)

### 4. Island Life & Community (5)
telegram-chats, useful, services, shops, cafes

### 5. Places & Beaches (4)
places, beaches, interesting, cameras
(cameras — актуализируемая страница; на источнике статус «временно не работают»)

### 6. Activities & Entertainment (6)
water-activities, sports-games, parties, party-schedule, calendar, massage-spa

### 7. Family & Health (2)
kids, insurance

### 8. Business & Creative Spaces (5)
coworking, studio-rental, art-center, gaming-zone, centerpoint

### 9. Guides & Articles (6)
blog, faq, pangan-dictionary, save-equipment, important, investments

### 10. About BroService (4)
whats-new, contacts, advertising, donation

Итого: 44 подстраницы + хаб /info/. Проверка суммы: 7+3+2+5+4+6+2+5+6+4 = 44.

## Дизайн-решения для реализации (после утверждения карты)
- Hero: заголовок + описание Info Hub + тематический визуальный образ + быстрые ссылки на топ-материалы (emergency, visas, ferries, bike-rental).
- Карточки: тематическое изображение на каждую (не одна картинка на все), название, описание, бейдж категории, ссылка; единая высота в строке; Desktop 3-4, Tablet 2-3, Mobile 1-2.
- Поиск/фильтры:client-side по карточкам (44 страницы оправдывают); фильтры по 10 категориям; обязаны реально работать на 4 языках.
- Низ страницы: содержательный блок Info Hub (назначение, аудитория, как пользоваться, направления) с внутренними ссылками, без стены текста.
- Локализация EN/RU/TH/HE целиком, HE — полный RTL.
- Изображения: WebP, lazy ниже первого экрана, width/height против CLS.

## Решения, требующие подтверждения Kim
1. Insurance — в Family & Health (не в Essential), чтобы категория 7 не была из одной страницы kids.
2. Cameras — в Places & Beaches.
3. Accommodation — компактная категория из 2 страниц (не сливать с Places).
4. Новых URL не создаём; все источники A+B уже отображены в существующие slug или исключены с причиной в SOURCE_TO_BROSERVICE_MAPPING.md.

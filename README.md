# BroService.in.th — source

Live: https://broservice.in.th/ (cPanel, Cloudflare DNS/proxy in front)

## /info/ hub — CANON (2026-12-11)

- **Live design = `tools/build_info_hub.py` output**: hero + live search +
  category filters + 40-card grid + bottom block + FAQ, all 4 languages
  (EN/RU/TH/HE). Build: `python3 tools/build_info_hub.py --lang en|ru|th|he`.
- ⚠️ **Do NOT run `tools/build_info_pages.py` on slug `info`** — it overwrites
  the redesign with the old text-sections page. (Its `infohub_block.html`
  injection is only a legacy safety net.)
- Server backups of the hub: `_backup_hub_redesign_20261211-154935/`,
  `_backup_hub_vhub_20261211-155636/`.

## Card photos — DO NOT drop the version query

All 40 card previews reference `assets/images/info-cards/*.webp?v=20261211hub`.

**Never remove the `?v=` param.** Cloudflare Polish recompresses these WebP
files into 2–4 KB "poster" versions and caches them for a year
(`cache-control: immutable`). Bare URLs serve the poisoned poster copies
(e.g. emergency.webp: 2154 B / 799 colors via CF vs 98942 B / 78806 colors at
origin). The versioned URL bypasses the poisoned cache entry. Bump the version
whenever the images change; only drop it after Polish is turned off/lossless
in the Cloudflare panel **and** the cache is purged for
`/assets/images/info-cards/*.webp`.

Origin files are intact (md5 local == server). Four files are genuinely small
illustrations, not Polish damage: cameras (2802 B), studio-rental (2522 B),
telegram-chats (3068 B), useful (3576 B).

## Cloudflare panel TODO (Kim)

Speed → Optimization → Polish: **Off** (or Lossless), then Caching → Purge
Cache by URL for `https://broservice.in.th/assets/images/info-cards/*.webp`.
(The API token recorded in Obsidian `Cloudflare.md` returns 401 — invalid.)

## Topic pages /info/<slug>/ — hero photo rule

Every topic page's hero figure must show **its own hub preview photo**:
`info-cards/<slug>.webp?v=20261211hub` (+ `<slug>.jpg` fallback, same version).
Do not revert heroes to generic district photos. ⚠️ `build_info_pages.py`
regenerates topic pages from JSON and will drop this hero on rebuild —
re-apply after any rebuild until the replacement is baked into the builder.

# ayirboshlash.uz

O'zbekiston banklaridagi valyuta kurslarini yig'uvchi (scraper) + statik veb-sayt + ixtiyoriy Telegram bot.

## Arxitektura

| Qism | Vazifasi | Qayerda ishlaydi | Narx |
|------|----------|------------------|------|
| **Scraper** (`main.py` + `scrapers/`) | 30 ta bank kursini yig'adi | GitHub Actions (cron, kuniga 2 marta) | Bepul |
| **Database** | Kurslarni saqlaydi | Neon (serverless Postgres) | Bepul |
| **Veb-sayt** (`index.html` + `rates.json`) | Kurslarni ko'rsatadi | GitHub Pages (statik) | Bepul |
| **Telegram bot** (`telegram_bot.py`) | Kanalga rasm yuboradi | GitHub Actions (ixtiyoriy) | Bepul |
| **API** (`api/main.py`, FastAPI) | Lokal/ixtiyoriy JSON API | Lokal | — |

Ma'lumot oqimi: **Actions scraper → Neon Postgres → `build_site.py` → `rates.json` → GitHub Pages**.
Doimiy ishlab turadigan server umuman kerak emas.

## Deploy (qisqacha)

1. Repo ni GitHub ga push qiling (public).
2. [neon.com](https://neon.com) da bepul Postgres oching, `db/schema.sql` ni bir marta ishga tushiring.
3. Repo **Settings → Secrets and variables → Actions** ga 5 ta DB sirini qo'shing: `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASS`.
4. **Settings → Pages → Source → GitHub Actions** ni tanlang.
5. **Actions → Exchange scraper → Run workflow** bilan ishga tushiring.

To'liq qadamlar repo bilan birga berilgan yo'riqnomada.

## Lokal ishga tushirish

```bash
cd ayirboshlash
cp .env.example .env          # DB ma'lumotlarini to'ldiring
pip install -r requirements.txt
playwright install chromium
psql ... -f db/schema.sql      # jadvallarni yarating

python main.py                 # bitta scrape (chiqib ketadi)
python main.py --loop          # uzluksiz (har SCRAPE_INTERVAL daqiqada)
python build_site.py           # site/ ni yasaydi
uvicorn api.main:app --reload  # ixtiyoriy: lokal API
```

## Telegram bot (ixtiyoriy)

`TELEGRAM_BOT_TOKEN` va `TELEGRAM_CHANNEL_ID` sirlarini qo'shsangiz, har scrape'dan keyin
Actions avtomatik kanalga rasm yuboradi. Qo'shmasangiz — bu qadam o'tkazib yuboriladi.

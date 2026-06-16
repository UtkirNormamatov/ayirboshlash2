"""
Statik sayt yasaydi (GitHub Pages uchun).

Bazadagi eng so'nggi kurslarni `site/rates.json` ga yozadi va
`index.html` ni `site/` ichiga ko'chiradi. Hech qanday doimiy server kerak emas.

Ishlatish:
    cd ayirboshlash
    python build_site.py
"""

import os
import json
import shutil
from datetime import datetime, date, timezone
from decimal import Decimal

from loguru import logger
from db.database import get_latest_rates

HERE = os.path.dirname(os.path.abspath(__file__))
SITE_DIR = os.path.join(HERE, "site")
INDEX_SRC = os.path.join(HERE, "index.html")


def _jsonify(value):
    """Decimal / datetime kabi turlarni JSON ga moslaymiz."""
    if isinstance(value, Decimal):
        return float(value)
    if isinstance(value, (datetime, date)):
        return value.isoformat()
    return value


def build_rates_json():
    try:
        rows = get_latest_rates()
    except Exception as e:
        logger.error(f"Bazadan o'qishda xato: {e}")
        rows = []

    data = [{k: _jsonify(v) for k, v in dict(r).items()} for r in rows]

    payload = {
        "status": "ok",
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "count": len(data),
        "data": data,
    }
    return payload


def main():
    os.makedirs(SITE_DIR, exist_ok=True)

    # 1) rates.json
    payload = build_rates_json()
    out_json = os.path.join(SITE_DIR, "rates.json")
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)
    logger.success(f"{out_json} yozildi ({payload['count']} ta kurs)")

    # 2) index.html ni ko'chiramiz
    if os.path.exists(INDEX_SRC):
        shutil.copy(INDEX_SRC, os.path.join(SITE_DIR, "index.html"))
        logger.success("index.html ko'chirildi")
    else:
        logger.warning("index.html topilmadi!")

    logger.info(f"Sayt tayyor: {SITE_DIR}")


if __name__ == "__main__":
    main()

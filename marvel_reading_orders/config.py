"""
config.py
Project configuration and seed site definitions.
Update SEED_SITES to add or remove seed sources.
"""

from pathlib import Path

# Edit these to point at the seed sites you selected

SEED_SITES = {
    "ComicBookReadingOrders": "https://www.comicbookreadingorders.com/marvel",
    "ComicBookTreasury": "https://www.comicbooktreasury.com/marvel-reading-order",
}

USER_AGENT = "marvel-reading-orders-bot/0.1 (+https://example.local)"
TIMEOUT = 15 # Seconds

PROJECT_ROOT = Path(__file__).resolve().parent
DATA_DIR = PROJECT_ROOT / "data"
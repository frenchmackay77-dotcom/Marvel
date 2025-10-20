#!/usr/bin/env python3

"""
scraper.py
Fetch seed pages defined in config and extract reading-order data using parsers.
Stores results in cache for downstream processing.
"""

from pathlib import Path
import logging
import requests
from requests.exceptions import RequestException
from typing import Dict, Any, List

from config import SEED_SITES, USER_AGENT, TIMEOUT
from parsers import parse_reading_order_from_html
from cache import Cache

LOG = logging.getLogger("scraper")
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

CACHE = Cache(Path.cwd() / "data" / "cache.json") # Creates data/ when needed


def fetch(url: str) -> str:
    headers = {"User-Agent": USER_AGENT}
    try:
        resp = requests.get(url, headers=headers, timeout=TIMEOUT)
        resp.raise_for_status()
        return resp.text
    except RequestException as exc:
        LOG.error("Request failed for %s: %s", url, exc)
        raise
    
def scrape_site(name: str, url: str) -> Dict[str, Any]:
    LOG.info("Scraping %s -> %s", name, url)
    cached = CACHE.get(url)
    if cached:
        LOG.info("Using cached content for %s", url)
        html = cached
    else:
        html = fetch(url)
        CACHE.set(url, html)
    items = parse_reading_order_from_html(html, source=name)
    return {"source": name, "url": url, "items": items}

def main():
    results: List[Dict[str, Any]] = []
    for name, url in SEED_SITES.items():
        try:
            results.append(scrape_site(name, url))
        except Exception as exc:
            LOG.warning("Skipping %s due to error: %s", name, exc)
    out_path = Path.cwd() / "data" / "scraped_seed_results.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    import json
    with out_path.open("w", encoding="utf8") as fh:
        json.dump(results, fh, ensure_ascii=False, indent=2)
    LOG.info("Wrote %d site results to %s", len(results), out_path)

if __name__ == "__main__":
    main()
"""
parsers.py
Lightweight HTML parsing utilities to extract reading-order lists and basic metadata.
Designed to be tolerant of varied site markup; returns structured, normalised entries.
"""

from typing import List, Dict, Any, Optional
from bs4 import BeautifulSoup

def _text(el) -> str:
    return el.get_text(separator=" ", strip=True)

def parse_reading_order_from_html(html: str, source: Optional[str] = None) -> List[Dict[str, Any]]:
    """
    Attempt to find ordered and unordered lists that look like reading orders.
    Returns list of entries with fields: rank (int or None), title, url (or None), raw_html snippet.
    """
    soup = BeautifulSoup(html, "html.parser")
    results: List[Dict[str, Any]] = []
    
    # Heuristic 1: Explicit Ordered Lists
    
    ols = soup.find_all("ol")
    for ol in ols:
        for idx, li in enumerate(ol.find_all("li", recursive=False), start=1):
            a = li.find("a")
            entry = {
                "rank": idx,
                "title": _text(a) if a else _text(li),
                "url": a.get("href") if a and a.has_attr("href") else None,
                "source": source,
                "snippet": str(li)[:1000]
            }
            results.append(entry)
    
    if results:
        return results
    
    # Heuristic 2: Long Unordered Lists
    
    uls = [u for u in soup.find_all("ul") if len(u.find_all("li", recursive=False)) >= 5]
    for ul in uls:
        for idx, li in enumerate(ul.find_all("li", recursive=False), start=1):
            a = li.find("a")
            entry = {
                "rank": idx,
                "title": _text(a) if a else _text(li),
                "url": a.get("href") if a and a.has_attr("href") else None,
                "source": source,
                "snippet": str(li)[:1000]
            }
            results.append(entry)
            
    if results:
        return results
    
    # Heuristic 3: Headings followed by paragraphs that look like lists (fallback)
    
    for heading in soup.find_all(["h2", "h3", "h4"]):
        nxt = heading.find_next_sibling()
        if nxt and nxt.name == "p":
            lines = _text(nxt).split(".") if "." in _text(nxt) else _text(nxt).split("\n")
            for idx, line in enumerate([l.strip() for l in lines if l.strip()], start=1):
                results.append({
                    "rank": idx,
                    "title": line,
                    "url": None,
                    "source": source,
                    "snippet": line[:1000]
                })
        if results:
            break
        
    return results
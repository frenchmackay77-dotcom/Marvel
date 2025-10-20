"""
cache.py
Tiny on-disk JSON key-value cache with TTL and atomic writes.
Useful for caching raw HTML responses during development.
"""

import json
import time
from pathlib import Path
from typing import Optional, Any

DEFAULT_TTL = 60 * 60 * 24 # 24 Hours

class Cache:
    def __init__(self, path: Path, ttl: int = DEFAULT_TTL):
        self.path = path
        self.ttl = ttl
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            self._write({})
        self._data = self._read()
    
    def _read(self) -> dict:
        try:
            with self.path.open("r", encoding="utf8") as fh:
                return json.load(fh)
        except Exception:
            return {}
        
    def _write(self, data: dict) -> None:
        tmp = self.path.with_suffix(".tmp")
        with tmp.open("w", encoding="utf8") as fh:
            json.dump(data, fh, ensure_ascii=False, indent=2)
        tmp.replace(self.path)
        
    def get(self, key: str) -> Optional[Any]:
        entry = self._data.get(key)
        if not entry:
            return None
        ts = entry.get("_ts", 0)
        if (time.time() - ts) > self.ttl:
            # Stale
            
            try:
                del self._data[key]
                self._write(self._data)
            except KeyError:
                pass
            return None
        return entry.get("value")
    
    def set(self, key: str, value: Any) -> None:
        self._data[key] = {"_ts": int(time.time()), "value": value}
        self._write(self._data)
        
    def clear(self) -> None:
        self._data = {}
        self._write(self._data)
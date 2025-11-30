"""
STORAGE MANAGER – Univerzální datová vrstva JARVIS OS
Autor: JARVIS V9 Architecture
"""

import json
import sqlite3
import os
from typing import Any, Dict, Optional
from pathlib import Path
import threading


class StorageManager:
    """
    Jednotná abstrakce nad:
      • JSON soubory
      • SQLite databází
      • Cache v RAM
    """

    def __init__(self,
                 json_dir: str = "storage/json",
                 db_path: str = "storage/jarvis.db"):
        
        self.json_dir = Path(json_dir)
        self.db_path = Path(db_path)

        self.json_dir.mkdir(parents=True, exist_ok=True)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)

        self.cache: Dict[str, Any] = {}
        self.lock = threading.Lock()

        self._init_sqlite()

    # ------------------------------------------------------------
    #                 SQLite inicializace
    # ------------------------------------------------------------

    def _init_sqlite(self):
        """Vytvoří DB soubor + tabulku, pokud neexistuje."""
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS kv_store (
                    key TEXT PRIMARY KEY,
                    value TEXT
                );
            """)
            conn.commit()

    # ------------------------------------------------------------
    #                     JSON rozhraní
    # ------------------------------------------------------------

    def json_write(self, name: str, data: Any):
        """Uloží data do JSON souboru."""
        path = self.json_dir / f"{name}.json"
        with self.lock:
            with open(path, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2, ensure_ascii=False)

    def json_read(self, name: str) -> Optional[Any]:
        """Načte JSON soubor."""
        path = self.json_dir / f"{name}.json"
        if not path.exists():
            return None

        with self.lock:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)

    # ------------------------------------------------------------
    #                    SQLite rozhraní
    # ------------------------------------------------------------

    def db_set(self, key: str, value: Any):
        """Uloží hodnotu do SQLite."""
        value_json = json.dumps(value)
        with self.lock, sqlite3.connect(self.db_path) as conn:
            conn.execute(
                "REPLACE INTO kv_store (key, value) VALUES (?, ?)",
                (key, value_json)
            )
            conn.commit()

    def db_get(self, key: str) -> Optional[Any]:
        """Načte hodnotu ze SQLite."""
        with self.lock, sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute(
                "SELECT value FROM kv_store WHERE key = ?",
                (key,)
            )
            row = cursor.fetchone()

        if not row:
            return None

        return json.loads(row[0])

    # ------------------------------------------------------------
    #                        CACHE
    # ------------------------------------------------------------

    def cache_set(self, key: str, value: Any):
        with self.lock:
            self.cache[key] = value

    def cache_get(self, key: str) -> Optional[Any]:
        return self.cache.get(key)

    def cache_delete(self, key: str):
        if key in self.cache:
            del self.cache[key]

    # ------------------------------------------------------------
    #                 KOMBINOVANÉ OPERACE
    # ------------------------------------------------------------

    def save(self, key: str, value: Any):
        """
        Full-stack uložená data:
          • Cache
          • SQLite
        """
        self.cache_set(key, value)
        self.db_set(key, value)

    def load(self, key: str) -> Optional[Any]:
        """
        Combined načtení:
          1) Cache (nejrychlejší)
          2) SQLite (fallback)
        """
        cached = self.cache_get(key)
        if cached

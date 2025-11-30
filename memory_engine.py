# ==============================================================
# 🧠 Jarvis Memory Engine - Long-Term Contextual Memory
# Handles: storing, recalling, learning from conversations
# ==============================================================

import os
import json
import sqlite3
import threading
from datetime import datetime

class MemoryEngine:
    def __init__(self, db_file="data/jarvis_memory.db"):
        self.db_file = db_file
        self.memory_lock = threading.RLock()
        self._init_db()
        self.active_context = []
        self.context_limit = 30

    async def initialize(self):
        print("💾 Paměťový engine inicializován...")
        self.load_recent_context()

    def _init_db(self):
        """Inicializace SQLite databáze"""
        os.makedirs("data", exist_ok=True)
        conn = sqlite3.connect(self.db_file)
        conn.execute('''CREATE TABLE IF NOT EXISTS memory (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            role TEXT,
            message TEXT,
            tags TEXT,
            importance REAL DEFAULT 0.5
        )''')
        conn.commit()
        conn.close()

    def add_message(self, role: str, message: str, tags=None, importance: float = 0.5):
        """Uloží zprávu do paměti"""
        if not message.strip():
            return
        with self.memory_lock:
            conn = sqlite3.connect(self.db_file)
            conn.execute(
                "INSERT INTO memory (timestamp, role, message, tags, importance) VALUES (?, ?, ?, ?, ?)",
                (datetime.now().isoformat(), role, message, json.dumps(tags or []), importance)
            )
            conn.commit()
            conn.close()
            self.active_context.append({"role": role, "message": message})
            if len(self.active_context) > self.context_limit:
                self.active_context.pop(0)

    def get_conversation_context(self, limit: int = 20):
        """Vrátí poslední zprávy jako kontext"""
        with self.memory_lock:
            conn = sqlite3.connect(self.db_file)
            cursor = conn.execute("SELECT role, message FROM memory ORDER BY id DESC LIMIT ?", (limit,))
            rows = cursor.fetchall()
            conn.close()
            return [{"role": r, "message": m} for r, m in reversed(rows)]

    def search_memory(self, keyword: str, limit: int = 10):
        """Vyhledá klíčové slovo v paměti"""
        with self.memory_lock:
            conn = sqlite3.connect(self.db_file)
            cursor = conn.execute(
                "SELECT timestamp, role, message FROM memory WHERE message LIKE ? ORDER BY id DESC LIMIT ?",
                (f"%{keyword}%", limit)
            )
            rows = cursor.fetchall()
            conn.close()
            return [{"time": t, "role": r, "message": m} for t, r, m in rows]

    def load_recent_context(self):
        """Načte posledních pár zpráv do aktivní paměti"""
        with self.memory_lock:
            conn = sqlite3.connect(self.db_file)
            cursor = conn.execute("SELECT role, message FROM memory ORDER BY id DESC LIMIT ?", (self.context_limit,))
            rows = cursor.fetchall()
            conn.close()
            self.active_context = [{"role": r, "message": m} for r, m in reversed(rows)]

    def export_memory(self, export_file="data/memory_backup.json"):
        """Export celé paměti do JSON"""
        with self.memory_lock:
            conn = sqlite3.connect(self.db_file)
            cursor = conn.execute("SELECT * FROM memory ORDER BY id ASC")
            data = cursor.fetchall()
            conn.close()
            json_data = [
                {"timestamp": t, "role": r, "message": m, "tags": json.loads(tags or "[]"), "importance": i}
                for _, t, r, m, tags, i in data
            ]
            with open(export_file, "w", encoding="utf-8") as f:
                json.dump(json_data, f, ensure_ascii=False, indent=2)
        print(f"📦 Paměť exportována do {export_file}")
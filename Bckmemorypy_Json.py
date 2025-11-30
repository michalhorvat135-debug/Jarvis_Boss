# ============================================================================
# JARVIS ADVANCED MEMORY MODULE
# ============================================================================

import os
import json
import time
import hashlib
from datetime import datetime

class JarvisMemory:
    def __init__(self, memory_file="jarvis_memory.json"):
        self.memory_file = memory_file
        self.memory = []
        self.load_memory()

    # ------------------------------------------------------------
    # 📥 Načtení paměti ze souboru
    # ------------------------------------------------------------
    def load_memory(self):
        if os.path.exists(self.memory_file):
            try:
                with open(self.memory_file, "r", encoding="utf-8") as f:
                    self.memory = json.load(f)
            except Exception as e:
                print(f"[Memory] Chyba při načítání: {e}")
                self.memory = []
        else:
            self.memory = []

    # ------------------------------------------------------------
    # 💾 Uložení paměti
    # ------------------------------------------------------------
    def save_memory(self):
        try:
            with open(self.memory_file, "w", encoding="utf-8") as f:
                json.dump(self.memory, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"[Memory] Chyba při ukládání: {e}")

    # ------------------------------------------------------------
    # 🧠 Přidání nové položky do paměti
    # ------------------------------------------------------------
    def add(self, role, message, tags=None, importance=0.5):
        entry = {
            "id": hashlib.sha256(f"{time.time()}_{message}".encode()).hexdigest()[:16],
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "role": role,
            "message": message,
            "tags": tags or [],
            "importance": importance
        }
        self.memory.append(entry)
        self.save_memory()

    # ------------------------------------------------------------
    # 🔍 Vyhledání položek v paměti podle klíče
    # ------------------------------------------------------------
    def search(self, keyword):
        return [m for m in self.memory if keyword.lower() in m["message"].lower()]

    # ------------------------------------------------------------
    # 🧹 Vyčištění paměti
    # ------------------------------------------------------------
    def clear(self):
        self.memory = []
        self.save_memory()

    # ------------------------------------------------------------
    # 📊 Přehled posledních zpráv
    # ------------------------------------------------------------
    def get_recent(self, limit=10):
        return self.memory[-limit:]

# ============================================================================
# Testovací sekce (spouští se jen pokud pustíš soubor samostatně)
# ============================================================================
if __name__ == "__main__":
    memory = JarvisMemory()
    memory.add("user", "Jarvisi, zapiš si, že Michal má dnes školu.")
    memory.add("jarvis", "Zapsáno, bráško. Hodně štěstí ve škole!")
    print(memory.get_recent())
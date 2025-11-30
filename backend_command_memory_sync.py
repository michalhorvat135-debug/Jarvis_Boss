# ============================================================
# 🧩 JARVIS CZ - COMMAND MEMORY SYNC
# ============================================================
# Trvalá paměť pro příkazy a akce
# ============================================================

import os
import json
import logging
from datetime import datetime
from modules.memory_engine import MemoryEngine
from config_loader import load_config

# ------------------------------------------------------------
# Inicializace
# ------------------------------------------------------------

config = load_config()
memory = MemoryEngine()

logging.basicConfig(
    filename="logs/command_memory_sync.log",
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

SYNC_FILE = "data/command_history.json"

# ------------------------------------------------------------
# TŘÍDA CommandMemorySync
# ------------------------------------------------------------

class CommandMemorySync:
    def __init__(self):
        if not os.path.exists("data"):
            os.makedirs("data")
        if not os.path.exists(SYNC_FILE):
            with open(SYNC_FILE, "w", encoding="utf-8") as f:
                json.dump({"history": []}, f, indent=4)

    def load_history(self):
        """Načti historii příkazů"""
        try:
            with open(SYNC_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return {"history": []}

    def save_history(self, data):
        """Ulož historii příkazů"""
        with open(SYNC_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

    def sync_command(self, command: str, result: str):
        """Ulož nový příkaz do paměti i historie"""
        data = self.load_history()
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        entry = {
            "timestamp": timestamp,
            "command": command,
            "result": result
        }

        data["history"].append(entry)
        self.save_history(data)
        memory.add_message("user", f"[CMD] {command}")
        memory.add_message("jarvis", f"[RESULT] {result}")

        logging.info(f"✅ Uložen příkaz: {command}")
        return "✅ Synchronizace dokončena"

    def get_summary(self, limit: int = 10):
        """Vrátí poslední příkazy"""
        data = self.load_history()
        return data["history"][-limit:]

# ------------------------------------------------------------
# TEST
# ------------------------------------------------------------

if __name__ == "__main__":
    sync = CommandMemorySync()
    sync.sync_command("otevři google", "OK - web spuštěn")
    print(sync.get_summary())
# ============================================================================
# JARVIS BACKEND - UTILS MODULE
# Pomocné funkce pro logování, čas, hashování a validaci PINu
# ============================================================================

import os
import json
import hashlib
from datetime import datetime

LOG_DIR = "logs"
os.makedirs(LOG_DIR, exist_ok=True)

# ------------------------------------------------------------
# 🕓 Časová značka
# ------------------------------------------------------------
def timestamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# ------------------------------------------------------------
# 🧾 Logování událostí
# ------------------------------------------------------------
def log_event(event_type: str, message: str):
    line = f"[{timestamp()}] [{event_type}] {message}\n"
    with open(os.path.join(LOG_DIR, "jarvis.log"), "a", encoding="utf-8") as f:
        f.write(line)
    print(line.strip())

# ------------------------------------------------------------
# 🔐 Hashování (např. hesla, tokeny)
# ------------------------------------------------------------
def hash_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()

# ------------------------------------------------------------
# 🔑 PIN validace (jen Michal 2580)
# ------------------------------------------------------------
OWNER_PIN_HASH = hash_text("2580")

def verify_pin(pin: str) -> bool:
    """Vrací True jen pokud pin patří Michalovi"""
    if hash_text(pin) == OWNER_PIN_HASH:
        log_event("ACCESS", "Voice PIN ověřen – přístup povolen")
        return True
    else:
        log_event("ACCESS_DENIED", f"Neplatný PIN: {pin}")
        return False

# ------------------------------------------------------------
# 💾 Ukládání JSON dat
# ------------------------------------------------------------
def save_json(file_path: str, data: dict):
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    log_event("SAVE", f"Data uložena do {file_path}")

# ------------------------------------------------------------
# 📂 Načítání JSON dat
# ------------------------------------------------------------
def load_json(file_path: str) -> dict:
    if not os.path.exists(file_path):
        return {}
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)

# ------------------------------------------------------------
# 🧠 Rychlý test
# ------------------------------------------------------------
if __name__ == "__main__":
    log_event("TEST", "Utils modul funguje správně.")
    print("PIN 2580 valid:", verify_pin("2580"))
    print("PIN 1234 valid:", verify_pin("1234"))
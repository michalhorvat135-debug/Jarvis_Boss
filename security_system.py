# ==============================================================
# 🛡️ JARVIS SECURITY SYSTEM - ACCESS CONTROL & MONITORING
# Handles: voice PIN, face recognition (optional), intruder log
# ==============================================================

import os
import json
import time
from datetime import datetime

class SecuritySystem:
    def __init__(self, config):
        self.config = config
        self.pin_code = self.config.get("security.voice_pin", "2580")
        self.log_dir = "security_data/intruders"
        self.active_user = None
        self.is_authenticated = False

        # Zajisti existenci složky pro logy
        os.makedirs(self.log_dir, exist_ok=True)

    # ==============================================================
    # ✅ AUTENTIZACE
    # ==============================================================

    def authenticate(self, input_pin: str) -> bool:
        """Ověří PIN uživatele"""
        if input_pin == self.pin_code:
            self.is_authenticated = True
            self.active_user = "Míša"
            print(f"\n🔓 Přístup povolen. Vítej zpět, {self.active_user}!")
            return True
        else:
            print("\n🚫 Neplatný PIN! Pokus o neoprávněný přístup.")
            self._log_intruder("PIN", input_pin)
            return False

    def face_check(self, detected: bool):
        """Ověří přítomnost rozpoznané tváře (volitelné)"""
        if not detected:
            print("\n🚨 Neznámá osoba před kamerou!")
            self._log_intruder("FACE", "unknown")
            return False
        print("\n✅ Obličej rozpoznán, přístup povolen.")
        return True

    # ==============================================================
    # 🚨 ZÁZNAM NEOPRÁVNĚNÝCH PŘÍSTUPŮ
    # ==============================================================

    def _log_intruder(self, method: str, data: str):
        """Zapíše neoprávněný přístup do logu"""
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        log_entry = {
            "timestamp": timestamp,
            "method": method,
            "data": data,
            "status": "UNAUTHORIZED"
        }
        log_file = os.path.join(self.log_dir, f"intruder_{timestamp}.json")
        with open(log_file, "w", encoding="utf-8") as f:
            json.dump(log_entry, f, ensure_ascii=False, indent=2)

        print(f"📁 Zapsán intruder log: {log_file}")

    # ==============================================================
    # 🔒 LOCK/UNLOCK SESSION
    # ==============================================================

    def lock_system(self):
        """Uzamkne Jarvise (vyžaduje znovu PIN)"""
        self.is_authenticated = False
        self.active_user = None
        print("\n🔒 Systém uzamčen. Pro pokračování zadej PIN.")

    def unlock_system(self, pin: str):
        """Odemkne systém, pokud je PIN správný"""
        return self.authenticate(pin)

    # ==============================================================
    # 📊 STATUS
    # ==============================================================

    def get_status(self) -> dict:
        """Vrátí stav zabezpečení"""
        return {
            "authenticated": self.is_authenticated,
            "user": self.active_user or "N/A",
            "last_check": datetime.now().isoformat()
        }
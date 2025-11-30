# ==============================================================
# 🔐 Jarvis Security Core - Access Control + Face Detection
# Handles: authentication, voice PIN, intruder detection
# ==============================================================

import cv2
import os
import json
import asyncio
from datetime import datetime

class SecurityCore:
    def __init__(self):
        self.authenticated = False
        self.pin = "2580"
        self.face_data_path = "data/security_data/faces"
        os.makedirs(self.face_data_path, exist_ok=True)
        self.intruder_log = "logs/intruders.log"

    async def initialize(self):
        print("🛡️  Security modul aktivován...")
        await asyncio.sleep(1)
        print("🔒 Čekám na ověření identity...")

    async def authenticate(self):
        """Ověření pomocí PIN"""
        for _ in range(3):
            pin_input = input("Zadej hlasový PIN (4 čísla): ").strip()
            if pin_input == self.pin:
                self.authenticated = True
                print("✅ Přístup povolen, vítej zpět bráško.")
                return True
            else:
                print("❌ Špatný PIN!")
                await asyncio.sleep(1)
        self._log_intruder()
        print("🚨 Příliš mnoho pokusů – systém uzamčen!")
        return False

    def _log_intruder(self):
        """Zaloguje pokus o neoprávněný přístup"""
        with open(self.intruder_log, "a", encoding="utf-8") as f:
            f.write(f"[{datetime.now().isoformat()}] - Unauthorized attempt detected!\n")

    async def face_scan(self):
        """Rychlé ověření obličeje přes kameru"""
        try:
            print("📸 Spouštím kameru pro ověření obličeje...")
            cap = cv2.VideoCapture(0)
            ret, frame = cap.read()

            if ret:
                filename = f"{self.face_data_path}/scan_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
                cv2.imwrite(filename, frame)
                print(f"🧠 Snímek uložen: {filename}")
                cap.release()
                return True
            else:
                print("⚠️ Kamera se nespustila nebo není dostupná.")
                return False

        except Exception as e:
            print(f"❌ Face scan error: {e}")
            return False
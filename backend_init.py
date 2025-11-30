# ============================================================
# 🚀 JARVIS BACKEND INITIALIZER (backend_init.py)
# ============================================================
# Production orchestrator connecting all core Jarvis modules
# Author: Michal & GPT-5 "Bráško Build"
# ============================================================

import asyncio
import logging
import time
import os
from datetime import datetime

from ai_core import JarvisAICore
from voice_engine_v2 import VoiceEngine
from system_controller import SystemController
from command_router import CommandRouter
from config_loader import load_config
from jarvis_memory import JarvisAdvancedMemory  # naše paměť

# ============================================================
# CONFIGURATION
# ============================================================

config = load_config()
logging.basicConfig(
    filename="logs/backend.log",
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)

# ============================================================
# JARVIS BACKEND CORE
# ============================================================

class JarvisBackend:
    def __init__(self):
        self.ai = JarvisAICore(config)
        self.voice = VoiceEngine(config)
        self.system = SystemController()
        self.router = CommandRouter(self.ai, self.system)
        self.memory = JarvisAdvancedMemory()

        self.start_time = time.time()
        self.active = True
        self.user_name = "boss"  # fix proti „Michale“ 😄

    async def initialize(self):
        logging.info("Initializing Jarvis Backend...")
        print("🧠 Načítám všechny moduly Jarvise...")

        await asyncio.sleep(1)
        print("🎤 Hlasový modul: připraven")
        await asyncio.sleep(0.5)
        print("⚙️  Systémové funkce: aktivní")
        await asyncio.sleep(0.5)
        print("💾 Paměť: načtena")
        await asyncio.sleep(0.5)
        print("🤖 AI jádro: aktivováno")
        await asyncio.sleep(0.5)

        self.voice.speak("Jarvis online. Jsem připraven, {}.".format(self.user_name))
        logging.info("Jarvis Backend initialized successfully")

    async def process_message(self, message: str):
        """Hlavní smyčka zpracování příkazů"""
        try:
            self.memory.add_message("user", message, ["input"])
            response = await self.router.route(message)
            self.memory.add_message("jarvis", response, ["response"])

            print(f"\n🧩 JARVIS: {response}")
            self.voice.speak(response)

        except Exception as e:
            logging.error(f"Error processing message: {e}")
            self.voice.speak("Nastala chyba při zpracování příkazu.")
            print(f"❌ ERROR: {e}")

    async def main_loop(self):
        """Hlavní běžící smyčka Jarvise"""
        await self.initialize()

        print("\n🟢 Jarvis běží. Řekni něco nebo napiš příkaz.")
        self.voice.speak("Mluv, {}. Jsem tady.".format(self.user_name))

        while self.active:
            try:
                # --- Zde se bude později napojovat STT (mluvení)
                message = input("\n🗣️  Ty: ")

                if message.lower() in ["exit", "quit", "vypni se", "konec"]:
                    self.voice.speak("Vypínám se, {}. Uvidíme se později.".format(self.user_name))
                    self.memory.add_message("system", "Session ended", ["shutdown"])
                    self.active = False
                    break

                await self.process_message(message)

            except KeyboardInterrupt:
                self.voice.speak("Jarvis ukončen ručně.")
                self.active = False
            except Exception as e:
                logging.error(f"Main loop error: {e}")
                time.sleep(1)

        self.shutdown()

    def shutdown(self):
        """Bezpečné vypnutí systému"""
        uptime = round(time.time() - self.start_time, 2)
        print(f"\n🧱 Jarvis vypnut. Uptime: {uptime}s")
        logging.info(f"Jarvis Backend stopped after {uptime}s")
        self.memory.close()

# ============================================================
# RUN BACKEND
# ============================================================

if __name__ == "__main__":
    backend = JarvisBackend()
    asyncio.run(backend.main_loop())
# ============================================================
# 🧠 JARVIS CZ - COMMAND CENTER
# ============================================================
# Hlavní mozek, který propojuje hlas, paměť, emoce a akce
# ============================================================

import asyncio
import logging
from config_loader import ConfigLoader
cfg = ConfigLoader()
from modules.voice_engine import VoiceEngine
from modules.memory_engine import MemoryEngine
from modules.emotion_controller import EmotionController
from modules.voice_input import VoiceInput
from core.dashboard_bridge import DashboardBridge
from config_loader import ConfigLoader

# ------------------------------------------------------------
# Inicializace
# ------------------------------------------------------------

config = ConfigLoader()
voice = VoiceEngine()
memory = MemoryEngine()
emotion = EmotionController()
voice_input = VoiceInput()

logging.basicConfig(
    filename="logs/command_center.log",
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

# ------------------------------------------------------------
# Hlavní třída CommandCenter
# ------------------------------------------------------------

class CommandCenter:
    def __init__(self):
        self.dashboard = DashboardBridge()

    async def initialize(self):
        await self.dashboard.send_log("🧠 Command Center inicializován.")
        voice.speak("Jarvis Command Center spuštěn, šéfe.")
        await asyncio.sleep(1)

    async def process_command(self, command: str):
        """Zpracuje příkaz od uživatele"""
        memory.add_message("user", command)
        logging.info(f"Příkaz: {command}")

        if "čas" in command.lower():
            response = "Je právě čas být nejlepší, šéfe."
        elif "restart" in command.lower():
            response = "Provádím restart systému Jarvis."
        elif "nálada" in command.lower():
            mood = emotion.detect_mood("default")
            response = f"Aktuální nálada systému je {mood}."
        else:
            response = f"Rozumím příkazu: {command}. Hned se o to postarám."

        voice.speak(response)
        memory.add_message("jarvis", response)
        await self.dashboard.send_log(f"✅ {response}")

    async def run(self):
        """Hlavní smyčka"""
        await self.initialize()

        while True:
            command = voice_input.listen()
            if command:
                await self.process_command(command)
            await asyncio.sleep(1)

# ------------------------------------------------------------
# Spouštěcí sekce
# ------------------------------------------------------------

if __name__ == "__main__":
    jarvis_center = CommandCenter()

    try:
        asyncio.run(jarvis_center.run())
    except KeyboardInterrupt:
        logging.warning("🛑 Jarvis byl manuálně vypnut.")
        voice.speak("Vypínám se, měj se šéfe.")
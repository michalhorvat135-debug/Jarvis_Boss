# ============================================================
# 🧩 JARVIS CZ - COMMAND TRAINER
# ============================================================
# Modul pro automatické učení nových hlasových příkazů
# ============================================================

import json
import logging
from datetime import datetime
from modules.voice_engine import VoiceEngine
from modules.memory_engine import MemoryEngine
from config_loader import load_config
from backend.action_executor import ActionExecutor

# ------------------------------------------------------------
# Inicializace
# ------------------------------------------------------------

config = load_config()
voice = VoiceEngine(api_key=config["api_keys"]["elevenlabs"])
memory = MemoryEngine()
executor = ActionExecutor()

logging.basicConfig(
    filename="logs/command_trainer.log",
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

# ------------------------------------------------------------
# TŘÍDA CommandTrainer
# ------------------------------------------------------------

class CommandTrainer:
    def __init__(self):
        self.training_file = "data/custom_commands.json"
        self.load_custom_commands()

    def load_custom_commands(self):
        """Načte uložené příkazy"""
        try:
            with open(self.training_file, "r", encoding="utf-8") as f:
                self.custom_commands = json.load(f)
        except FileNotFoundError:
            self.custom_commands = {}
        except json.JSONDecodeError:
            self.custom_commands = {}

    def save_custom_commands(self):
        """Uloží nové příkazy do JSON"""
        with open(self.training_file, "w", encoding="utf-8") as f:
            json.dump(self.custom_commands, f, ensure_ascii=False, indent=4)

    async def process(self, command: str):
        """Zpracuje příkaz – pokud nezná, naučí se ho"""
        command = command.lower()

        # 🔹 Pokud už příkaz zná
        if command in self.custom_commands:
            action = self.custom_commands[command]
            voice.speak(f"Spouštím uloženou akci: {action['description']}.")
            logging.info(f"✅ Spuštěna naučená akce: {action}")
            await executor.execute(action["type"], action["params"])
            return

        # 🔹 Pokud nezná – zeptá se uživatele, co má udělat
        voice.speak("Tento příkaz zatím neznám, šéfe. Co mám při něm dělat?")
        new_action = input(f"Instrukce pro '{command}': (např. open_website, launch_app, create_file) → ").strip()
        param_data = {}

        # Získání parametrů
        if new_action == "open_website":
            param_data["url"] = input("Zadej URL: ").strip()
        elif new_action == "launch_app":
            param_data["path"] = input("Zadej cestu k aplikaci: ").strip()
        elif new_action == "create_file":
            param_data["filename"] = input("Název souboru: ").strip()
            param_data["content"] = input("Obsah souboru: ").strip()
        elif new_action == "say":
            param_data["text"] = input("Text k pronesení: ").strip()
        elif new_action == "system_command":
            param_data["cmd"] = input("Zadej příkaz: ").strip()

        # Uložení nové znalosti
        self.custom_commands[command] = {
            "type": new_action,
            "params": param_data,
            "description": f"{new_action} → {param_data}"
        }

        self.save_custom_commands()
        voice.speak("Zapsáno, šéfe. Už si to budu pamatovat.")
        memory.add_message("jarvis", f"Naučil jsem se nový příkaz: {command}")

# ------------------------------------------------------------
# TEST
# ------------------------------------------------------------

if __name__ == "__main__":
    import asyncio
    trainer = CommandTrainer()

    async def test():
        await trainer.process("otevři villu m web")

    asyncio.run(test())
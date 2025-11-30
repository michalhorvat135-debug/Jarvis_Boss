# ============================================================
# ⚙️ JARVIS CZ - ACTION EXECUTOR
# ============================================================
# Modul, který provádí reálné akce podle příkazů uživatele
# ============================================================

import os
import webbrowser
import subprocess
import logging
import asyncio
from datetime import datetime

from modules.voice_engine import VoiceEngine
from config_loader import load_config

# ------------------------------------------------------------
# Inicializace
# ------------------------------------------------------------

config = load_config()
voice = VoiceEngine(api_key=config["api_keys"]["elevenlabs"])

logging.basicConfig(
    filename="logs/action_executor.log",
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

# ------------------------------------------------------------
# Hlavní třída ActionExecutor
# ------------------------------------------------------------

class ActionExecutor:
    def __init__(self):
        self.actions = {
            "open_website": self.open_website,
            "launch_app": self.launch_app,
            "system_command": self.system_command,
            "say": self.say,
            "create_file": self.create_file,
        }

    async def execute(self, action_type: str, data: dict):
        """Hlavní vstupní bod pro vykonávání akcí"""
        action = self.actions.get(action_type)

        if not action:
            voice.speak(f"Nerozumím příkazu {action_type}.")
            logging.warning(f"❌ Neznámá akce: {action_type}")
            return "❌ Neznámá akce"

        try:
            result = await action(data)
            voice.speak("Akce úspěšně dokončena.")
            logging.info(f"✅ Akce {action_type} provedena.")
            return result
        except Exception as e:
            logging.error(f"Chyba při akci {action_type}: {e}")
            voice.speak(f"Došlo k chybě: {str(e)}")
            return f"❌ Chyba: {e}"

    # --------------------------------------------------------
    # AKCE
    # --------------------------------------------------------

    async def open_website(self, data):
        url = data.get("url", "")
        if url:
            webbrowser.open(url)
            return f"🌐 Otevřen web: {url}"
        return "❌ Nebyl zadán žádný web."

    async def launch_app(self, data):
        path = data.get("path", "")
        if path and os.path.exists(path):
            subprocess.Popen(path)
            return f"🚀 Aplikace spuštěna: {path}"
        return "❌ Aplikace nenalezena."

    async def system_command(self, data):
        cmd = data.get("cmd", "")
        if cmd:
            subprocess.run(cmd, shell=True)
            return f"💻 Příkaz proveden: {cmd}"
        return "❌ Nebyl zadán příkaz."

    async def say(self, data):
        text = data.get("text", "")
        if text:
            voice.speak(text)
            return f"🗣️ Jarvis řekl: {text}"
        return "❌ Text nebyl zadán."

    async def create_file(self, data):
        filename = data.get("filename", "new_file.txt")
        content = data.get("content", f"Created by Jarvis at {datetime.now()}")
        with open(filename, "w", encoding="utf-8") as f:
            f.write(content)
        return f"📁 Soubor vytvořen: {filename}"

# ------------------------------------------------------------
# Testovací režim
# ------------------------------------------------------------

if __name__ == "__main__":
    executor = ActionExecutor()

    async def test():
        await executor.execute("say", {"text": "Zdravím šéfe, test akčního systému probíhá."})
        await executor.execute("open_website", {"url": "https://www.google.com"})
        await executor.execute("create_file", {"filename": "test.txt", "content": "Jarvis byl tady!"})

    asyncio.run(test())
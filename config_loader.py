# ============================================================
# ⚙️ JARVIS CONFIG LOADER - UNIFIED FINAL VERSION
# ============================================================
# Kombinace obou verzí: bezpečné načítání, validace, API klíče
# ============================================================

import os
import json
from dotenv import load_dotenv

class ConfigLoader:
    def __init__(self, base_path="config"):
        self.base_path = base_path
        self.config_file = os.path.join(base_path, "config.json")
        self.voice_file = os.path.join(base_path, "voice_config.json")
        self.security_file = os.path.join(base_path, "security_config.json")

        self.api_keys = {}
        self.settings = {}
        self.loaded = False

        # ✅ Load main config.json if it exists
        if os.path.exists(self.config_file):
            with open(self.config_file, "r", encoding="utf-8") as f:
                try:
                    self.data = json.load(f)
                except Exception as e:
                    print(f"❌ Error loading {self.config_file}: {e}")
                    self.data = {}
        else:
            print("⚠️ Config file not found, using defaults")
            self.data = {}

        # Načti proměnné z .env
        load_dotenv()

        # =========================================================
        # 🔑 API KEYS
        # =========================================================
        self.api_keys["openai"] = os.getenv(
            "OPENAI_API_KEY",
            "sk-or-v1-30f58ef4df447e2874057ff959ccb3be176494297bab6378d3fa19fb59fxxxxx"
        )
        self.api_keys["elevenlabs"] = os.getenv(
            "ELEVENLABS_API_KEY",
            "d5d3056f38b73ee575c581734b1ca02ad53629e27f6068e689dfe86e7a3xxxxx"
        )
        self.api_keys["picovoice"] = os.getenv("PICOVOICE_ACCESS_KEY", "")

        # =========================================================
        # ⚙️ LOAD JSON CONFIGS
        # =========================================================
        self.settings["environment"] = self._load_json(self.config_file)
        self.settings["voice"] = self._load_json(self.voice_file)
        self.settings["security"] = self._load_json(self.security_file)

        self.loaded = True
        print("⚙️  Konfigurace Jarvise načtena.")

    # =========================================================
    # 🔹 Private helper for JSON loading
    # =========================================================
    def _load_json(self, path):
        """Načte JSON a vrátí dict (nebo prázdný při chybě)."""
        try:
            if os.path.exists(path):
                with open(path, "r", encoding="utf-8") as f:
                    return json.load(f)
            else:
                print(f"⚠️ Soubor {path} nebyl nalezen.")
                return {}
        except json.JSONDecodeError as e:
            print(f"❌ Chyba v JSON souboru {path}: {e}")
            return {}

    # =========================================================
    # 🔍 Get method for easy access
    # =========================================================
    def get(self, key_path, default=None):
        """Získá hodnotu z konfigurace podle cesty (např. 'security.voice_authentication.default_pin')"""
        keys = key_path.split(".")
        current = {**self.api_keys, **self.settings}

        try:
            for key in keys:
                if isinstance(current, dict) and key in current:
                    current = current[key]
                else:
                    return default
            return current
        except Exception:
            return default

    # =========================================================
    # 📊 Summary for debugging
    # =========================================================
    def show_summary(self):
        """Zobrazí přehled konfigurace (bez citlivých dat)."""
        if not self.loaded:
            print("⚠️ Konfigurace nebyla načtena.")
            return

        print("\n🧩 JARVIS CONFIG SUMMARY 🧠")
        print(f"• Environment: {self.get('environment.environment', 'unknown')}")
        print(f"• Language: {self.get('voice.languages.primary', 'unknown')}")
        print(f"• Voice: {self.get('voice.tts_settings.default_voice', 'unknown')}")
        print(f"• Security PIN: {self.get('security.voice_authentication.default_pin', 'N/A')}")
        print(f"• AI Model: {self.get('environment.ai_model', 'gpt-5')}")
        print(f"• Debug Mode: {self.get('environment.debug_mode', False)}")

        print("\n🔑 API KEYS:")
        for name, key in self.api_keys.items():
            safe = key[:10] + "..." if key else "❌ Missing"
            print(f"   - {name}: {safe}")


# ============================================================
# 🧪 TEST
# ============================================================
if __name__ == "__main__":
    cfg = ConfigLoader()
    cfg.show_summary()
# ==============================================================
# 🚀 JARVIS BOOT MANAGER - SYSTEM STARTUP SEQUENCE
# ==============================================================

import os
import time
from app_core.config_loader import ConfigLoader

class BootManager:
    def __init__(self):
        self.config = ConfigLoader("config/config.json")
        self.modules_initialized = []

    def startup_sequence(self):
        """Spustí celou boot sekvenci Jarvise"""
        print("🧠 Spouštím JARVIS Advanced CZ...\n")
        time.sleep(0.8)

        # 1️⃣ Načti konfiguraci
        try:
            self.config.load_config()
            self.config.show_summary()
            self.modules_initialized.append("config")
        except Exception as e:
            print(f"❌ Chyba při načítání konfigurace: {e}")
            return False

        # 2️⃣ Načti paměťový systém
        print("\n💾 Inicializuji paměťový modul...")
        time.sleep(0.6)
        try:
            from app_core.memory_system import JarvisAdvancedMemory
            self.memory = JarvisAdvancedMemory()
            self.modules_initialized.append("memory")
            print("✅ Paměťový modul spuštěn (100 zpráv aktivně v paměti)")
        except Exception as e:
            print(f"❌ Chyba paměťového modulu: {e}")

        # 3️⃣ Aktivuj hlasový engine
        if self.config.get("voice.enabled", True):
            print("\n🔊 Aktivuji hlasový engine...")
            time.sleep(0.5)
            try:
                from modules.voice_engine import VoiceEngine
                self.voice = VoiceEngine(self.config)
                self.modules_initialized.append("voice")
                print("✅ Hlasový engine připraven (11Labs aktivní)")
            except Exception as e:
                print(f"❌ Chyba hlasového enginu: {e}")

        # 4️⃣ Načti bezpečnostní systém
        print("\n🔐 Kontroluji bezpečnostní modul...")
        time.sleep(0.5)
        try:
            from modules.security_system import SecuritySystem
            self.security = SecuritySystem(self.config)
            self.modules_initialized.append("security")
            print("✅ Bezpečnostní modul v pohotovosti")
        except Exception as e:
            print(f"❌ Chyba bezpečnostního systému: {e}")

        # 5️⃣ Spuštění AI jádra
        print("\n🧩 Spouštím AI mozek...")
        time.sleep(0.7)
        try:
            from modules.ai_core import JarvisAI
            self.ai = JarvisAI(self.config, self.memory, self.voice)
            self.modules_initialized.append("ai_core")
            print("✅ AI jádro běží")
        except Exception as e:
            print(f"❌ Chyba při spouštění AI: {e}")

        # ✅ Finální potvrzení
        print("\n🚀 Jarvis CZ je ONLINE a připraven sloužit 🔥")
        print(f"Aktivní moduly: {', '.join(self.modules_initialized)}")
        return True

    def shutdown_sequence(self):
        """Bezpečné vypnutí systému"""
        print("\n🧯 Vypínám JARVIS systém...")
        time.sleep(0.5)
        try:
            if hasattr(self, "memory"):
                self.memory.close()
                print("💾 Paměť uložena a uzavřena.")
        except:
            pass
        print("✅ Jarvis bezpečně ukončen.")
# ============================================================
# 🧩 JARVIS SYSTEM HEALTH CHECK
# Ověří funkčnost modulů, logů a konfigurací
# ============================================================

import os
import importlib
import logging
from datetime import datetime

REQUIRED_MODULES = [
    "modules.voice_engine",
    "modules.memory_engine",
    "modules.emotion_controller",
    "modules.voice_input",
    "backend.action_executor",
    "backend.performance_monitor",
    "backend.watchdog_auto_reload",
    "core.dashboard_bridge"
]

REQUIRED_FILES = [
    "config/config.json",
    "config/voice_config.json",
    "config/security_config.json",
    "logs/jarvis.log",
    "logs/errors.log",
    "logs/performance.log"
]

def check_files():
    print("\n📂 Kontrola souborů...")
    for file_path in REQUIRED_FILES:
        if os.path.exists(file_path):
            print(f"✅ {file_path}")
        else:
            print(f"❌ CHYBÍ: {file_path}")

def check_modules():
    print("\n🧠 Kontrola modulů...")
    for module in REQUIRED_MODULES:
        try:
            importlib.import_module(module)
            print(f"✅ {module}")
        except Exception as e:
            print(f"❌ Modul {module} selhal: {e}")

def check_logs():
    print("\n🪵 Kontrola logů...")
    log_entry = f"HEALTH CHECK {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
    try:
        with open("logs/jarvis.log", "a", encoding="utf-8") as f:
            f.write(log_entry)
        print("✅ Logy fungují (jarvis.log)")
    except Exception as e:
        print(f"❌ Nelze zapisovat do logu: {e}")

def main():
    print("🚀 Spouštím Jarvis Health Check...\n")
    check_files()
    check_modules()
    check_logs()
    print("\n✅ Kontrola dokončena.")

if __name__ == "__main__":
    logging.basicConfig(filename="logs/health_check.log", level=logging.INFO)
    main()
# ============================================================
# 🧠 SELF TESTER MODULE - Jarvis Auto Debugger
# ============================================================

import os
import logging
import importlib
import traceback
from datetime import datetime

logging.basicConfig(
    filename="logs/self_tester.log",
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)

class SelfTester:
    def __init__(self, test_dirs=None):
        self.test_dirs = test_dirs or ["app_core", "modules"]
        self.results = {}

    def run_tests(self):
        logging.info("🧠 Jarvis SelfTester - Zahájení automatického testování.")
        for folder in self.test_dirs:
            for root, _, files in os.walk(folder):
                for file in files:
                    if file.endswith(".py") and not file.startswith("__"):
                        file_path = os.path.join(root, file)
                        self._test_file(file_path)
        self._summary()

    def _test_file(self, file_path):
        module_name = file_path.replace("/", ".").replace("\\", ".")[:-3]
        try:
            importlib.invalidate_caches()
            importlib.import_module(module_name)
            self.results[file_path] = "✅ OK"
            logging.info(f"{file_path} - OK")
        except Exception as e:
            self.results[file_path] = f"❌ {e}"
            logging.error(f"Chyba v {file_path}: {traceback.format_exc()}")

    def _summary(self):
        ok = sum(1 for r in self.results.values() if "✅" in r)
        fail = sum(1 for r in self.results.values() if "❌" in r)
        total = len(self.results)
        summary = f"✅ {ok} OK | ❌ {fail} CHYB | 📂 Celkem: {total}"
        logging.info(summary)
        print(f"\n--- TEST SUMMARY [{datetime.now().strftime('%H:%M:%S')}] ---")
        for file, result in self.results.items():
            print(f"{result} - {file}")
        print(summary)

if __name__ == "__main__":
    tester = SelfTester()
    tester.run_tests()
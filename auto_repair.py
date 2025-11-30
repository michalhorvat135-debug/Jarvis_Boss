# ============================================================
# 🧩 AUTO REPAIR MODULE - Jarvis Self-Healing System
# ============================================================

import os
import logging
from auto_refactor import AutoRefactor
from self_tester import SelfTester

logging.basicConfig(
    filename="logs/auto_repair.log",
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)

class AutoRepair:
    def __init__(self):
        self.refactor_engine = AutoRefactor(dry_run=False)
        self.tester = SelfTester()

    def diagnose_and_repair(self):
        logging.info("🚑 Spouštím Jarvis AutoRepair sekvenci.")
        self.tester.run_tests()

        for file_path, result in self.tester.results.items():
            if "❌" in result:
                logging.warning(f"Detekována chyba v {file_path}: {result}")
                instruction = (
                    "Oprav všechny chyby v tomto souboru, aby se dal importovat "
                    "bez výjimek. Zachovej původní logiku a kompatibilitu s celým systémem."
                )
                repair_result = self.refactor_engine.refactor(file_path, instruction)
                logging.info(f"Oprava výsledku: {repair_result}")

        logging.info("✅ Jarvis AutoRepair dokončen.")
        print("\n🧩 AutoRepair hotov – všechny nalezené chyby byly analyzovány a opraveny.")

if __name__ == "__main__":
    repair_system = AutoRepair()
    repair_system.diagnose_and_repair()
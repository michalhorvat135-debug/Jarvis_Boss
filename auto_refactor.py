# ============================================================
# 🤖 AUTO REFACTOR ENGINE - Jarvis Self-Upgrading System
# File: auto_refactor.py
# ============================================================

import os
import openai
import difflib
import logging
from datetime import datetime
from config_loader import load_config

# ------------------------------------------------------------
# INIT
# ------------------------------------------------------------

config = load_config()
openai.api_key = config["api_keys"]["openai"]

logging.basicConfig(
    filename="logs/auto_refactor.log",
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)

# ------------------------------------------------------------
# MAIN CLASS
# ------------------------------------------------------------

class AutoRefactor:
    def __init__(self, model="gpt-4o-mini", dry_run=True):
        """
        :param model: AI model pro refaktorování (lze přepnout na gpt-5 když bude přístup)
        :param dry_run: Pokud je True, Jarvis pouze navrhne změny (nepřepíše je)
        """
        self.model = model
        self.dry_run = dry_run
        self.allowed_dirs = ["core", "backend", "modules"]
        self.protected_files = ["backend_init.py", "auto_refactor.py", "config_loader.py"]

    def is_allowed(self, path: str) -> bool:
        """Ověří, že Jarvis může měnit daný soubor"""
        if any(p in path for p in self.protected_files):
            return False
        if any(path.startswith(d) for d in self.allowed_dirs):
            return True
        return False

    def refactor(self, file_path: str, instruction: str):
        """Hlavní metoda pro refaktorování kódu podle instrukce"""
        if not self.is_allowed(file_path):
            logging.warning(f"Access denied for file: {file_path}")
            return f"❌ Soubor {file_path} je chráněný a nelze měnit."

        if not os.path.exists(file_path):
            return f"❌ Soubor {file_path} neexistuje."

        with open(file_path, "r", encoding="utf-8") as f:
            original_code = f.read()

        prompt = f"""
Jsi AI kódovací asistent Jarvis. Tvoje úloha:
1️⃣ Přečti následující Python kód.
2️⃣ Na základě instrukce proveď přesný refaktor.
3️⃣ Zaruč, že výsledek bude funkční, bez chyb a lépe optimalizovaný.
4️⃣ Zachovej kompatibilitu s ostatními soubory systému.

Instrukce: {instruction}

Kód:
{original_code}
"""

        try:
            response = openai.ChatCompletion.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "Jsi inteligentní AI inženýr pro refaktoring Python systémů."},
                    {"role": "user", "content": prompt},
                ],
                temperature=0.3,
                max_tokens=3500
            )

            new_code = response.choices[0].message["content"]

            # Porovnání verzí
            diff = difflib.unified_diff(
                original_code.splitlines(),
                new_code.splitlines(),
                lineterm="",
                fromfile="original",
                tofile="modified"
            )
            diff_output = "\n".join(diff)
            logging.info(f"Diff:\n{diff_output}")

            # Pokud není dry_run → uložit změnu
            if not self.dry_run:
                backup_path = file_path + f".backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
                with open(backup_path, "w", encoding="utf-8") as backup:
                    backup.write(original_code)

                with open(file_path, "w", encoding="utf-8") as target:
                    target.write(new_code)

                logging.info(f"✅ Soubor {file_path} úspěšně přepsán.")
                return f"✅ Refaktor hotov! Soubor {file_path} byl aktualizován."
            else:
                logging.info(f"Dry-run mode active, změny neuloženy.")
                return f"🧠 Návrh refaktoru hotov. (Dry-run aktivní)\n\n{diff_output[:800]}..."

        except Exception as e:
            logging.error(f"Refactoring error: {e}")
            return f"❌ Chyba při refaktoru: {e}"

# ------------------------------------------------------------
# TEST POUŽITÍ
# ------------------------------------------------------------

if __name__ == "__main__":
    jarvis_refactor = AutoRefactor(dry_run=True)  # True = pouze test, False = reálný zápis

    print("🧠 Jarvis AutoRefactor aktivní")
    file_to_edit = input("Soubor k úpravě (např. core/ai_core.py): ").strip()
    instruction = input("Instrukce pro úpravu: ").strip()

    result = jarvis_refactor.refactor(file_to_edit, instruction)
    print(result)
# ============================================================
# 🧠 SPEECH INTENT CLASSIFIER – speech_intent_classifier.py
# ============================================================
"""
Jednoduchý NLP modul pro rozpoznávání záměru z řeči/textu.

Nevolá žádné externí API – všechno je čistě lokální, rychlé a
bezpečné. Cíl: rozhodnout, jestli je příkaz systémový, small-talk,
dotaz na AI, ovládání PC apod.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, Any, Optional, List
import json
from pathlib import Path
import logging

logger = logging.getLogger("speech_intent_classifier")
if not logger.handlers:
    logging.basicConfig(
        filename="logs/speech_intent_classifier.log",
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )


# ------------------------------------------------------------
# Datové struktury
# ------------------------------------------------------------

@dataclass
class SpeechIntent:
    """Výsledek klasifikace hlasového/textového příkazu."""
    intent: str                    # např. "ask_ai", "open_app", "system_status", "smalltalk"
    confidence: float              # 0.0–1.0
    text: str                      # původní text
    entities: Dict[str, Any] = field(default_factory=dict)   # např. {"app": "chrome"}
    raw_matches: List[str] = field(default_factory=list)     # matchnuté klíčové fráze


# ------------------------------------------------------------
# Classifier
# ------------------------------------------------------------

class SpeechIntentClassifier:
    """
    Primitivní, ale rozšiřitelný classifier.
    - používá ručně definované patterny + pár heuristik
    - může číst vlastní patterny z patterns.json (pokud existuje)
    """

    # Defaultní patterny (když není patterns.json nebo v něm chybí sekce "intents")
    DEFAULT_PATTERNS = {
        "system_status": [
            "stav systému",
            "jak se máš",
            "status",
            "system status",
            "co děláš",
        ],
        "open_app": [
            "otevři",
            "spusť",
            "zapni",
            "launch",
        ],
        "ask_ai": [
            "vysvětli",
            "co je to",
            "proč",
            "jak funguje",
            "analyzuj",
        ],
        "crypto_check": [
            "xrp",
            "volt",
            "cro",
            "bitcoin",
            "crypto",
            "krypto",
            "kolik stojí",
        ],
        "pc_control": [
            "vypni počítač",
            "restartuj",
            "vypli displej",
            "ztlum zvuk",
            "zapni zvuk",
            "volume",
        ],
        "villa_command": [
            "villa m",
            "podlaží",
            "floor b",
            "b1",
            "b2",
            "b3",
            "b4",
            "b5",
            "b6",
            "b7",
            "b8",
            "b9",
            "b10",
        ],
        "stop_listening": [
            "přestaň poslouchat",
            "stop listening",
            "ticho",
            "mute",
        ],
        "greeting": [
            "ahoj",
            "čau",
            "nazdar",
            "dobré ráno",
            "dobrý večer",
            "hello",
            "hi jarvis",
        ],
    }

    def __init__(self, patterns_path: str | Path = "patterns.json") -> None:
        self.patterns_path = Path(patterns_path)
        self.intents = self._load_patterns()
        logger.info("SpeechIntentClassifier inicializován s %d intenty", len(self.intents))

    # --------------------------------------------------------
    # Interní pomocné funkce
    # --------------------------------------------------------

    def _load_patterns(self) -> Dict[str, List[str]]:
        """Načte patterny z patterns.json, pokud existuje, jinak použije defaultní."""
        if self.patterns_path.exists():
            try:
                data = json.load(self.patterns_path.open(encoding="utf-8"))
                intents = data.get("intents") or data  # fallback – kdyby byl soubor přímo dict intent->fráze
                if isinstance(intents, dict):
                    # normalizace – všechno na lower
                    return {
                        intent: [p.lower() for p in phrases]
                        for intent, phrases in intents.items()
                        if isinstance(phrases, list)
                    }
            except Exception as e:
                logger.warning("Nepodařilo se načíst patterns.json: %s", e)

        # fallback
        return {
            intent: [p.lower() for p in phrases]
            for intent, phrases in self.DEFAULT_PATTERNS.items()
        }

    # --------------------------------------------------------
    # Veřejné API
    # --------------------------------------------------------

    def classify(self, text: str) -> SpeechIntent:
        """
        Hlavní metoda: z textu udělá SpeechIntent.
        Vrací vždy nějaký intent – i když jen "unknown".
        """
        original = text or ""
        text = original.strip().lower()

        if not text:
            return SpeechIntent(intent="empty", confidence=0.0, text=original)

        # 1) Explicitní klíčová slova přes patterny
        best_intent = None
        best_score = 0.0
        best_matches: List[str] = []

        for intent, phrases in self.intents.items():
            matches = [p for p in phrases if p in text]
            if matches:
                score = min(1.0, 0.4 + 0.1 * len(matches))  # víc matchů = vyšší confidence
                if score > best_score:
                    best_score = score
                    best_intent = intent
                    best_matches = matches

        # 2) Základní heuristiky – když se nic nenašlo
        if best_intent is None:
            if text.endswith("?"):
                best_intent = "ask_ai"
                best_score = 0.55
            elif len(text.split()) <= 3:
                # krátké povely typu „vypni pc“, „spotify stop“
                best_intent = "pc_control"
                best_score = 0.4
            else:
                # default – pošli do AI jako konverzaci
                best_intent = "chat"
                best_score = 0.5

        entities: Dict[str, Any] = {}

        # 3) Jednoduché entity
        if best_intent == "open_app":
            if "chrome" in text or "prohlížeč" in text or "internet" in text:
                entities["app"] = "chrome"
            elif "spotify" in text:
                entities["app"] = "spotify"
            elif "discord" in text:
                entities["app"] = "discord"

        if best_intent == "villa_command":
            # pokus vytáhnout B1–B10
            for floor in range(1, 11):
                token = f"b{floor}"
                if token in text.replace(" ", "") or token in text:
                    entities["floor"] = f"B{floor}"
                    break

        intent_obj = SpeechIntent(
            intent=best_intent,
            confidence=round(best_score, 3),
            text=original,
            entities=entities,
            raw_matches=best_matches,
        )

        logger.info(
            "Classified text='%s' -> intent='%s' (%.2f) entities=%s",
            original,
            intent_obj.intent,
            intent_obj.confidence,
            intent_obj.entities,
        )

        return intent_obj

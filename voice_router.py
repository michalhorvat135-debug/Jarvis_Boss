# ============================================================
# 🎛️ VOICE ROUTER – voice_router.py
# ============================================================
"""
VoiceRouter = propojka mezi:
- VoiceInput  (mikrofon → text)
- SpeechIntentClassifier (text → intent)
- libovolným backendem (CommandRouter / BrainCore / cokoliv)

Cíl: mít jedno místo, kde se řeší:
1) naslouchání mikrofonu
2) překlad řeči na text
3) klasifikace záměru
4) předání do callbacku, který vrátí textovou odpověď
5) přečtení odpovědi přes VoiceEngine

Router neřeší žádné konkrétní příkazy – ty jsou v backendu.
"""

from __future__ import annotations

import asyncio
from typing import Callable, Awaitable, Optional, Tuple

from voice_input import VoiceInput
from voice_engine import VoiceEngine
from speech_intent_classifier import SpeechIntent, SpeechIntentClassifier

import logging

logger = logging.getLogger("voice_router")
if not logger.handlers:
    logging.basicConfig(
        filename="logs/voice_router.log",
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )


# Typ callbacku: dostane intent a musí vrátit textovou odpověď (nebo None)
IntentHandler = Callable[[SpeechIntent], Awaitable[Optional[str]]]


class VoiceRouter:
    """
    Hlavní třída, která dělá "hlasový frontend".

    Typický flow:
        router = VoiceRouter(on_intent=backend.handle_intent)
        asyncio.run(router.run_loop())
    """

    def __init__(
        self,
        on_intent: Optional[IntentHandler] = None,
        language: str = "cs-CZ",
    ) -> None:
        self.voice_input = VoiceInput()
        self.voice_engine = VoiceEngine()
        self.classifier = SpeechIntentClassifier()
        self.on_intent = on_intent
        self.language = language
        self._running = False

    # --------------------------------------------------------
    # Veřejné API
    # --------------------------------------------------------

    async def handle_single_utterance(self) -> Tuple[Optional[SpeechIntent], Optional[str]]:
        """
        Zpracuje jeden hlasový příkaz.
        Vrací (intent, reply_text).
        """
        # 1) naslouchání (blocking → přes executor, ať to neblokuje event loop)
        loop = asyncio.get_running_loop()
        text = await loop.run_in_executor(None, self.voice_input.listen)

        if not text:
            logger.info("Žádný text nerozpoznán.")
            return None, None

        # 2) klasifikace
        intent = self.classifier.classify(text)

        # 3) volání backendu
        reply_text: Optional[str] = None

        if self.on_intent is not None:
            try:
                reply_text = await self.on_intent(intent)
            except Exception as e:
                logger.exception("Chyba v on_intent callbacku: %s", e)
                reply_text = "Nastala chyba v backendu příkazů."
        else:
            # fallback: diagnostická odpověď
            reply_text = (
                f"Rozumím: intent '{intent.intent}' (confidence {intent.confidence:.2f}). "
                f"Text: {intent.text}"
            )

        # 4) přehrát hlasem
        if reply_text:
            try:
                await self.voice_engine.speak(reply_text)
            except Exception as e:
                logger.exception("Chyba při přehrávání hlasu: %s", e)

        return intent, reply_text

    async def run_loop(self) -> None:
        """
        Nekonečný hlasový loop.
        Ukončení: KeyboardInterrupt nebo externě přes stop().
        """
        if self._running:
            logger.warning("VoiceRouter už běží, další run_loop ignorován.")
            return

        self._running = True
        logger.info("VoiceRouter loop START")

        try:
            while self._running:
                await self.handle_single_utterance()
                # malá pauza, aby se to nepřekrývalo
                await asyncio.sleep(0.2)

        except KeyboardInterrupt:
            logger.info("VoiceRouter loop STOP (KeyboardInterrupt)")
        finally:
            self._running = False

    def stop(self) -> None:
        """Bezpečné ukončení loopu zvenku."""
        self._running = False
        logger.info("VoiceRouter stop() called")

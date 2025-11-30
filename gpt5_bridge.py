"""
GPT5 BRIDGE – JARVIS OS BRAIN CONNECTOR
---------------------------------------

Modul umožňuje komunikaci mezi JARVIS OS a GPT-5 Reasoning Engine.

Podporuje:
    • reasoning mode (hluboké myšlení)
    • fast mode (rychlé odpovědi)
    • instant mode (ultra levný dotaz)
    • memory injection
    • auto-retry při timeoutu
"""

import aiohttp
import asyncio
from typing import Dict, Optional, Any
import traceback
from datetime import datetime


class GPT5Bridge:
    def __init__(self,
                 api_key: str,
                 default_model: str = "gpt-5-reasoning",
                 fast_model: str = "gpt-5-turbo",
                 instant_model: str = "gpt-5-instant",
                 memory_engine=None):

        self.api_key = api_key
        self.model_reasoning = default_model
        self.model_fast = fast_model
        self.model_instant = instant_model
        self.memory = memory_engine

        self.api_url = "https://api.openai.com/v1/chat/completions"

        # bezpečnostní režimy
        self.max_retries = 3
        self.timeout_seconds = 45

        print("[GPT5 BRIDGE] Ready")

    # -------------------------------------------------------------
    #                    INTERNAL REQUEST
    # -------------------------------------------------------------

    async def _request(self, payload: Dict[str, Any]) -> Optional[str]:
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        for attempt in range(self.max_retries):
            try:
                async with aiohttp.ClientSession() as session:
                    async with session.post(self.api_url,
                                            headers=headers,
                                            json=payload,
                                            timeout=self.timeout_seconds) as resp:

                        if resp.status == 200:
                            data = await resp.json()
                            return data["choices"][0]["message"]["content"]

                        else:
                            err = await resp.text()
                            print(f"[GPT5 ERROR] Status {resp.status}: {err[:200]}")

            except Exception:
                print(f"[GPT5 ERROR] Attempt {attempt+1} failed:\n")
                traceback.print_exc()
                await asyncio.sleep(1)

        return "ERROR: GPT-5 unreachable."

    # -------------------------------------------------------------
    #                    MODE HANDLING
    # -------------------------------------------------------------

    def _inject_memory(self) -> str:
        """Vloží shrnutou paměť do systémového promptu."""
        if not self.memory:
            return ""

        summary = self.memory.export_summary() if hasattr(self.memory, "export_summary") else ""
        return f"\n[Long-Term Memory]\n{summary}\n"

    def _build_messages(self, system_msg: str, user_msg: str):
        mem = self._inject_memory()
        return [
            {"role": "system", "content": system_msg + mem},
            {"role": "user", "content": user_msg}
        ]

    # -------------------------------------------------------------
    #                    PUBLIC API
    # -------------------------------------------------------------

    async def reasoning(self, prompt: str, system: str = "You are JARVIS. Think deeply.") -> str:
        """Hluboké myšlení – GPT-5 Reasoning"""
        payload = {
            "model": self.model_reasoning,
            "messages": self._build_messages(system, prompt),
            "temperature": 0.2,
            "max_tokens": 2000
        }
        return await self._request(payload)

    async def fast(self, prompt: str, system: str = "You are JARVIS. Be concise.") -> str:
        """Turbo odpovědi"""
        payload = {
            "model": self.model_fast,
            "messages": self._build_messages(system, prompt),
            "temperature": 0.5,
            "max_tokens": 800
        }
        return await self._request(payload)

    async def instant(self, prompt: str, system: str = "You are JARVIS. Keep it short.") -> str:
        """Ultra rychlý levný dotaz"""
        payload = {
            "model": self.model_instant,
            "messages": self._build_messages(system, prompt),
            "temperature": 0.7,
            "max_tokens": 300
        }
        return await self._request(payload)

    # -------------------------------------------------------------
    #                UNIVERSAL FUNCTION (AUTO MODE)
    # -------------------------------------------------------------

    async def ask(self, prompt: str, mode: str = "auto") -> str:
        """
        mode = auto / reasoning / fast / instant
        """
        try:
            mode = mode.lower()

            if mode == "reasoning":
                return await self.reasoning(prompt)

            if mode == "fast":
                return await self.fast(prompt)

            if mode == "instant":
                return await self.instant(prompt)

            # AUTO: vybere nejlepší podle délky promtu
            if len(prompt) > 200:
                return await self.reasoning(prompt)
            if 50 < len(prompt) <= 200:
                return await self.fast(prompt)
            return await self.instant(prompt)

        except Exception:
            traceback.print_exc()
            return "GPT-5 Bridge error."

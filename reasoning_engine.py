"""
REASONING ENGINE – GPT-5 MULTI-AGENT BRAIN
------------------------------------------
Tři vrstvy:
1) INTENT ANALYZER  – čte vstup a určí co uživatel chce
2) PLANNER AGENT    – rozbije úkol na jednotlivé kroky
3) CRITIC AGENT     – opraví chyby, zkontroluje logiku

Výstup:
dict = {
    "intent": "...",
    "steps": [...],
    "final_action": {...}
}
"""

import asyncio
from typing import Dict, Any


class ReasoningEngine:

    def __init__(self, gpt5_bridge, memory_engine):
        self.gpt = gpt5_bridge
        self.memory = memory_engine

    # ----------------------------------------------
    # MAIN ENTRY
    # ----------------------------------------------
    async def process(self, user_text: str) -> Dict[str, Any]:
        """
        Hlavní metoda.
        Vrátí strukturovaný plán, kterému kernel rozumí.
        """

        # 1️⃣ Intent (co uživatel chce)
        intent = await self._get_intent(user_text)

        # 2️⃣ Planner (jak to provést)
        plan = await self._create_plan(user_text, intent)

        # 3️⃣ Critic (opraví logiku)
        checked = await self._critic_review(plan)

        return {
            "intent": intent,
            "steps": checked["steps"],
            "final_action": checked["final_action"]
        }

    # ----------------------------------------------
    # INTENT ANALYZER (GPT-5)
    # ----------------------------------------------
    async def _get_intent(self, text: str) -> str:
        prompt = f"""
        You are an INTENT ANALYZER for Jarvis OS.
        Extract user intent from:

        "{text}"

        Respond with one short label only:
        categories examples:
        - system.status
        - system.memory
        - crypto.check
        - villa.floor
        - conversation.general
        - command.execute
        - data.request
        """

        response = await self.gpt.ask(prompt)
        return response.strip()

    # ----------------------------------------------
    # PLANNER AGENT (GPT-5)
    # ----------------------------------------------
    async def _create_plan(self, text: str, intent: str) -> Dict[str, Any]:
        prompt = f"""
        You are a PLANNING AGENT for Jarvis OS.
        Based on user text and intent, create steps:

        USER TEXT: {text}
        INTENT: {intent}

        Output JSON:
        {{
            "steps": ["step1", "step2", ...],
            "final_action": {{
                "type": "<system|memory|crypto|custom>",
                "command": "<command to kernel>"
            }}
        }}
        """

        result = await self.gpt.ask_json(prompt)
        return result

    # ----------------------------------------------
    # CRITIC AGENT (GPT-5)
    # ----------------------------------------------
    async def _critic_review(self, plan: Dict[str, Any]) -> Dict[str, Any]:
        prompt = f"""
        You are a CRITIC AGENT for Jarvis OS.
        Validate plan for logical consistency, remove unnecessary steps,
        simplify commands, and ensure final_action is executable.

        PLAN:
        {plan}

        Return clean JSON plan with same structure.
        """

        result = await self.gpt.ask_json(prompt)
        return result

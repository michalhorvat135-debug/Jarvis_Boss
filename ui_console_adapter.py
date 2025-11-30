"""
UI CONSOLE ADAPTER
-------------------
Vrstva mezi JARVIS UI (Kivy, web, CLI) a hlavním systémem.

Poskytuje:
    • asynchronní přenos příkazů
    • safe queue (UI nikdy nezamrzne)
    • API: handle_input() -> router -> kernel
    • callback: on_output(text) -> UI
"""

import asyncio
from typing import Callable, Optional


class UIConsoleAdapter:
    def __init__(self,
                 router,
                 kernel,
                 gpt_bridge,
                 on_output: Optional[Callable[[str], None]] = None):

        self.router = router
        self.kernel = kernel
        self.gpt = gpt_bridge

        # Funkce, kterou UI použije na výpis textu
        self.on_output = on_output or (lambda text: print(text))

        # Queue pro zprávy
        self.queue = asyncio.Queue()

        # Stav
        self.running = False
        print("[UI ADAPTER] Ready")

    # -------------------------------------------------------
    #  PUBLIC API
    # -------------------------------------------------------

    async def start(self):
        """Spustí UI listener."""
        if self.running:
            return

        self.running = True
        asyncio.create_task(self._process_queue())
        self.on_output("> JARVIS ONLINE\n")

    async def stop(self):
        self.running = False

    async def handle_input(self, text: str):
        """
        Hlavní funkce: UI zavolá → příkaz jde do queue → router → kernel → výsledek zpět.
        """
        await self.queue.put(text)

    # -------------------------------------------------------
    #  INTERNAL LOOP
    # -------------------------------------------------------

    async def _process_queue(self):
        """Zpracovává vstupy UI bez zamrznutí aplikace."""
        while self.running:
            command = await self.queue.get()

            # označení pro UI
            self.on_output(f">> {command}\n")

            # krok 1: ROUTER
            route = await self.router.route(command)

            # route = {"type": "system"} nebo {"type": "gpt", "prompt": "..."}
            if route["type"] == "system":
                response = await self.kernel.execute(route)
                self.on_output(response + "\n")

            elif route["type"] == "gpt":
                # GPT-5 dotaz
                answer = await self.gpt.ask(route["prompt"], mode=route.get("mode", "auto"))
                self.on_output("> " + answer + "\n")

            else:
                self.on_output("[ERROR] Unknown route type.\n")

            self.queue.task_done()

    # -------------------------------------------------------
    #  OUTPUT HELPER
    # -------------------------------------------------------

    def print(self, msg: str):
        """UI může použít pro zobrazení systémových zpráv."""
        self.on_output(msg + "\n")

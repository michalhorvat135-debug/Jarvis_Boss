# ============================================================
# ⚙️ PROCESS MANAGER – process_manager.py
# ============================================================
"""
ProcessManager ovládá všechny běžící procesy JARVISe:

- async tasky
- externí moduly (voice, UI, kernel loops)
- restartování tasků při pádu
- bezpečné stop/start

Slouží jako centrální orchestrátor.
"""

from __future__ import annotations
import asyncio
import logging
from typing import Callable, Dict, Optional

logger = logging.getLogger("process_manager")
if not logger.handlers:
    logging.basicConfig(
        filename="logs/process_manager.log",
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
    )


class ProcessManager:
    def __init__(self):
        self.tasks: Dict[str, asyncio.Task] = {}
        self._running = True

    # --------------------------------------------------------
    # PUBLIC API
    # --------------------------------------------------------

    def start_task(self, name: str, coroutine: Callable[..., asyncio.Task]):
        """Spustí async proces a přidá do registry."""
        if name in self.tasks:
            logger.warning(f"Process '{name}' already running.")
            return

        task = asyncio.create_task(self._task_wrapper(name, coroutine))
        self.tasks[name] = task
        logger.info(f"Started process '{name}'")

    def stop_task(self, name: str):
        if name not in self.tasks:
            return
        task = self.tasks[name]
        task.cancel()
        logger.info(f"Stopped process '{name}'")

    def stop_all(self):
        self._running = False
        for name, task in list(self.tasks.items()):
            task.cancel()
            logger.info(f"Stopped process '{name}'")
        self.tasks.clear()

    # --------------------------------------------------------
    # INTERNAL
    # --------------------------------------------------------

    async def _task_wrapper(self, name: str, coro):
        """Automatický restart při pádu."""
        while self._running:
            try:
                await coro()
            except asyncio.CancelledError:
                break
            except Exception as e:
                logger.exception(f"Process '{name}' crashed: {e}")
                await asyncio.sleep(1)  # restart delay

        logger.info(f"Process '{name}' terminated.")

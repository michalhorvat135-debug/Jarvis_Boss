"""
REASONING WATCHDOG
Hlídá reasoning queue, resetuje deadlocky, timeouty a padlé workery.
"""

import asyncio
import time


class ReasoningWatchdog:
    def __init__(self, queue, timeout=20):
        self.queue = queue
        self.timeout = timeout
        self.last_activity = time.time()
        self.running = False

    async def pulse(self):
        """Volá se z queue, kdykoli se něco děje."""
        self.last_activity = time.time()

    async def start(self):
        if self.running:
            return
        self.running = True
        print("[WATCHDOG] Started")

        asyncio.create_task(self._loop())

    async def _loop(self):
        while self.running:
            await asyncio.sleep(3)

            inactive_for = time.time() - self.last_activity

            if inactive_for > self.timeout:
                print("[WATCHDOG] ⚠ DEADLOCK DETECTED — restarting workers")

                # zastavit staré workery
                for w in self.queue.workers:
                    w.cancel()

                # vyčistit záznamy
                self.queue.workers = []
                self.queue.running = False

                # nastartovat znova
                await self.queue.start()

                # heartbeat reset
                self.last_activity = time.time()

    async def stop(self):
        self.running = False

"""
KERNEL ↔ REASONING QUEUE BRIDGE
Kernel přijímá výsledky reasoning engine a posílá je dál do UI / systémů.
"""

import asyncio


class KernelQueueLink:
    def __init__(self, kernel, reasoning_queue, event_bus=None):
        self.kernel = kernel
        self.queue = reasoning_queue
        self.event_bus = event_bus
        self.running = False

    async def start(self):
        if self.running:
            return

        self.running = True
        print("[KERNEL-LINK] Bridge online")

        asyncio.create_task(self._listener())

    async def _listener(self):
        while self.running:
            await asyncio.sleep(0.1)

            # event_bus → realtime zprávy do kernelu
            if self.event_bus:
                await self.event_bus.subscribe("reasoning:done", self._handle_done)

    async def _handle_done(self, data):
        task_id = data.get("id")
        result = data.get("result")

        await self.kernel.receive_reasoning_output(task_id, result)

    async def stop(self):
        self.running = False

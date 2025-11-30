"""
ASYNC REASONING QUEUE
-----------------------------------------
Umožňuje JARVISOVI:
    • řešit více úkolů paralelně
    • udržovat pořadí
    • řídit priority
    • restartovat spadlé úlohy
    • běžet nonstop bez zamrznutí

Napojení:
    router_core  →  queue.push(task)
    queue        →  reasoning_engine.process()
    kernel       ←  výsledek
"""

import asyncio
import uuid
from typing import Dict, Any, Callable


class ReasoningTask:
    def __init__(self, text: str, priority: int = 5):
        self.id = str(uuid.uuid4())[:8]
        self.text = text
        self.priority = priority
        self.status = "pending"
        self.result = None


class ReasoningQueue:
    def __init__(self, reasoning_engine, event_bus=None, concurrency: int = 3):
        self.engine = reasoning_engine
        self.event_bus = event_bus
        self.queue = asyncio.PriorityQueue()
        self.concurrency = concurrency
        self.workers = []
        self.running = False

    # -----------------------------------------------------
    # PUBLIC – přidání tasku
    # -----------------------------------------------------
    async def push(self, text: str, priority: int = 5) -> str:
        task = ReasoningTask(text, priority)
        await self.queue.put((priority, task))
        return task.id

    # -----------------------------------------------------
    # START WORKERS
    # -----------------------------------------------------
    async def start(self):
        if self.running:
            return

        self.running = True
        print("[REASONING QUEUE] Starting workers...")

        for _ in range(self.concurrency):
            w = asyncio.create_task(self._worker())
            self.workers.append(w)

    # -----------------------------------------------------
    # WORKER LOOP
    # -----------------------------------------------------
    async def _worker(self):
        while self.running:
            _, task = await self.queue.get()

            try:
                task.status = "processing"

                # odeslání eventu UI / kernelu
                if self.event_bus:
                    await self.event_bus.emit("reasoning:start", {"id": task.id})

                # *** TADY PROBÍHÁ MOZKOVÁ PRÁCE ***
                result = await self.engine.process(task.text)

                task.result = result
                task.status = "done"

                if self.event_bus:
                    await self.event_bus.emit("reasoning:done", {
                        "id": task.id,
                        "result": result
                    })

            except Exception as e:
                task.status = "error"
                task.result = str(e)

                if self.event_bus:
                    await self.event_bus.emit("reasoning:error", {
                        "id": task.id,
                        "error": str(e)
                    })

            finally:
                self.queue.task_done()

    # -----------------------------------------------------
    # STOP
    # -----------------------------------------------------
    async def stop(self):
        self.running = False
        for w in self.workers:
            w.cancel()

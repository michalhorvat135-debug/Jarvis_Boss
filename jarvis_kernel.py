"""
JARVIS KERNEL V3 – NANOKERNEL
Ultra–modularní jádro pro AI operační systém.
Čisté API, žádná logika uvnitř. Jen orchestrace.
"""

import asyncio
import uuid
import time


class JarvisKernelV3:
    def __init__(self, event_bus, router, reasoning_queue, agent_core, storage):
        self.event_bus = event_bus
        self.router = router
        self.reasoning = reasoning_queue
        self.agent_core = agent_core
        self.storage = storage

        self.boot_time = time.time()
        self.active_tasks = {}
        self.running = False

    # -------------------------------------------------------
    # 🔥 BOOT SEQUENCE
    # -------------------------------------------------------

    async def boot(self):
        if self.running:
            return

        print("\n[KERNEL V3] Booting system…")
        self.running = True

        await self.event_bus.start()
        await self.reasoning.start()
        await self.agent_core.start()
        await self.router.start()

        await self._subscribe_events()

        print("[KERNEL V3] System online.")

    # -------------------------------------------------------
    # 🔥 EVENT SUBSCRIPTIONS (realtime AI OS)
    # -------------------------------------------------------

    async def _subscribe_events(self):
        await self.event_bus.subscribe("input:user", self._handle_user_input)
        await self.event_bus.subscribe("reasoning:done", self._handle_reasoning_result)
        await self.event_bus.subscribe("agent:output", self._handle_agent_output)

    # -------------------------------------------------------
    # 🔥 INPUT → ROUTER → DESTINATION
    # -------------------------------------------------------

    async def _handle_user_input(self, data):
        text = data.get("text", "")
        task_id = str(uuid.uuid4())

        self.active_tasks[task_id] = {"input": text, "timestamp": time.time()}

        route = await self.router.route(text)

        if route == "agent":
            await self.agent_core.enqueue(task_id, text)

        elif route == "reasoning":
            await self.reasoning.enqueue(task_id, text)

        else:
            await self.event_bus.emit("ui:output", {
                "task": task_id,
                "result": f"[KERNEL] Unknown route: {route}"
            })

    # -------------------------------------------------------
    # 🔥 REASONING → KERNEL → UI
    # -------------------------------------------------------

    async def _handle_reasoning_result(self, data):
        task = data.get("id")
        result = data.get("result", "")

        if task in self.active_tasks:
            del self.active_tasks[task]

        await self.event_bus.emit("ui:output", {
            "task": task,
            "type": "reasoning",
            "result": result
        })

    # -------------------------------------------------------
    # 🔥 AGENT OUTPUT → UI
    # -------------------------------------------------------

    async def _handle_agent_output(self, data):
        task = data.get("task")
        result = data.get("result")

        await self.event_bus.emit("ui:output", {
            "task": task,
            "type": "agent",
            "result": result
        })

    # -------------------------------------------------------
    # 🔥 STATUS SNAPSHOT
    # -------------------------------------------------------

    def status(self):
        uptime = round(time.time() - self.boot_time, 2)
        return {
            "uptime": uptime,
            "tasks": len(self.active_tasks),
            "reasoning_queue": len(self.reasoning.queue),
            "agents": self.agent_core.active_count(),
            "router_online": True,
            "event_bus": True,
        }

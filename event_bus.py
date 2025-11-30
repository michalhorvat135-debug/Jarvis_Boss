# ============================================================
# JARVIS OS - EVENT BUS SYSTEM
# Central async communication hub for all modules
# ============================================================

import asyncio
import traceback
from typing import Callable, Dict, List, Any


class EventBus:
    """Global event hub for Jarvis OS"""

    def __init__(self):
        self._subscribers: Dict[str, List[Callable]] = {}
        self._lock = asyncio.Lock()

    # --------------------------------------------------------
    # Subscribe to an event
    # --------------------------------------------------------
    def subscribe(self, event_name: str, callback: Callable):
        """Register a callback for an event"""
        if event_name not in self._subscribers:
            self._subscribers[event_name] = []
        self._subscribers[event_name].append(callback)

    # --------------------------------------------------------
    # Unsubscribe
    # --------------------------------------------------------
    def unsubscribe(self, event_name: str, callback: Callable):
        """Remove callback from event"""
        if event_name in self._subscribers:
            if callback in self._subscribers[event_name]:
                self._subscribers[event_name].remove(callback)

    # --------------------------------------------------------
    # Emit event
    # --------------------------------------------------------
    async def emit(self, event_name: str, data: Any = None):
        """
        Emit event asynchronously.
        All subscribers will receive the data.
        """

        async with self._lock:
            handlers = self._subscribers.get(event_name, [])

            for handler in handlers:
                try:
                    if asyncio.iscoroutinefunction(handler):
                        await handler(data)
                    else:
                        # run sync handlers in background thread
                        loop = asyncio.get_event_loop()
                        await loop.run_in_executor(None, handler, data)
                except Exception:
                    print(f"\n[EVENT ERROR] Handler for '{event_name}' failed:")
                    traceback.print_exc()

    # --------------------------------------------------------
    # Emit event synchronously (rare use)
    # --------------------------------------------------------
    def emit_sync(self, event_name: str, data: Any = None):
        """Emit event immediately (blocking)"""
        handlers = self._subscribers.get(event_name, [])

        for handler in handlers:
            try:
                handler(data)
            except Exception:
                print(f"\n[EVENT ERROR] Sync handler for '{event_name}' failed:")
                traceback.print_exc()


# ============================================================
# GLOBAL INSTANCE
# ============================================================
event_bus = EventBus()

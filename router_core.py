# ============================================================
# JARVIS OS - ROUTER CORE 2.0
# Directs commands → GPT-5 reasoning → modules → responses
# ============================================================

import asyncio
import traceback
from typing import Any, Dict, Callable, List

from event_bus import event_bus


class RouterCore:

    def __init__(self):
        self.modules: Dict[str, Callable] = {}     # registered handlers
        self.aliases: Dict[str, str] = {}          # name → real command
        self.fallback_handler: Callable = None     # GPT-5 reasoning
        self.history: List[Dict[str, Any]] = []    # last commands

    # ------------------------------------------------------------
    # Register command handler
    # ------------------------------------------------------------
    def register(self, command: str, handler: Callable, aliases: List[str] = None):
        """Register handler for main command + aliases"""

        command = command.lower()
        self.modules[command] = handler

        if aliases:
            for alias in aliases:
                self.aliases[alias.lower()] = command

    # ------------------------------------------------------------
    # Set fallback engine (GPT-5 reasoning)
    # ------------------------------------------------------------
    def set_fallback(self, handler: Callable):
        """Called when no command matches"""
        self.fallback_handler = handler

    # ------------------------------------------------------------
    # Resolve final command name
    # ------------------------------------------------------------
    def _resolve(self, cmd: str) -> str:
        """Return canonical command name"""
        c = cmd.lower().strip()

        if c in self.modules:
            return c

        if c in self.aliases:
            return self.aliases[c]

        return None

    # ------------------------------------------------------------
    # Execute command (main entry)
    # ------------------------------------------------------------
    async def execute(self, text: str) -> Any:
        """Main router logic"""

        original = text.strip()
        self.history.append({"input": original})

        # Fire event → new command received
        await event_bus.emit("command_received", original)

        # Extract first word as command
        cmd = original.split(" ")[0].lower()
        args = original[len(cmd):].strip()

        target = self._resolve(cmd)

        # --------------------------------------------------------
        # 1) Known command → call module handler
        # --------------------------------------------------------
        if target:
            try:
                handler = self.modules[target]
                result = await handler(original, args)
                self.history[-1]["result"] = result

                await event_bus.emit("command_success", {
                    "command": cmd,
                    "args": args,
                    "result": result
                })

                return result

            except Exception as e:
                traceback.print_exc()
                await event_bus.emit("command_error", {
                    "command": cmd,
                    "error": str(e)
                })
                return f"❌ Handler error: {e}"

        # --------------------------------------------------------
        # 2) Fallback → GPT-5 reasoning engine
        # --------------------------------------------------------
        if self.fallback_handler:
            try:
                result = await self.fallback_handler(original)
                self.history[-1]["result"] = result

                await event_bus.emit("command_fallback", {
                    "command": original,
                    "result": result
                })

                return result

            except Exception as e:
                traceback.print_exc()
                return f"❌ Fallback error: {e}"

        # --------------------------------------------------------
        # 3) Nothing matched
        # --------------------------------------------------------
        return "❓ Unknown command. No handler registered."


# ============================================================
# GLOBAL INSTANCE
# ============================================================

router = RouterCore()

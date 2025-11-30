"""
PLUGIN MANAGER – Dynamické načítání rozšiřujících modulů JARVIS OS
Autor: JARVIS V9 Architecture
"""

import importlib
import os
import sys
import traceback
from typing import Dict, Any, Optional


class PluginManager:
    """
    Načítá, registruje a spravuje pluginy uvnitř J_OS/plugins/
    Podporuje:
        – hot reload
        – bezpečné načtení
        – správu stavu pluginů
    """

    def __init__(self, plugin_dir: str = "plugins"):
        self.plugin_dir = plugin_dir
        self.plugins: Dict[str, Any] = {}
        self.failed_plugins: Dict[str, str] = {}

        # přidáme cestu pro importy
        if self.plugin_dir not in sys.path:
            sys.path.append(self.plugin_dir)

        os.makedirs(self.plugin_dir, exist_ok=True)

    # --------------------------------------------------------

    def discover_plugins(self) -> Dict[str, str]:
        """Najde všechny .py pluginy ve složce."""
        found = {}

        for file in os.listdir(self.plugin_dir):
            if file.endswith(".py") and not file.startswith("__"):
                plugin_name = file[:-3]
                found[plugin_name] = file

        return found

    # --------------------------------------------------------

    def load_plugin(self, name: str) -> bool:
        """Načte konkrétní plugin."""
        try:
            module = importlib.import_module(name)
            importlib.reload(module)

            self.plugins[name] = module
            print(f"[PLUGIN] Loaded: {name}")
            return True

        except Exception as e:
            error_msg = f"{e}\n{traceback.format_exc()}"
            self.failed_plugins[name] = error_msg
            print(f"[PLUGIN ERROR] Failed to load {name}:\n{error_msg}")
            return False

    # --------------------------------------------------------

    def load_all(self):
        """Načte všechny dostupné pluginy."""
        discovered = self.discover_plugins()

        for name in discovered:
            self.load_plugin(name)

    # --------------------------------------------------------

    def unload_plugin(self, name: str):
        """Vypne plugin – odebere ho z runtime."""
        if name in self.plugins:
            del self.plugins[name]
            print(f"[PLUGIN] Unloaded: {name}")

    # --------------------------------------------------------

    def reload_plugin(self, name: str):
        """Reload pluginu bez restartu OS."""
        if name in self.plugins:
            print(f"[PLUGIN] Reloading: {name}")
            return self.load_plugin(name)

        print(f"[PLUGIN] Plugin not loaded: {name}")
        return False

    # --------------------------------------------------------

    def get_plugin(self, name: str) -> Optional[Any]:
        """Vrátí plugin modul."""
        return self.plugins.get(name)

    # --------------------------------------------------------

    def get_status(self) -> Dict[str, Any]:
        """Vrátí stav plugin systému."""
        return {
            "loaded": list(self.plugins.keys()),
            "failed": self.failed_plugins
        }

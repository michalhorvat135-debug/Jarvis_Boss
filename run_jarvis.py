# ============================================================
# 🚀 JARVIS MASTER BOOT FILE – run_jarvis.py
# ============================================================

import asyncio
from jarvis_kernel import JarvisKernel
from config_loader import load_config

async def main():
    print("\n========================================")
    print("        J A R V I S   O S   V 9")
    print("========================================\n")

    # Načteni configu
    config = load_config()

    # Jádro
    kernel = JarvisKernel()

    # Start JARVISE
    await kernel.start()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n👋 JARVIS OS shutting down...")

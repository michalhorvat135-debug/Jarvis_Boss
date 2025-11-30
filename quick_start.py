#!/usr/bin/env python3
"""
JARVIS QUICK SETUP
One-click setup and run for JARVIS Ultimate
"""

import os
import sys
import subprocess
import platform
from pathlib import Path

def setup_and_run():
    """Quick setup and run JARVIS"""
    
    print("""
    ╔══════════════════════════════════════════╗
    ║     JARVIS ULTIMATE - QUICK SETUP        ║
    ╚══════════════════════════════════════════╝
    """)
    
    # 1. Check Python version
    if sys.version_info < (3, 7):
        print("❌ Python 3.7+ required!")
        sys.exit(1)
    
    print("✅ Python version OK")
    
    # 2. Install required packages
    print("\n📦 Installing required packages...")
    
    packages = [
        "aiohttp",
        "colorama",
        "requests"
    ]
    
    for package in packages:
        try:
            __import__(package)
            print(f"  ✅ {package} already installed")
        except ImportError:
            print(f"  📥 Installing {package}...")
            subprocess.run([sys.executable, "-m", "pip", "install", package], 
                         capture_output=True)
    
    # 3. Create directories
    print("\n📁 Creating directories...")
    dirs = ["jarvis_eternal_memory", "jarvis_capabilities", "villa_m_bible"]
    for d in dirs:
        Path(d).mkdir(exist_ok=True)
        print(f"  ✅ {d}/")
    
    # 4. Create simple config
    print("\n⚙️  Creating config...")
    config = """
OPENAI_API_KEY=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
ELEVENLABS_API_KEY=d5d3056f38b73e2c581734b1ca02ad53629e27f6068e689dfe86e7a388f2b
ELEVENLABS_VOICE_ID=GzE4TcXfh9rYCU9gVgPp
"""
    
    with open(".env", "w") as f:
        f.write(config)
    print("  ✅ Config created")
    
    # 5. Check for main file
    if not Path("jarvis_ultimate_complete.py").exists():
        print("\n⚠️  jarvis_ultimate_complete.py not found!")
        print("Creating minimal version for testing...")
        
        # Create minimal JARVIS for testing
        with open("jarvis_minimal.py", "w") as f:
            f.write('''#!/usr/bin/env python3
"""JARVIS Minimal Test Version"""

import asyncio
import json
from pathlib import Path
from datetime import datetime

class JarvisMinimal:
    def __init__(self):
        self.memory_file = Path("jarvis_memory.json")
        self.memory = self.load_memory()
        self.message_count = len(self.memory.get("messages", []))
        
    def load_memory(self):
        if self.memory_file.exists():
            with open(self.memory_file) as f:
                return json.load(f)
        return {"messages": []}
    
    def save_memory(self):
        with open(self.memory_file, "w") as f:
            json.dump(self.memory, f, indent=2)
    
    async def process(self, command):
        self.message_count += 1
        
        # Save to memory
        self.memory["messages"].append({
            "num": self.message_count,
            "user": command,
            "time": datetime.now().isoformat()
        })
        self.save_memory()
        
        # Simple responses
        if "hello" in command.lower():
            return "Hello! I am JARVIS, your AI assistant."
        elif "memory" in command.lower():
            return f"I have {self.message_count} messages in memory."
        elif "villa" in command.lower():
            return "Villa M Universe: Currently on floor B1"
        else:
            return f"Processing: {command} (Message #{self.message_count})"

async def main():
    jarvis = JarvisMinimal()
    
    print("""
    ══════════════════════════════════════════
           JARVIS MINIMAL TEST VERSION
    ══════════════════════════════════════════
    Messages in memory: {}
    Type 'exit' to quit
    ══════════════════════════════════════════
    """.format(jarvis.message_count))
    
    while True:
        try:
            cmd = input(f"[Message #{jarvis.message_count + 1}] > ")
            if cmd.lower() == "exit":
                break
            
            response = await jarvis.process(cmd)
            print(f"JARVIS: {response}\\n")
            
        except KeyboardInterrupt:
            break
    
    print("\\nGoodbye! Memory saved.")

if __name__ == "__main__":
    asyncio.run(main())
''')
        
        print("  ✅ Created jarvis_minimal.py for testing")
        main_file = "jarvis_minimal.py"
    else:
        main_file = "jarvis_ultimate_complete.py"
    
    # 6. Run JARVIS
    print("\n" + "="*50)
    print("🚀 STARTING JARVIS...")
    print("="*50 + "\n")
    
    subprocess.run([sys.executable, main_file])

if __name__ == "__main__":
    try:
        setup_and_run()
    except KeyboardInterrupt:
        print("\n\nShutdown complete.")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        input("\nPress Enter to exit...")

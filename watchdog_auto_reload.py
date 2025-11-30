# ============================================================
# 🔄 AUTO RELOAD SYSTEM - Watchdog
# Restartuje Jarvise při změně souborů
# ============================================================

import time
import os
import sys
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

class ReloadHandler(FileSystemEventHandler):
    def __init__(self, watch_dir):
        self.watch_dir = watch_dir

    def on_modified(self, event):
        if event.src_path.endswith(".py"):
            print(f"🔁 Soubor změněn: {event.src_path}")
            print("Restartuji Jarvise...")
            os.execv(sys.executable, ["python"] + sys.argv)

def start_watchdog():
    watch_dir = os.getcwd()
    event_handler = ReloadHandler(watch_dir)
    observer = Observer()
    observer.schedule(event_handler, watch_dir, recursive=True)
    observer.start()
    print("👁️ Watchdog běží – sleduje změny ve složkách...")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()

if __name__ == "__main__":
    start_watchdog()
# ============================================================
# 📊 PERFORMANCE MONITOR - System Metrics Tracker
# ============================================================

import psutil
import time
import logging

class PerformanceMonitor:
    def __init__(self, log_path="logs/performance.log"):
        self.log_path = log_path
        logging.basicConfig(filename=log_path, level=logging.INFO)

    def log_metrics(self):
        """Zaznamená využití CPU, RAM a disku."""
        cpu = psutil.cpu_percent(interval=1)
        memory = psutil.virtual_memory().percent
        disk = psutil.disk_usage("/").percent

        log_entry = f"CPU: {cpu}% | RAM: {memory}% | DISK: {disk}%"
        logging.info(log_entry)
        print(log_entry)

    def monitor_loop(self, interval=60):
        """Pravidelné měření výkonu"""
        while True:
            self.log_metrics()
            time.sleep(interval)


if __name__ == "__main__":
    monitor = PerformanceMonitor()
    print("🧠 Performance Monitor běží...")
    monitor.monitor_loop()
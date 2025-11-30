"""
SCHEDULER CORE – JARVIS OS V9
Autor: JARVIS Architecture Team

Modul zajišťuje:
    • plánování úloh v reálném čase
    • podporu intervalů
    • cron-like plánování
    • async / sync joby
"""

import time
import threading
from datetime import datetime
from typing import Callable, Optional, Dict, Any
import traceback


class ScheduledTask:
    def __init__(self,
                 callback: Callable,
                 run_at: Optional[datetime] = None,
                 interval: Optional[int] = None,
                 cron: Optional[Dict[str, Any]] = None,
                 task_id: Optional[str] = None):

        self.callback = callback
        self.run_at = run_at
        self.interval = interval
        self.cron = cron
        self.task_id = task_id or f"task_{int(time.time()*1000)}"
        self.last_run = None


class SchedulerCore:
    """
    Jednoduchý, extrémně stabilní plánovač.
    Používá 1 thread: scheduler_loop(), který nonstop běží a kouká na čas.
    """

    def __init__(self):
        self.tasks: Dict[str, ScheduledTask] = {}
        self.running = False
        self.thread: Optional[threading.Thread] = None
        self.lock = threading.Lock()

    # ------------------------------------------------------------
    #                 TASK REGISTRATION
    # ------------------------------------------------------------

    def add_at(self, when: datetime, callback: Callable, task_id: str = None):
        """Spustí úkol v určitém čase."""
        task = ScheduledTask(callback, run_at=when, task_id=task_id)
        with self.lock:
            self.tasks[task.task_id] = task
        return task.task_id

    def add_interval(self, seconds: int, callback: Callable, task_id: str = None):
        """Spustí úkol opakovaně každých X sekund."""
        task = ScheduledTask(callback, interval=seconds, task_id=task_id)
        with self.lock:
            self.tasks[task.task_id] = task
        return task.task_id

    def add_cron(self, cron_dict: Dict[str, Any], callback: Callable, task_id: str = None):
        """
        Cron-like:
        {
            "minute": "*",
            "hour": "12",
            "dow": "*"
        }
        """
        task = ScheduledTask(callback, cron=cron_dict, task_id=task_id)
        with self.lock:
            self.tasks[task.task_id] = task
        return task.task_id

    # ------------------------------------------------------------
    #                      CRON CHECK
    # ------------------------------------------------------------

    def _cron_match(self, cron: Dict[str, Any], now: datetime) -> bool:
        def match(field, value):
            if value == "*":
                return True
            return str(field) == str(value)

        return (
            match(now.minute, cron.get("minute", "*")) and
            match(now.hour, cron.get("hour", "*")) and
            match(now.weekday(), cron.get("dow", "*"))
        )

    # ------------------------------------------------------------
    #                 MAIN SCHEDULER LOOP
    # ------------------------------------------------------------

    def scheduler_loop(self):
        while self.running:
            now = datetime.now()

            with self.lock:
                tasks_copy = list(self.tasks.values())

            for task in tasks_copy:
                try:
                    # Jednorázový úkol v čase
                    if task.run_at:
                        if now >= task.run_at:
                            task.callback()
                            del self.tasks[task.task_id]
                            continue

                    # Intervalový úkol
                    if task.interval:
                        if not task.last_run or (time.time() - task.last_run >= task.interval):
                            task.callback()
                            task.last_run = time.time()
                            continue

                    # Cron task
                    if task.cron:
                        if self._cron_match(task.cron, now):
                            if not task.last_run or now.minute != datetime.fromtimestamp(task.last_run).minute:
                                task.callback()
                                task.last_run = time.time()
                                continue

                except Exception:
                    print(f"[Scheduler] Error in task {task.task_id}")
                    traceback.print_exc()

            time.sleep(0.5)  # CPU sleep

    # ------------------------------------------------------------
    #                CONTROL FUNCTIONS
    # ------------------------------------------------------------

    def start(self):
        if not self.running:
            self.running = True
            self.thread = threading.Thread(target=self.scheduler_loop, daemon=True)
            self.thread.start()
            print("[Scheduler] Started")

    def stop(self):
        self.running = False
        print("[Scheduler] Stopped")

    def remove_task(self, task_id: str):
        with self.lock:
            if task_id in self.tasks:
                del self.tasks[task_id]

    def list_tasks(self):
        with self.lock:
            return list(self.tasks.keys())

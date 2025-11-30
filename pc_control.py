import os
import psutil

def get_status():
    return {
        "cpu": psutil.cpu_percent(interval=1),
        "ram": psutil.virtual_memory().percent,
        "disk": psutil.disk_usage("/").percent
    }

def open_app(app_name: str):
    try:
        os.startfile(app_name)  # Windows only
        return {"status": "opened", "app": app_name}
    except Exception as e:
        return {"error": str(e)}

def shutdown():
    os.system("shutdown /s /t 1")
    return {"status": "shutting down"}

def restart():
    os.system("shutdown /r /t 1")
    return {"status": "restarting"}

# ==============================================================
# 🖥️ JARVIS SYSTEM CONTROLLER
# ==============================================================
import os
import shutil
import psutil
import subprocess
from datetime import datetime
from config_loader import ConfigLoader

cfg = ConfigLoader()

# ==============================================================
# 🧹 FILE & FOLDER MANAGEMENT
# ==============================================================
def organize_downloads():
    """Třídí soubory v Downloads do kategorií (obrázky, dokumenty, apod.)"""
    user_folder = os.path.expanduser("~")
    download_dir = os.path.join(user_folder, "Downloads")

    if not os.path.exists(download_dir):
        print("❌ Složka Downloads neexistuje.")
        return

    categories = {
        "Images": [".jpg", ".jpeg", ".png", ".gif"],
        "Documents": [".pdf", ".docx", ".txt", ".xlsx"],
        "Videos": [".mp4", ".mov", ".avi"],
        "Archives": [".zip", ".rar", ".7z"],
        "Installers": [".exe", ".msi"]
    }

    for file in os.listdir(download_dir):
        file_path = os.path.join(download_dir, file)
        if os.path.isfile(file_path):
            ext = os.path.splitext(file)[1].lower()
            for folder, exts in categories.items():
                if ext in exts:
                    target_dir = os.path.join(download_dir, folder)
                    os.makedirs(target_dir, exist_ok=True)
                    shutil.move(file_path, os.path.join(target_dir, file))
                    break

    print("✅ Soubory v Downloads byly roztříděny.")

# ==============================================================
# 🎮 GAME MODE / PERFORMANCE MODE
# ==============================================================
def enable_game_mode():
    """Zapne herní režim – vypne nepotřebné procesy a zvýší výkon"""
    print("🎮 Aktivuju herní režim...")
    processes_to_kill = ["OneDrive.exe", "Teams.exe", "Discord.exe"]

    for proc in psutil.process_iter(["name"]):
        try:
            if proc.info["name"] in processes_to_kill:
                proc.kill()
        except Exception:
            pass

    os.system("powercfg -setactive SCHEME_MIN")
    print("✅ Herní režim zapnutý (vysoký výkon).")

def disable_game_mode():
    """Vypne herní režim – vrátí standardní napájecí plán"""
    os.system("powercfg -setactive SCHEME_BALANCED")
    print("🟢 Herní režim vypnutý (standardní výkon).")

# ==============================================================
# 🔊 AUDIO / MEDIA CONTROL
# ==============================================================
def play_music(path):
    """Spustí hudbu z dané cesty"""
    if os.path.exists(path):
        os.startfile(path)
        print(f"🎵 Přehrávám: {os.path.basename(path)}")
    else:
        print("❌ Soubor nenalezen.")

# ==============================================================
# 🔒 SECURITY
# ==============================================================
def lock_screen():
    """Zamkne obrazovku"""
    os.system("rundll32.exe user32.dll,LockWorkStation")
    print("🔒 Obrazovka zamknuta.")

def shutdown():
    """Vypne systém"""
    print("⚠️ Vypínám počítač...")
    os.system("shutdown /s /t 1")

def restart():
    """Restartuje systém"""
    print("🔁 Restart systému...")
    os.system("shutdown /r /t 1")

# ==============================================================
# 📸 CAMERA
# ==============================================================
def take_photo():
    """Otevře kameru a vyfotí snímek (nutný OpenCV)"""
    try:
        import cv2
        cam = cv2.VideoCapture(0)
        ret, frame = cam.read()
        if ret:
            file_path = os.path.join("assets", "photos", f"photo_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg")
            os.makedirs(os.path.dirname(file_path), exist_ok=True)
            cv2.imwrite(file_path, frame)
            print(f"📸 Foto uloženo: {file_path}")
        cam.release()
    except Exception as e:
        print(f"❌ Kamera chyba: {e}")

# ==============================================================
# 🧠 MAIN CONTROL INTERFACE
# ==============================================================
def execute_system_command(command):
    """Hlavní interpret pro systémové příkazy"""
    cmd = command.lower()

    if "hudbu" in cmd or "přehrávej" in cmd:
        play_music("C:\\Users\\Public\\Music")
    elif "třiď soubory" in cmd or "downloads" in cmd:
        organize_downloads()
    elif "herní režim" in cmd:
        enable_game_mode()
    elif "vypni herní režim" in cmd:
        disable_game_mode()
    elif "vypni počítač" in cmd:
        shutdown()
    elif "restartuj" in cmd:
        restart()
    elif "zamkni obrazovku" in cmd:
        lock_screen()
    elif "foto" in cmd or "kamera" in cmd:
        take_photo()
    else:
        print("🤖 Neznámý příkaz pro systém.")

# ==============================================================
# TEST
# ==============================================================
if __name__ == "__main__":
    print("🧠 Test modulu System Controller...")
    organize_downloads()
    enable_game_mode()
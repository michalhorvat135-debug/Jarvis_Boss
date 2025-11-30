# ==============================================================
# 🧠 JARVIS COMMAND ROUTER
# ==============================================================
import re
from ai_core import think
from system_controller import execute_system_command
from voice_engine_v2 import speak_text

# ==============================================================
# 🧩 KLÍČOVÁ MAPA PŘÍKAZŮ
# ==============================================================
commands = {
    r"(herní|game).*(režim|mode)": "enable_game_mode",
    r"(vypni|deaktivuj).*(herní|game)": "disable_game_mode",
    r"(vypni|shut.?down)": "shutdown",
    r"(restart|znovu.start)": "restart",
    r"(foto|kamera|snímek)": "take_photo",
    r"(třiď|organizuj|downloads)": "organize_downloads",
    r"(zamkni|lock).*(obrazovku|screen)": "lock_screen",
    r"(hudbu|music|přehrávej)": "play_music",
}

# ==============================================================
# 🚦 ROUTER FUNKCE
# ==============================================================
def handle_command(text):
    """
    Přijme text (např. 'Jarvisi, zapni herní režim') a rozhodne, co udělat.
    Pokud nenajde shodu, použije GPT think().
    """
    text_lower = text.lower()

    for pattern, action in commands.items():
        if re.search(pattern, text_lower):
            print(f"⚙️ Spouštím systémový příkaz: {action}")
            execute_system_command(text_lower)
            speak_text(f"Hotovo, bráško. Spuštěn příkaz {action}.")
            return

    # Pokud nic nenašel → pošli do GPT
    print("🧩 Neznámý příkaz, posílám do AI jádra...")
    ai_response = think(text)
    speak_text(ai_response)
    return ai_response

# ==============================================================
# TEST
# ==============================================================
if __name__ == "__main__":
    print("🧠 TEST COMMAND ROUTERU")
    while True:
        user_input = input("\n🗣️ Ty: ")
        if user_input.lower() in ["stop", "exit", "konec"]:
            print("👋 Ukončuji router.")
            break
        handle_command(user_input)
# ==============================================================
# 🧠 JARVIS AI CORE - GPT + ELEVENLABS INTEGRATION
# ==============================================================
import openai
import requests
import os
import time
from pathlib import Path
from config_loader import ConfigLoader
from jarvis_memory import JarvisAdvancedMemory

# ==============================================================
# 🔧 INIT CONFIG
# ==============================================================
cfg = ConfigLoader()
openai.api_key = cfg.api_keys["openai"]
ELEVEN_API_KEY = cfg.api_keys["elevenlabs"]

# Inicializuj paměť
memory = JarvisAdvancedMemory()

# Složka pro audio výstupy
AUDIO_OUTPUT = Path("assets/audio")
AUDIO_OUTPUT.mkdir(parents=True, exist_ok=True)

# ==============================================================
# 🎤 ELEVENLABS - TTS FUNKCE
# ==============================================================
def speak(text: str):
    """Promluví pomocí ElevenLabs"""
    try:
        voice = cfg.settings["voice"]["tts_settings"].get("default_voice", "Adam")
        url = "https://api.elevenlabs.io/v1/text-to-speech/" + voice
        headers = {
            "Accept": "audio/mpeg",
            "Content-Type": "application/json",
            "xi-api-key": ELEVEN_API_KEY
        }
        data = {
            "text": text,
            "model_id": "eleven_multilingual_v2",
            "voice_settings": {"stability": 0.4, "similarity_boost": 0.9}
        }
        response = requests.post(url, json=data, headers=headers)

        if response.status_code == 200:
            output_file = AUDIO_OUTPUT / f"tts_{int(time.time())}.mp3"
            with open(output_file, "wb") as f:
                f.write(response.content)
            os.system(f'start {output_file}')  # Windows audio playback
        else:
            print(f"⚠️ ElevenLabs chyba: {response.status_code}")
    except Exception as e:
        print(f"❌ TTS error: {e}")

# ==============================================================
# 💬 GPT RESPONSE FUNKCE
# ==============================================================
def think(prompt: str):
    """Získá odpověď od GPT a uloží ji do paměti"""
    try:
        # Přidej zprávu do paměti
        memory.add_message("user", prompt)

        # Kontext z posledních 100 zpráv
        context = memory.get_conversation_context(100)
        formatted_context = "\n".join(
            [f"{msg.role.upper()}: {msg.message}" for msg in context]
        )

        # Dotaz na GPT-5 (přes OpenAI API)
        response = openai.ChatCompletion.create(
            model="gpt-4o-mini",  # lehčí a rychlejší model, můžeš později přepnout na "gpt-5"
            messages=[
                {"role": "system", "content": "You are Jarvis, an advanced Czech AI assistant with memory and emotions."},
                {"role": "user", "content": f"Context:\n{formatted_context}\n\nUser: {prompt}"}
            ],
            temperature=0.8,
            max_tokens=500
        )

        answer = response.choices[0].message.content.strip()

        # Ulož odpověď do paměti
        memory.add_message("jarvis", answer)
        print(f"\n🤖 JARVIS: {answer}\n")

        # Promluv
        speak(answer)

        return answer

    except Exception as e:
        print(f"❌ GPT Error: {e}")
        return "Došlo k chybě při přemýšlení, bráško."

# ==============================================================
# 🚀 MAIN LOOP
# ==============================================================
def run_jarvis():
    print("🧠 Jarvis AI Core spuštěn. Napiš 'exit' pro ukončení.\n")
    while True:
        user_input = input("🧍 Ty: ")
        if user_input.lower() in ["exit", "quit", "konec"]:
            print("👋 Měj se, bráško!")
            memory.close()
            break
        think(user_input)

# ==============================================================
# TEST START
# ==============================================================
if __name__ == "__main__":
    run_jarvis()
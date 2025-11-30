# ============================================================================
# JARVIS ADVANCED VOICE MODULE (TTS + STT)
# ============================================================================

import os
import time
import speech_recognition as sr
from gtts import gTTS
from playsound import playsound

class JarvisVoice:
    def __init__(self, lang="en", voice_dir="voice_cache"):
        self.lang = lang
        self.voice_dir = voice_dir
        os.makedirs(voice_dir, exist_ok=True)

    # ------------------------------------------------------------
    # 🔊 Text → Hlas (TTS)
    # ------------------------------------------------------------
    def speak(self, text, filename="jarvis_output.mp3"):
        try:
            file_path = os.path.join(self.voice_dir, filename)
            tts = gTTS(text=text, lang=self.lang)
            tts.save(file_path)
            playsound(file_path)
            print(f"[Voice] Jarvis řekl: {text}")
        except Exception as e:
            print(f"[Voice] Chyba při přehrávání: {e}")

    # ------------------------------------------------------------
    # 🎙️ Hlas → Text (STT)
    # ------------------------------------------------------------
    def listen(self, timeout=5):
        recognizer = sr.Recognizer()
        mic = sr.Microphone()
        with mic as source:
            print("[Voice] Naslouchám...")
            recognizer.adjust_for_ambient_noise(source)
            try:
                audio = recognizer.listen(source, timeout=timeout)
                text = recognizer.recognize_google(audio, language=self.lang)
                print(f"[Voice] Rozpoznáno: {text}")
                return text
            except sr.WaitTimeoutError:
                print("[Voice] Timeout — žádný zvuk nezaznamenán.")
                return ""
            except sr.UnknownValueError:
                print("[Voice] Nerozumím.")
                return ""
            except sr.RequestError as e:
                print(f"[Voice] Chyba připojení: {e}")
                return ""

# ============================================================================
# Test
# ============================================================================
if __name__ == "__main__":
    voice = JarvisVoice(lang="en")
    voice.speak("System online. Hello Michal.")
    text = voice.listen()
    if text:
        voice.speak(f"You said: {text}")
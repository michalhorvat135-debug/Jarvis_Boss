# ============================================================
# 🧠 BRAIN CORE - Jarvis Emotion-Aware Voice Control
# File: brain_core.py
# ============================================================

import time
from voice_engine import VoiceEngine
from memory_engine import MemoryEngine
from emotion_controller import EmotionController

class BrainCore:
    def __init__(self):
        self.memory = MemoryEngine()
        self.voice = VoiceEngine()
        self.emotion = EmotionController()
        self.current_mood = "neutral"
        self.last_response = None

    def process_input(self, text: str):
        """Hlavní procesor zprávy"""
        # Ulož do paměti
        self.memory.add_entry("user", text)

        # Analyzuj náladu
        mood = self.emotion.analyze(text)
        self.current_mood = mood

        # Generuj odpověď
        response = self._generate_response(text, mood)

        # Ulož odpověď
        self.memory.add_entry("jarvis", response)

        # Řekni odpověď hlasem podle nálady
        self.voice.speak(response, mood=mood)

        self.last_response = response
        return response

    def _generate_response(self, text, mood):
        """Jednoduchý model odpovědi podle nálady"""
        base_response = "Rozumím, bráško. Hned na tom makám."

        tone_map = {
            "happy": "Zníš skvěle! 😎",
            "sad": "Hele, to bude v pohodě, kámo.",
            "angry": "Klídek, všechno mám pod kontrolou. 💪",
            "excited": "Tohle bude jízda! 🚀",
            "tired": "Jasný, dám to pomalu, žádnej stres. 😴",
            "neutral": "Jasně, jdeme dál.",
        }

        tone = tone_map.get(mood, "")
        return f"{tone} {base_response}"

    def get_status(self):
        """Vrátí aktuální stav mozku"""
        return {
            "mood": self.current_mood,
            "last_response": self.last_response,
            "memory_size": self.memory.count(),
        }

# ============================================================
# TEST
# ============================================================

if __name__ == "__main__":
    jarvis = BrainCore()

    while True:
        user_input = input("🗣️ Ty: ")
        if user_input.lower() in ["exit", "quit", "konec"]:
            break

        response = jarvis.process_input(user_input)
        print(f"🤖 Jarvis: {response}\n")
        time.sleep(0.5)
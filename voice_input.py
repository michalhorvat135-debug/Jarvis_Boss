# ============================================================
# 🎤 VOICE INPUT MODULE - Jarvis CZ
# ============================================================

import speech_recognition as sr
import logging

class VoiceInput:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        logging.basicConfig(filename="logs/voice_input.log", level=logging.INFO)

    def listen(self):
        """Naslouchá a převádí řeč na text"""
        try:
            with self.microphone as source:
                print("🎧 Naslouchám... řekni něco, bosse:")
                self.recognizer.adjust_for_ambient_noise(source)
                audio = self.recognizer.listen(source, phrase_time_limit=6)

            text = self.recognizer.recognize_google(audio, language="cs-CZ")
            print(f"🗣️ Rozpoznáno: {text}")
            return text

        except sr.UnknownValueError:
            print("❌ Nerozumím, zkus to zopakovat.")
            return None
        except sr.RequestError as e:
            logging.error(f"Speech recognition error: {e}")
            return None
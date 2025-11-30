# ==========================================================
# 🧠 JARVIS VOICE ENGINE – FIXED CLASS VERSION
# ==========================================================

import os
import simpleaudio as sa
from elevenlabs import ElevenLabs
from config_loader import ConfigLoader


class VoiceEngine:
    def __init__(self):
        """Inicializace hlasového enginu"""
        print("🧠 Inicializace VoiceEngine…")

        self.cfg = ConfigLoader()
        self.cfg_data = self.cfg.data

        try:
            api_key = self.cfg_data["api_keys"]["elevenlabs"]["api_key"]
            self.client = ElevenLabs(api_key=api_key)
            print("✅ ElevenLabs klient připraven.")
        except Exception as e:
            print(f"❌ Chyba při inicializaci ElevenLabs: {e}")
            self.client = None

        self.voice_map = {
            "happy": "Adam",
            "sad": "Antoni",
            "angry": "Elli",
            "excited": "Charlie",
            "neutral": "Jarvis-CZ"
        }

    def speak(self, text: str, mood: str = "neutral"):
        """Přehraje text pomocí vybraného hlasu podle nálady"""
        if not text.strip():
            return

        if self.client is None:
            print("⚠️ Voice client není aktivní.")
            return

        voice = self.voice_map.get(mood, "Jarvis-CZ")

        try:
            print(f"[VoiceEngine] 🎤 Generuji hlas: {voice} → '{text}'")

            # 🔥 Nový způsob - použijeme MP3 stream místo WAV
            response = self.client.text_to_speech.convert(
                voice_id=self.cfg_data["api_keys"]["elevenlabs"]["voice_id"],
                model_id="eleven_multilingual_v2",
                text=text,
                output_format="mp3_44100_128",  # MP3 místo PCM
                voice_settings={"stability": 0.7, "similarity_boost": 0.8}
            )

            output_path = "output.mp3"
            with open(output_path, "wb") as f:
                for chunk in response:
                    if chunk:
                        f.write(chunk)

            # 🎧 Přehrání pomocí simpleaudio (přes konverzi)
            import tempfile
            from pydub import AudioSegment

            tmp_wav = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
            AudioSegment.from_mp3(output_path).export(tmp_wav.name, format="wav")

            wave_obj = sa.WaveObject.from_wave_file(tmp_wav.name)
            play_obj = wave_obj.play()
            play_obj.wait_done()

            print(f"[VoiceEngine] ✅ Hlas '{voice}' přehrán úspěšně.")

        except Exception as e:
            print(f"❌ Chyba při přehrávání hlasu: {e}")
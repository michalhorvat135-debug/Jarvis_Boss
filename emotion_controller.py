# ============================================================
# ❤️ EMOTION CONTROLLER - Text Emotion Detection
# File: emotion_controller.py
# ============================================================

import re

class EmotionController:
    def __init__(self):
        # Klíčová slova pro základní emoce
        self.emotion_keywords = {
            "happy": ["super", "dobře", "skvěle", "perfektní", "haha", "😂", "😄", "radost", "miluju", "díky"],
            "sad": ["smutný", "špatně", "deprese", "😭", "😢", "unavený z", "nechce se mi", "zklamanej"],
            "angry": ["nasranej", "kurva", "do prdele", "nasere", "grrr", "😡", "naštvanej", "seru", "fakt mě štve"],
            "excited": ["wow", "🔥", "úžasný", "jdem na to", "pecka", "naložíme", "to bude jízda", "mega", "bomba"],
            "tired": ["unavený", "nemůžu", "ospalý", "hotovej", "vyčerpanej", "😴", "bolí mě hlava"],
            "neutral": []
        }

    def analyze(self, text: str) -> str:
        """Základní detekce nálady z textu"""
        text = text.lower()
        scores = {emotion: 0 for emotion in self.emotion_keywords.keys()}

        for emotion, keywords in self.emotion_keywords.items():
            for word in keywords:
                if re.search(rf"\b{re.escape(word)}\b", text):
                    scores[emotion] += 1

        # Najdi nejsilnější emoci
        dominant = max(scores, key=scores.get)
        if scores[dominant] == 0:
            return "neutral"
        return dominant

# ============================================================
# TEST
# ============================================================

if __name__ == "__main__":
    emo = EmotionController()
    while True:
        msg = input("🗣️ Text: ")
        if msg.lower() in ["exit", "quit", "konec"]:
            break
        mood = emo.analyze(msg)
        print(f"🎭 Detekovaná nálada: {mood}\n")
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.properties import StringProperty
import requests, threading

# 🌐 napojení na běžící backend Jarvise
API_URL = "http://192.168.0.142:8000/jarvis"  # adresa tvýho laptopu

class JarvisUI(BoxLayout):
    output_text = StringProperty("")

    def send_message(self):
        user_input = self.ids.user_input.text.strip()
        if not user_input:
            return
        self.output_text += f"\n👤 Ty: {user_input}"
        self.ids.user_input.text = ""
        threading.Thread(target=self.query_jarvis, args=(user_input,)).start()

    def query_jarvis(self, message):
        try:
            r = requests.post(API_URL, json={"message": message})
            if r.status_code == 200:
                reply = r.json().get("reply", "")
                self.output_text += f"\n🤖 Jarvis: {reply}"
            else:
                self.output_text += f"\n⚠️ Chyba serveru: {r.status_code}"
        except Exception as e:
            self.output_text += f"\n❌ Jarvis nedostupný: {e}"

class JarvisApp(App):
    def build(self):
        self.title = "Jarvis Ultra Mobile"
        return JarvisUI()

if __name__ == "__main__":
    JarvisApp().run()
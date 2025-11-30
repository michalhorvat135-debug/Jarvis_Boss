# ===============================================
#  JARVIS UI V3 — HOLO BLUE TERMINAL EDITION
#  Author: M-Systems / Michal & ChatGPT (V9 Kernel)
# ===============================================

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.animation import Animation
from kivy.utils import get_color_from_hex
import asyncio
import datetime
import random

# --- GLOBAL STYLE ---
Window.clearcolor = get_color_from_hex("#000010")

def holo_color():
    shades = ["#00BFFF", "#1E90FF", "#00FFFF", "#00CED1", "#4682B4"]
    return get_color_from_hex(random.choice(shades))

# --- TERMINAL UI ---
class JarvisUI(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation='vertical', padding=20, spacing=10, **kwargs)

        self.output = Label(
            text='> SYSTEM ONLINE\n> INITIALIZING JARVIS INTERFACE...\n',
            font_size=18,
            color=get_color_from_hex("#00BFFF"),
            halign='left',
            valign='top',
            markup=True
        )
        self.output.bind(size=self._update_text_size)

        self.input = TextInput(
            hint_text='ENTER COMMAND...',
            multiline=False,
            background_color=(0.05, 0.1, 0.2, 1),
            foreground_color=get_color_from_hex("#00FFFF"),
            cursor_color=get_color_from_hex("#1E90FF"),
            size_hint_y=None,
            height=45
        )
        self.input.bind(on_text_validate=self.on_enter)

        self.add_widget(self.output)
        self.add_widget(self.input)

        Clock.schedule_once(self.show_boot_sequence, 1)

    def _update_text_size(self, *_):
        self.output.text_size = (self.output.width, None)

    def show_boot_sequence(self, *_):
        boot_lines = [
            "> LINKING TO GPT-5 CORE...",
            "> ACCESSING MEMORY ENGINE...",
            "> CONNECTING TO REASONING MODULE...",
            "> BRIDGE: ACTIVE",
            "> HOLO TERMINAL READY."
        ]
        delay = 0
        for line in boot_lines:
            Clock.schedule_once(lambda dt, t=line: self.animate_text(t + "\n"), delay)
            delay += 0.7

    def animate_text(self, text, delay=0.02):
        for i, char in enumerate(text):
            Clock.schedule_once(lambda dt, c=char: self.append_char(c), i * delay)

    def append_char(self, char):
        self.output.text += char

    def on_enter(self, instance):
        cmd = self.input.text.strip()
        self.input.text = ''
        if not cmd:
            return
        self.animate_text(f"\n>> {cmd}\n")
        Clock.schedule_once(lambda dt: asyncio.run(self.handle_command(cmd)), 0.3)

    async def handle_command(self, cmd: str):
        # --- Simple logic ---
        cmd = cmd.lower()
        time = datetime.datetime.now().strftime("%H:%M:%S")

        responses = {
            "hello": f"[color=#00FFFF]JARVIS:[/color] Welcome back, Commander.",
            "status": "[color=#00FFFF]JARVIS:[/color] All systems nominal.",
            "time": f"[color=#00FFFF]JARVIS:[/color] Current system time: {time}",
            "ai": "[color=#00FFFF]JARVIS:[/color] GPT-5 Core Connected.",
            "clear": "> SCREEN CLEARED.\n"
        }

        if cmd == "clear":
            self.output.text = ""
            return

        response = responses.get(cmd, "[color=#00FFFF]JARVIS:[/color] Unknown command.")
        await self.type_response(response)

    async def type_response(self, text):
        for i in range(len(text)):
            self.output.text += text[i]
            await asyncio.sleep(0.01)
        self.output.text += "\n"

# --- APP WRAPPER ---
class JarvisUIApp(App):
    def build(self):
        return JarvisUI()

# --- RUN ---
if __name__ == "__main__":
    JarvisUIApp().run()

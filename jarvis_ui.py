"""
JARVIS UI V3
Ultra-smooth AI Terminál s animacemi, GPU renderingem a event-bus propojením.
Navrženo pro Kernel V3.
"""

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.clock import Clock
from kivy.animation import Animation
from kivy.core.window import Window
from kivy.properties import StringProperty
import asyncio


Window.clearcolor = (0, 0, 0, 1)


class TerminalOutput(Label):
    text_buffer = StringProperty("> SYSTEM ONLINE\n> JARVIS V3 UI READY.\n\n")

    def append(self, text):
        self.text_buffer += text
        self.text = self.text_buffer
        self._animate_pulse()

    def _animate_pulse(self):
        anim = Animation(color=(0.6, 1, 1, 1), duration=0.1) + Animation(color=(0.3, 0.8, 1, 1), duration=0.1)
        anim.start(self)


class JarvisTerminal(BoxLayout):
    def __init__(self, event_bus, **kwargs):
        super().__init__(orientation='vertical', padding=20, spacing=15, **kwargs)

        self.event_bus = event_bus

        # OUTPUT
        self.output = TerminalOutput(
            font_name="RobotoMono",
            font_size=18,
            halign="left",
            valign="top",
            color=(0.3, 0.8, 1, 1)
        )
        self.output.bind(size=lambda *_: self._update_size())
        self.add_widget(self.output)

        # INPUT
        self.input = TextInput(
            hint_text="ENTER COMMAND…",
            multiline=False,
            background_color=(0.04, 0.1, 0.15, 1),
            foreground_color=(0.3, 0.8, 1, 1),
            cursor_color=(0.2, 1, 1, 1),
            font_name="RobotoMono",
            font_size=18,
            size_hint_y=None,
            height=45
        )
        self.input.bind(on_text_validate=self._on_enter)
        self.add_widget(self.input)

        # EVENT BUS BIND
        Clock.schedule_once(lambda dt: asyncio.create_task(self._subscribe()), 0.2)

    def _update_size(self):
        self.output.text_size = (self.output.width, None)

    async def _subscribe(self):
        await self.event_bus.subscribe("ui:output", self._handle_output)

    async def _handle_output(self, data):
        result = data.get("result", "")
        self.output.append(f"> {result}\n\n")

    def _on_enter(self, *_):
        text = self.input.text.strip()
        if not text:
            return

        self.output.append(f">> {text}\n")

        asyncio.create_task(self.event_bus.emit("input:user", {"text": text}))
        self.input.text = ""


class JarvisUIV3(App):
    def __init__(self, event_bus, **kwargs):
        super().__init__(**kwargs)
        self.event_bus = event_bus

    def build(self):
        return JarvisTerminal(self.event_bus)

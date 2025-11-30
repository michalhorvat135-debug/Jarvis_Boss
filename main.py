"""
JARVIS OS 1.0 - Mobile Command Center
Main Application File
Created: October 15, 2025
"""

from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivymd.uix.screenmanager import MDScreenManager
from kivymd.uix.button import MDRaisedButton, MDIconButton
from kivymd.uix.label import MDLabel
from kivymd.uix.textfield import MDTextField
from kivymd.uix.dialog import MDDialog
from kivymd.uix.list import MDList, OneLineAvatarIconListItem, IconLeftWidget
from kivymd.uix.card import MDCard
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.animation import Animation
from kivy.properties import StringProperty, BooleanProperty, NumericProperty
from kivy.metrics import dp
import threading
import json
import os

# Import custom modules
from api_client import JarvisAPIClient
from jarvis_brain import JarvisBrain

# Set window size for development (remove for production)
# Window.size = (360, 640)


class SplashScreen(MDScreen):
    """Animated splash screen with JARVIS logo"""
    
    def on_enter(self):
        # Animate logo and transition to main screen
        Clock.schedule_once(self.go_to_main, 3)
    
    def go_to_main(self, dt):
        self.manager.transition.direction = 'left'
        self.manager.current = 'main'


class MainScreen(MDScreen):
    """Main dashboard with system status and quick actions"""
    
    system_status = StringProperty("ONLINE")
    ai_model = StringProperty("GPT-5")
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.app = None
    
    def on_enter(self):
        self.app = MDApp.get_running_app()
        self.update_status()
    
    def update_status(self):
        """Update system status display"""
        if self.app.api_client.is_connected():
            self.system_status = "ONLINE"
        else:
            self.system_status = "OFFLINE"
    
    def navigate_to(self, screen_name):
        """Navigate to different screen"""
        self.manager.transition.direction = 'left'
        self.manager.current = screen_name


class ChatScreen(MDScreen):
    """AI Chat interface with GPT-5"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.app = None
        self.chat_history = []
    
    def on_enter(self):
        self.app = MDApp.get_running_app()
    
    def send_message(self):
        """Send message to GPT-5 and get response"""
        text_input = self.ids.message_input
        message = text_input.text.strip()
        
        if not message:
            return
        
        # Add user message to chat
        self.add_message(message, is_user=True)
        text_input.text = ""
        
        # Show typing indicator
        self.show_typing_indicator()
        
        # Get AI response in background thread
        threading.Thread(target=self._get_ai_response, args=(message,)).start()
    
    def _get_ai_response(self, message):
        """Get response from GPT-5 API"""
        try:
            response = self.app.api_client.chat(message)
            Clock.schedule_once(lambda dt: self.add_ai_response(response), 0)
        except Exception as e:
            error_msg = f"Error: {str(e)}"
            Clock.schedule_once(lambda dt: self.add_ai_response(error_msg), 0)
    
    def add_message(self, text, is_user=True):
        """Add message to chat display"""
        chat_list = self.ids.chat_list
        
        # Create message card
        card = MDCard(
            size_hint_y=None,
            height=dp(80),
            padding=dp(10),
            md_bg_color=self.app.theme_cls.primary_color if is_user else (0.1, 0.1, 0.1, 1)
        )
        
        label = MDLabel(
            text=text,
            size_hint_y=None,
            height=dp(60)
        )
        
        card.add_widget(label)
        chat_list.add_widget(card)
        
        # Scroll to bottom
        self.ids.chat_scroll.scroll_y = 0
    
    def add_ai_response(self, response):
        """Add AI response to chat"""
        self.hide_typing_indicator()
        self.add_message(response, is_user=False)
        
        # Speak response if TTS enabled
        if self.app.settings.get('tts_enabled', True):
            self.app.speak(response)
    
    def show_typing_indicator(self):
        """Show typing animation"""
        # Implementation here
        pass
    
    def hide_typing_indicator(self):
        """Hide typing animation"""
        pass
    
    def start_voice_input(self):
        """Start voice recording"""
        self.app.start_voice_recognition()


class VillaScreen(MDScreen):
    """Villa M control interface with B1-B10 floors"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.app = None
        self.jarvis_brain = JarvisBrain()
    
    def on_enter(self):
        self.app = MDApp.get_running_app()
        self.load_floors()
    
    def load_floors(self):
        """Load and display all Villa M floors"""
        floor_list = self.ids.floor_list
        floor_list.clear_widgets()
        
        for floor_id, floor in self.jarvis_brain.floors.items():
            # Create floor item with color based on difficulty
            item = OneLineAvatarIconListItem(
                text=f"{floor.name} ({floor.difficulty})",
                on_release=lambda x, f=floor: self.show_floor_details(f)
            )
            
            # Add floor icon
            icon = IconLeftWidget(icon="castle")
            item.add_widget(icon)
            
            floor_list.add_widget(item)
    
    def show_floor_details(self, floor):
        """Show detailed floor information"""
        dialog = MDDialog(
            title=floor.name,
            text=f"Difficulty: {floor.difficulty}\n"
                 f"Type: {floor.mission_type}\n\n"
                 f"{floor.description}",
            buttons=[
                MDRaisedButton(
                    text="BUILD",
                    on_release=lambda x: self.build_floor(floor)
                ),
                MDRaisedButton(
                    text="CLOSE",
                    on_release=lambda x: dialog.dismiss()
                )
            ]
        )
        dialog.open()
    
    def build_floor(self, floor):
        """Request to build a floor"""
        result = self.jarvis_brain.request_build(floor.id)
        self.show_snackbar(result)


class SettingsScreen(MDScreen):
    """Settings and configuration"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.app = None
    
    def on_enter(self):
        self.app = MDApp.get_running_app()
        self.load_settings()
    
    def load_settings(self):
        """Load current settings"""
        settings = self.app.settings
        
        # Update UI with current settings
        self.ids.openai_key.text = settings.get('openai_key', '')
        self.ids.elevenlabs_key.text = settings.get('elevenlabs_key', '')
        self.ids.voice_id.text = settings.get('voice_id', '')
        self.ids.backend_url.text = settings.get('backend_url', 'http://localhost:8000')
    
    def save_settings(self):
        """Save settings to file"""
        settings = {
            'openai_key': self.ids.openai_key.text,
            'elevenlabs_key': self.ids.elevenlabs_key.text,
            'voice_id': self.ids.voice_id.text,
            'backend_url': self.ids.backend_url.text,
            'tts_enabled': self.ids.tts_switch.active,
            'voice_enabled': self.ids.voice_switch.active
        }
        
        self.app.save_settings(settings)
        self.show_snackbar("Settings saved successfully!")
    
    def show_snackbar(self, message):
        """Show snackbar notification"""
        # Implementation in app class
        self.app.show_snackbar(message)


class JarvisApp(MDApp):
    """Main JARVIS application"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.settings = {}
        self.api_client = None
        self.jarvis_brain = None
    
    def build(self):
        """Build the application"""
        # Set Iron Man theme colors
        self.theme_cls.primary_palette = "Cyan"
        self.theme_cls.primary_hue = "400"
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.accent_palette = "Blue"
        
        # Load settings
        self.load_settings()
        
        # Initialize API client
        self.api_client = JarvisAPIClient(
            openai_key=self.settings.get('openai_key', ''),
            elevenlabs_key=self.settings.get('elevenlabs_key', ''),
            voice_id=self.settings.get('voice_id', '')
        )
        
        # Initialize Jarvis Brain
        self.jarvis_brain = JarvisBrain()
        
        # Create screen manager
        sm = MDScreenManager()
        sm.add_widget(SplashScreen(name='splash'))
        sm.add_widget(MainScreen(name='main'))
        sm.add_widget(ChatScreen(name='chat'))
        sm.add_widget(VillaScreen(name='villa'))
        sm.add_widget(SettingsScreen(name='settings'))
        
        return sm
    
    def load_settings(self):
        """Load settings from file"""
        settings_file = 'jarvis_settings.json'
        
        # Default settings with your API keys
        default_settings = {
            'openai_key': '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',
            'elevenlabs_key': 'd5d3056f38b73e2c581734b1ca02ad53629e27f6068e689dfe86e7a388f2b',
            'voice_id': 'GzE4TcXfh9rYCU9gVgPp',
            'backend_url': 'http://localhost:8000',
            'tts_enabled': True,
            'voice_enabled': True
        }
        
        try:
            if os.path.exists(settings_file):
                with open(settings_file, 'r') as f:
                    self.settings = json.load(f)
            else:
                self.settings = default_settings
                self.save_settings(self.settings)
        except Exception as e:
            print(f"Error loading settings: {e}")
            self.settings = default_settings
    
    def save_settings(self, settings):
        """Save settings to file"""
        self.settings = settings
        settings_file = 'jarvis_settings.json'
        
        try:
            with open(settings_file, 'w') as f:
                json.dump(settings, f, indent=4)
        except Exception as e:
            print(f"Error saving settings: {e}")
    
    def start_voice_recognition(self):
        """Start Android voice recognition"""
        # Will be implemented with Android API
        try:
            from android.permissions import request_permissions, Permission
            from jnius import autoclass
            
            # Request microphone permission
            request_permissions([Permission.RECORD_AUDIO])
            
            # Start Android SpeechRecognizer
            # Implementation here
            pass
        except ImportError:
            print("Voice recognition only available on Android")
    
    def speak(self, text):
        """Text-to-speech using ElevenLabs"""
        if not self.settings.get('tts_enabled', True):
            return
        
        threading.Thread(target=self._speak_thread, args=(text,)).start()
    
    def _speak_thread(self, text):
        """Speak text in background thread"""
        try:
            self.api_client.speak(text)
        except Exception as e:
            print(f"TTS Error: {e}")
    
    def show_snackbar(self, message):
        """Show snackbar notification"""
        from kivymd.uix.snackbar import Snackbar
        Snackbar(text=message).open()
    
    def on_pause(self):
        """Handle app pause"""
        return True
    
    def on_resume(self):
        """Handle app resume"""
        pass


if __name__ == '__main__':
    JarvisApp().run()
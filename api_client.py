"""
JARVIS API Client
Handles GPT-5 and ElevenLabs integration
"""

import requests
import json
from io import BytesIO
import base64


class JarvisAPIClient:
    """API client for GPT-5 and ElevenLabs"""
    
    def __init__(self, openai_key, elevenlabs_key, voice_id):
        self.openai_key = openai_key
        self.elevenlabs_key = elevenlabs_key
        self.voice_id = voice_id
        self.conversation_history = []
        
        # API endpoints
        self.openai_url = "https://api.openai.com/v1/chat/completions"
        self.elevenlabs_url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"
    
    def chat(self, message, model="gpt-5"):
        """Send message to GPT-5 and get response"""
        
        # Add user message to history
        self.conversation_history.append({
            "role": "user",
            "content": message
        })
        
        # Prepare request
        headers = {
            "Authorization": f"Bearer {self.openai_key}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": model,
            "messages": self.conversation_history,
            "max_tokens": 2000,
            "temperature": 0.7
        }
        
        try:
            # Send request to OpenAI
            response = requests.post(
                self.openai_url,
                headers=headers,
                json=payload,
                timeout=30
            )
            
            response.raise_for_status()
            data = response.json()
            
            # Extract assistant response
            assistant_message = data['choices'][0]['message']['content']
            
            # Add to history
            self.conversation_history.append({
                "role": "assistant",
                "content": assistant_message
            })
            
            return assistant_message
            
        except requests.exceptions.RequestException as e:
            return f"API Error: {str(e)}"
        except Exception as e:
            return f"Error: {str(e)}"
    
    def speak(self, text):
        """Convert text to speech using ElevenLabs"""
        
        headers = {
            "xi-api-key": self.elevenlabs_key,
            "Content-Type": "application/json"
        }
        
        payload = {
            "text": text,
            "model_id": "eleven_multilingual_v2",
            "voice_settings": {
                "stability": 0.5,
                "similarity_boost": 0.75
            }
        }
        
        try:
            response = requests.post(
                self.elevenlabs_url,
                headers=headers,
                json=payload,
                timeout=30
            )
            
            response.raise_for_status()
            
            # Play audio
            self._play_audio(response.content)
            
        except Exception as e:
            print(f"TTS Error: {str(e)}")
    
    def _play_audio(self, audio_data):
        """Play audio data"""
        try:
            from kivy.core.audio import SoundLoader
            from tempfile import NamedTemporaryFile
            
            # Save to temp file
            with NamedTemporaryFile(delete=False, suffix='.mp3') as f:
                f.write(audio_data)
                temp_path = f.name
            
            # Load and play
            sound = SoundLoader.load(temp_path)
            if sound:
                sound.play()
                
        except Exception as e:
            print(f"Audio playback error: {e}")
    
    def clear_history(self):
        """Clear conversation history"""
        self.conversation_history = []
    
    def is_connected(self):
        """Check if API is accessible"""
        try:
            # Simple connectivity check
            response = requests.get("https://api.openai.com", timeout=5)
            return True
        except:
            return False
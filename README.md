# JARVIS OS 1.0 - Mobile Command Center

Professional AI assistant app for Android with GPT-5 integration.

## Features

- 🤖 GPT-5 AI Chat
- 🎤 Voice Control (Android STT + ElevenLabs TTS)
- 🏰 Villa M System (B1-B10 floors)
- ⚙️ System Monitoring
- 🎨 Iron Man Futuristic UI
- 🔒 Security Features

## Installation

### Prerequisites

1. **Python 3.9+**
2. **Buildozer** (for Android builds)
3. **Android SDK & NDK**

### Setup
```bash
# Clone or extract project
cd jarvis_mobile

# Install dependencies
pip install -r requirements.txt

# For Android build
pip install buildozer
pip install cython

# Install Android SDK (if not present)
buildozer android debug
```

### Build APK
```bash
# Debug build
buildozer android debug

# Release build
buildozer android release

# Deploy to connected device
buildozer android debug deploy run
```

## Project Structure
```
jarvis_mobile/
├── main.py              # Main application
├── api_client.py        # GPT-5 & ElevenLabs API
├── jarvis_brain.py      # Villa M brain system
├── kv/
│   ├── main.kv         # Main UI
│   ├── chat.kv         # Chat screen
│   ├── villa.kv        # Villa M screen
│   └── settings.kv     # Settings screen
├── assets/
│   └── logo.png        # JARVIS logo
├── buildozer.spec      # Build configuration
└── README.md           # This file
```

## Configuration

### API Keys

Edit in Settings screen or `jarvis_settings.json`:
```json
{
    "openai_key": "sk-or-v1-...",
    "elevenlabs_key": "...",
    "voice_id": "GzE4TcXfh9rYCU9gVgPp",
    "backend_url": "http://localhost:8000"
}
```

### Backend Connection

- **Local:** Use PC IP address (e.g., `http://192.168.1.5:8000`)
- **Cloud:** Use Railway URL when deployed

## Usage

### Voice Commands

Tap microphone icon and speak naturally:
- "Hey JARVIS, what's the weather?"
- "Build Villa M floor B5"
- "Show me system status"

### Chat Interface

Type messages directly to GPT-5 for:
- General questions
- Code assistance
- Task automation
- Villa M control

### Villa M System

Navigate to Villa M screen to:
- View all 10 floors (B1-B10)
- Check difficulty levels
- Build floors (requires approval)
- Track mission progress

## Troubleshooting

### Build Errors
```bash
# Clean build
buildozer android clean

# Update SDK
buildozer android update

# Check logs
cat .buildozer/logs/...
```

### Permission Issues

Add to `buildozer.spec`:
```ini
android.permissions = INTERNET,RECORD_AUDIO,WRITE_EXTERNAL_STORAGE
```

### API Connection

- Check internet connection
- Verify API keys in Settings
- Test with `curl https://api.openai.com`

## Credits

- **AI Model:** GPT-5 (OpenAI)
- **Voice:** ElevenLabs
- **Framework:** KivyMD
- **Design:** Iron Man inspired

## License

Private use only - JARVIS OS 1.0

---

**Built with ❤️ for Villa M Universe**

**Created: October 15, 2025**
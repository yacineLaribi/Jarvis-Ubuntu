# 🤖 JARVIS - AI Assistant for Ubuntu

A voice-controlled AI assistant that understands natural language and executes commands on your Ubuntu PC. Uses **Gemini API** for complex queries and **keyword matching** for quick commands.

## ✨ Features

- 🎤 **Voice Input**: Speak naturally and JARVIS understands
- 🔊 **Voice Output**: JARVIS speaks responses while performing actions
- ⚡ **Quick Commands**: Keyword-based instant execution (no API delay)
- 🧠 **Gemini AI**: Complex queries sent to Google Gemini API
- 💻 **Low CPU**: All heavy processing happens in the cloud
- 📊 **Logging**: Full activity logs in `./tmp/jarvis.log`

## 🚀 Quick Start

### 1. Clone/Setup
```bash
# Make setup executable
chmod +x setup.sh

# Run setup (installs all dependencies)
./setup.sh
```

### 2. Get Gemini API Key
- Go to [aistudio.google.com](https://aistudio.google.com)
- Click "Create API Key"
- Copy your key

### 3. Set API Key
```bash
export GEMINI_API_KEY='your-api-key-here'
```

### 4. Run JARVIS
```bash
python3 jarvis.py
```

## 🎤 How It Works

1. **Listen**: JARVIS listens for your voice
2. **Understand**: 
   - If it's a simple command → Execute immediately
   - If it's complex → Send to Gemini API for understanding
3. **Execute**: Perform the action
4. **Respond**: Speak the response while doing the action

## 📝 Available Commands

### 🖥️ **App Launchers**
```
"open google"          → Opens Chrome with Google
"open chrome"          → Opens Chrome
"open firefox"         → Opens Firefox
"open vscode"          → Opens VS Code
"open terminal"        → Opens Terminal
"open code"            → Opens VS Code
"open files"           → Opens File Manager
"open file manager"    → Opens File Manager
"open calculator"      → Opens Calculator
"open settings"        → Opens System Settings
"open spotify"         → Opens Spotify
"open vlc"             → Opens VLC Media Player
"open blender"         → Opens Blender
```

### 🎵 **Media Control**
```
"play music"           → Starts music player
"play video"           → Opens video player
"pause"                → Pauses current playback
"stop"                 → Stops playback
"next"                 → Next track
"previous"             → Previous track
```

### 🌐 **Web Browsing**
```
"open youtube"         → Opens YouTube
"youtube"              → Opens YouTube
"google it [query]"    → Searches on Google
```

### ⏰ **System Information**
```
"time"                 → Tell current time
"what time is it"      → Tell current time
"date"                 → Tell today's date
"what's the date"      → Tell today's date
"battery"              → Battery percentage & status
"battery status"       → Battery info
"cpu usage"            → Current CPU usage
"memory usage"         → Current RAM usage
"disk space"           → Disk usage percentage
"system info"          → Full system stats (CPU, RAM, Disk)
```

### 🔒 **System Control**
```
"lock screen"          → Lock screen
"sleep"                → Put system to sleep
"shutdown"             → Shutdown in 10 seconds
"restart"              → Restart in 10 seconds
"screenshot"           → Take screenshot
```

### 🔊 **Volume & Brightness**
```
"mute"                 → Mute audio
"unmute"               → Unmute audio
"volume up"            → Increase volume
"volume down"          → Decrease volume
"brightness up"        → Increase brightness
"brightness down"      → Decrease brightness
```

### 🌐 **Network**
```
"wifi status"          → Check WiFi connection
"my ip"                → Get your IP address
```

### 📋 **Help**
```
"help"                 → Show available commands
"commands"             → Show available commands
"what can you do"      → Show available commands
```

## ⚙️ Configuration

Edit `jarvis.py` to customize:

```python
class Config:
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
    VOICE_SPEED = 150              # Words per minute
    VOICE_VOLUME = 0.9             # 0.0 to 1.0
    LISTEN_TIMEOUT = 10            # Seconds to listen
    DEBUG = True                    # Enable debug logging
```

## 🔧 Troubleshooting

### Microphone Not Working
```bash
# Test microphone
python3 -m speech_recognition

# Check audio devices
arecord -l
```

### API Key Error
```bash
# Make sure API key is set
echo $GEMINI_API_KEY

# If empty, set it:
export GEMINI_API_KEY='your-key-here'
```

### Audio Output Issues
```bash
# Check speaker
aplay -l

# Test TTS
python3 -c "import pyttsx3; p = pyttsx3.init(); p.say('test'); p.runAndWait()"
```

### Permission Errors
```bash
# For some commands, you might need sudo:
sudo usermod -a -G audio $USER
sudo usermod -a -G video $USER
# Log out and back in
```

## 📊 Logs

View JARVIS activity:
```bash
tail -f /tmp/jarvis.log
```

## 🛠️ Architecture

```
JARVIS System
├── VoiceEngine
│   ├── Speech Recognition (Google Cloud)
│   └── Text-to-Speech (pyttsx3)
├── CommandExecutor
│   └── 40+ Simple Commands (Keyword-based)
├── GeminiAI
│   └── Complex Queries Processing
└── Main Loop
    └── Listen → Understand → Execute → Respond
```

## 💡 Tips

1. **Speak clearly** - Better audio = better recognition
2. **Use natural language** - You can say "What's the time?" or "Tell me the time"
3. **Compound commands** - "Open VS Code and show me the system info"
4. **Check logs** - If something doesn't work, check `/tmp/jarvis.log`

## 🔐 Security

- **Local Processing**: All heavy computation in the cloud (Gemini API)
- **Logs**: Stored locally in `/tmp/jarvis.log`
- **API Key**: Store securely using environment variables (never in code)
- **Permissions**: Only uses necessary system permissions

## 📚 Future Enhancements

- [ ] Custom voice training
- [ ] Command scheduling
- [ ] Integration with smart home
- [ ] Multi-language support
- [ ] Local LLM fallback (Ollama)
- [ ] GUI dashboard
- [ ] Command history & learning

## 📄 License

Open source - Feel free to modify and extend!

---

**Questions?** Check the logs first: `tail -f /tmp/jarvis.log`

**Enjoy your AI assistant!** 🚀
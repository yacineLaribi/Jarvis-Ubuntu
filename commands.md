# 📝 JARVIS Commands Cheat Sheet

Print this out or keep it handy! Just speak any of these commands naturally.

---

## 🖥️ OPEN APPS
```
open google          open chrome          open firefox         open vscode
open terminal        open files           open calculator      open settings
open spotify         open vlc             open blender
```

## 🎵 MEDIA
```
play music           play video           pause                stop
next                 previous             mute                 unmute
volume up            volume down
```

## 🌐 WEB
```
open youtube         youtube              google it [search term]
```

## ⏰ TIME & DATE
```
time                 what time is it      date                 what's the date
```

## 🔋 SYSTEM INFO
```
battery              battery status       cpu usage            memory usage
disk space           system info          wifi status          my ip
```

## 🔒 SYSTEM CONTROL
```
lock screen          sleep                shutdown             restart
screenshot           
```

## 💡 BRIGHTNESS & SOUND
```
brightness up        brightness down      volume up            volume down
mute                 unmute
```

## ❓ HELP
```
help                 commands             what can you do
```

---

## 💡 NATURAL LANGUAGE EXAMPLES

JARVIS understands many ways to say the same thing:

```
"What's the time?" = "Tell me the time" = "time" = "current time"
"Open Chrome" = "Launch Chrome" = "Start Chrome"
"Next track" = "Skip this song" = "next"
"Battery status" = "How's my battery?" = "Battery"
"Turn off the lights" → Gemini will understand and help
"Tell me a joke" → Gemini will tell a joke
"What's 2+2?" → Gemini will answer
```

---

## ⚡ QUICK TIPS

1. **Speak clearly** - Better audio = better recognition
2. **Use natural language** - Don't have to be robotic
3. **Complex stuff** - Gemini will handle it (jokes, math, questions)
4. **Simple stuff** - Instant (no API delay)
5. **Say "exit"** - To quit JARVIS

---

## 🎯 COMMON SCENARIOS

**Morning Routine:**
```
"Good morning"                    → Gemini greets you
"What time is it?"                → Time
"What's the weather?"             → Gemini tells weather
"Open Chrome"                     → Opens browser
```

**Work Session:**
```
"Open VS Code"                    → Opens editor
"Screenshot"                      → Takes screenshot
"What's my system status?"        → Shows CPU, RAM, Disk
```

**Entertainment:**
```
"Open YouTube"                    → Opens YouTube
"Play music"                      → Starts music player
"Next"                            → Next track
```

**System Maintenance:**
```
"Battery status"                  → Battery info
"Disk space"                      → Disk usage
"CPU usage"                       → CPU percentage
"System info"                     → All stats
```

**Before Bed:**
```
"Lock screen"                     → Locks computer
"Sleep"                           → System sleeps
```

---

## 🔄 COMMAND FLOW

```
You speak: "Open VS Code"
    ↓
JARVIS recognizes: "open vscode"
    ↓
Matches simple command (instant, no API)
    ↓
Executes: subprocess.Popen(['code'])
    ↓
Speaks: "Opening VS Code"
```

```
You speak: "Tell me a funny joke"
    ↓
JARVIS recognizes but no simple command
    ↓
Sends to Gemini API
    ↓
Gemini responds with joke
    ↓
JARVIS speaks the joke
```

---

## 🎤 VOICE TIPS

**Good Recognition:**
- Speak clearly and at normal speed
- No background noise
- Face the microphone
- Proper English pronunciation

**Better Results:**
- "Open Google" (not "Open G-o-o-g-l-e")
- "Show me the time" (not "Time please show me")
- Complete sentences work better
- Natural pauses between commands

---

## 📊 COMMAND CATEGORIES (30+ TOTAL)

| Category | Count | Examples |
|----------|-------|----------|
| App Launchers | 13 | Chrome, Firefox, VS Code, Terminal |
| Media Control | 6 | Play, pause, next, volume |
| Web Browsing | 3 | YouTube, Google search |
| System Info | 8 | Time, battery, CPU, memory |
| System Control | 5 | Lock, sleep, shutdown, restart |
| Audio/Brightness | 6 | Volume, brightness |
| Network | 2 | WiFi, IP |
| Help | 1 | Commands help |

---

## 🚀 POWER COMMANDS (Using Gemini)

These aren't simple commands, so JARVIS uses AI:

```
"Tell me about quantum computing"
"How do I fix a memory leak in Python?"
"What's a good restaurant near me?"
"Explain machine learning"
"Write a haiku about AI"
"What's the meaning of life?"
"Tell me a dad joke"
"Help me write an email"
```

---

## 🔗 USEFUL SHORTCUTS

Add these to your workflow:

```bash
# Quick launch JARVIS
alias jarvis="python3 /path/to/jarvis.py"

# Check logs
alias jarvis-log="tail -f /tmp/jarvis.log"

# Update JARVIS
alias jarvis-update="cd /path/to && git pull"
```

Then just type `jarvis` in terminal!

---

**Enjoy JARVIS!** 🤖✨
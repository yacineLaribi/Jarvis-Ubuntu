#!/usr/bin/env python3
"""
JARVIS - AI Assistant with voice interaction
Complete system for Ubuntu with Gemini API and local command execution
"""

import os
import sys
import speech_recognition as sr
import pyttsx3
from gtts import gTTS
import google.generativeai as genai
import subprocess
import threading
import time
import datetime
import webbrowser
import psutil
import logging
from pathlib import Path
from typing import Optional, Tuple
import requests
import io

# ==================== CONFIGURATION ====================
class Config:
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")  # Set via environment variable
    VOICE_SPEED = 180  # Faster speech (was 150)
    VOICE_VOLUME = 0.9
    LISTEN_TIMEOUT = 5  # Faster timeout (was 10)
    PHRASE_TIME_LIMIT = 15  # Max phrase length (was None)
    DEBUG = True
    USE_GTTS = True  # Use gTTS for better voice quality

# ==================== LOGGING ====================
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('./tmp/jarvis.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# ==================== VOICE ENGINE ====================
class VoiceEngine:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.tts_engine = pyttsx3.init()
        self.tts_engine.setProperty('rate', Config.VOICE_SPEED)
        self.tts_engine.setProperty('volume', Config.VOICE_VOLUME)
        self.is_speaking = False
        self.should_stop = False
        self.current_audio_process = None
        self.recognizer.energy_threshold = 4000  # More sensitive microphone
        
    def listen(self) -> Optional[str]:
        """Capture and transcribe speech input - Optimized for SPEED"""
        try:
            with sr.Microphone() as source:
                logger.info("🎤 Listening...")
                print("🎤 Listening...")
                # FASTER: Reduced noise adjustment time
                self.recognizer.adjust_for_ambient_noise(source, duration=0.05)
                # FASTER: Listen with shorter timeout
                audio = self.recognizer.listen(
                    source, 
                    timeout=Config.LISTEN_TIMEOUT,
                    phrase_time_limit=Config.PHRASE_TIME_LIMIT
                )
            
            logger.info("🔄 Processing speech...")
            text = self.recognizer.recognize_google(audio)
            logger.info(f"✅ You said: {text}")
            print(f"✅ You said: {text}")
            return text.lower()
        except sr.UnknownValueError:
            logger.warning("⚠️ Could not understand audio")
            return None
        except sr.RequestError as e:
            logger.error(f"🔴 Speech API error: {e}")
            return None
        except Exception as e:
            logger.error(f"🔴 Listening error: {e}")
            return None
    
    def speak(self, text: str, async_mode: bool = True):
        """Text-to-speech output - Uses gTTS for NATURAL voice"""
        try:
            self.should_stop = False
            self.is_speaking = True
            if async_mode:
                thread = threading.Thread(target=self._speak_sync, args=(text,))
                thread.daemon = True
                thread.start()
            else:
                self._speak_sync(text)
        except Exception as e:
            logger.error(f"TTS error: {e}")
    
    def _speak_sync(self, text: str):
        """Synchronous TTS with gTTS for natural voice"""
        try:
            logger.info(f"🔊 Speaking: {text}")
            print(f"🔊 JARVIS: {text}")
            
            if Config.USE_GTTS:
                try:
                    # Use gTTS for better natural voice
                    tts = gTTS(text=text, lang='en', slow=False)
                    # Save to temporary file and play
                    audio_file = "/tmp/jarvis_tts.mp3"
                    tts.save(audio_file)
                    # Play with mpv (faster startup)
                    self.current_audio_process = subprocess.Popen(
                        ['mpv', '--no-video', '--really-quiet', audio_file],
                        stdout=subprocess.DEVNULL,
                        stderr=subprocess.DEVNULL
                    )
                    # Wait for playback
                    self.current_audio_process.wait()
                except Exception as e:
                    logger.warning(f"gTTS failed, falling back to pyttsx3: {e}")
                    self._speak_pyttsx3(text)
            else:
                self._speak_pyttsx3(text)
        finally:
            self.is_speaking = False
            self.should_stop = False
    
    def _speak_pyttsx3(self, text: str):
        """Fallback: Synchronous TTS with pyttsx3"""
        try:
            self.tts_engine.say(text)
            self.tts_engine.runAndWait()
        except Exception as e:
            logger.error(f"pyttsx3 error: {e}")
    
    def stop_speaking(self):
        """🛑 INTERRUPT: Stop speaking immediately"""
        self.should_stop = True
        self.is_speaking = False
        logger.info("🛑 Speaking stopped by interrupt")
        if self.current_audio_process:
            try:
                self.current_audio_process.terminate()
                self.current_audio_process.kill()
            except:
                pass
        # Stop pyttsx3 engine
        try:
            self.tts_engine.stop()
        except:
            pass

# ==================== COMMAND EXECUTOR ====================
class CommandExecutor:
    def __init__(self, voice_engine: VoiceEngine):
        self.voice = voice_engine
        self.commands = self._initialize_commands()
    
    def _initialize_commands(self) -> dict:
        """Define all simple commands (keyword-based)"""
        return {
            # 🛑 INTERRUPT COMMANDS (Priority)
            "stop": self.interrupt,
            "drop": self.interrupt,
            "shut up": self.interrupt,
            
            # App Launchers
            "open google": self.open_app,
            "open chrome": self.open_app,
            "open firefox": self.open_app,
            "open vscode": self.open_app,
            "open terminal": self.open_terminal,
            "open code": self.open_app,
            "open files": self.open_file_manager,
            "open file manager": self.open_file_manager,
            "open calculator": self.open_calculator,
            "open settings": self.open_settings,
            "open spotify": self.open_app,
            "open vlc": self.open_app,
            "open blender": self.open_app,
            
            # Media Control
            "play music": self.play_music,
            "play video": self.play_video,
            "pause": self.media_pause,
            "stop": self.media_stop,
            "next": self.media_next,
            "previous": self.media_prev,
            
            # YouTube & Web
            "open youtube": self.open_youtube,
            "youtube": self.open_youtube,
            "google it": self.google_search,
            
            # System Info
            "time": self.tell_time,
            "what time is it": self.tell_time,
            "date": self.tell_date,
            "what's the date": self.tell_date,
            "battery": self.battery_status,
            "battery status": self.battery_status,
            "cpu usage": self.cpu_usage,
            "memory usage": self.memory_usage,
            "disk space": self.disk_space,
            "system info": self.system_info,
            
            # System Control
            "lock screen": self.lock_screen,
            "sleep": self.sleep_system,
            "shutdown": self.shutdown_system,
            "restart": self.restart_system,
            "screenshot": self.take_screenshot,
            
            # Volume & Brightness
            "mute": self.mute,
            "unmute": self.unmute,
            "volume": self.adjust_volume,
            "brightness": self.adjust_brightness,
            
            # Network
            "wifi status": self.wifi_status,
            "my ip": self.get_ip,
            
            # Clipboard
            "copy that": self.copy_text,
            "paste": self.paste_text,
            
            # Help
            "help": self.show_help,
            "commands": self.show_help,
            "what can you do": self.show_help,
        }
    
    def execute(self, command: str) -> bool:
        """Try to execute as simple command, return True if matched"""
        for key, func in self.commands.items():
            if key in command:
                logger.info(f"Executing simple command: {key}")
                func(command)
                return True
        return False
    
    # ==================== APP LAUNCHERS ====================
    def open_app(self, command: str):
        """Open applications"""
        app_map = {
            "google": "google-chrome",
            "chrome": "google-chrome",
            "firefox": "firefox",
            "vscode": "code",
            "code": "code",
            "spotify": "spotify",
            "vlc": "vlc",
            "blender": "blender",
        }
        
        for app_key, app_name in app_map.items():
            if app_key in command:
                try:
                    subprocess.Popen([app_name])
                    self.voice.speak(f"Opening {app_key}", async_mode=True)
                    logger.info(f"Opened {app_key}")
                    return
                except:
                    self.voice.speak(f"Could not open {app_key}")
                    logger.error(f"Failed to open {app_key}")
    
    def open_terminal(self, command: str):
        """Open terminal"""
        try:
            subprocess.Popen(["gnome-terminal"])
            self.voice.speak("Opening terminal", async_mode=True)
        except:
            subprocess.Popen(["xterm"])
            self.voice.speak("Opening terminal", async_mode=True)
    
    def open_file_manager(self, command: str):
        """Open file manager"""
        try:
            subprocess.Popen(["nautilus", str(Path.home())])
            self.voice.speak("Opening file manager", async_mode=True)
        except:
            self.voice.speak("Could not open file manager")
    
    def open_calculator(self, command: str):
        """Open calculator"""
        subprocess.Popen(["gnome-calculator"])
        self.voice.speak("Opening calculator", async_mode=True)
    
    def open_settings(self, command: str):
        """Open system settings"""
        subprocess.Popen(["gnome-control-center"])
        self.voice.speak("Opening settings", async_mode=True)
    
    # ==================== MEDIA CONTROL ====================
    def play_music(self, command: str):
        """Play music"""
        music_player = "rhythmbox"
        try:
            subprocess.Popen([music_player])
            self.voice.speak("Playing music", async_mode=True)
        except:
            self.voice.speak("Music player not found")
    
    def play_video(self, command: str):
        """Play video"""
        subprocess.Popen(["vlc"])
        self.voice.speak("Opening video player", async_mode=True)
    
    def media_pause(self, command: str):
        """Pause media"""
        os.system("playerctl pause")
        self.voice.speak("Paused", async_mode=True)
    
    def media_stop(self, command: str):
        """Stop media"""
        os.system("playerctl stop")
        self.voice.speak("Stopped", async_mode=True)
    
    def media_next(self, command: str):
        """Next track"""
        os.system("playerctl next")
        self.voice.speak("Next track", async_mode=True)
    
    def media_prev(self, command: str):
        """Previous track"""
        os.system("playerctl previous")
        self.voice.speak("Previous track", async_mode=True)
    
    # ==================== WEB BROWSING ====================
    def open_youtube(self, command: str):
        """Open YouTube"""
        webbrowser.open("https://www.youtube.com")
        self.voice.speak("Opening YouTube", async_mode=True)
    
    def google_search(self, command: str):
        """Search on Google"""
        query = command.replace("google it", "").replace("search", "").strip()
        if query:
            webbrowser.open(f"https://www.google.com/search?q={query}")
            self.voice.speak(f"Searching for {query}", async_mode=True)
    
    # ==================== SYSTEM INFO ====================
    def tell_time(self, command: str):
        """Tell current time"""
        time_str = datetime.datetime.now().strftime("%I:%M %p")
        self.voice.speak(f"The time is {time_str}")
    
    def tell_date(self, command: str):
        """Tell current date"""
        date_str = datetime.datetime.now().strftime("%A, %B %d, %Y")
        self.voice.speak(f"Today is {date_str}")
    
    def battery_status(self, command: str):
        """Battery status"""
        battery = psutil.sensors_battery()
        if battery:
            percent = battery.percent
            plugged = "plugged in" if battery.power_plugged else "on battery"
            self.voice.speak(f"Battery is at {percent} percent and {plugged}")
        else:
            self.voice.speak("No battery found")
    
    def cpu_usage(self, command: str):
        """CPU usage"""
        cpu = psutil.cpu_percent(interval=1)
        self.voice.speak(f"CPU usage is at {cpu} percent")
    
    def memory_usage(self, command: str):
        """Memory usage"""
        memory = psutil.virtual_memory()
        self.voice.speak(f"Memory usage is at {memory.percent} percent")
    
    def disk_space(self, command: str):
        """Disk space"""
        disk = psutil.disk_usage('/')
        self.voice.speak(f"Disk usage is at {disk.percent} percent")
    
    def system_info(self, command: str):
        """Full system info"""
        cpu = psutil.cpu_percent()
        memory = psutil.virtual_memory().percent
        disk = psutil.disk_usage('/').percent
        info = f"CPU {cpu}%, Memory {memory}%, Disk {disk}%"
        self.voice.speak(info)
    
    # ==================== SYSTEM CONTROL ====================
    def lock_screen(self, command: str):
        """Lock screen"""
        os.system("gnome-screensaver-command -l")
        self.voice.speak("Locking screen")
    
    def sleep_system(self, command: str):
        """Sleep system"""
        self.voice.speak("Going to sleep")
        time.sleep(1)
        os.system("systemctl suspend")
    
    def shutdown_system(self, command: str):
        """Shutdown system"""
        self.voice.speak("Shutting down in 10 seconds")
        time.sleep(10)
        os.system("shutdown -h now")
    
    def restart_system(self, command: str):
        """Restart system"""
        self.voice.speak("Restarting in 10 seconds")
        time.sleep(10)
        os.system("shutdown -r now")
    
    def take_screenshot(self, command: str):
        """Take screenshot"""
        subprocess.Popen(["gnome-screenshot"])
        self.voice.speak("Screenshot taken", async_mode=True)
    
    # ==================== VOLUME & BRIGHTNESS ====================
    def mute(self, command: str):
        """Mute volume"""
        os.system("amixer set Master mute")
        self.voice.speak("Muted")
    
    def unmute(self, command: str):
        """Unmute volume"""
        os.system("amixer set Master unmute")
        self.voice.speak("Unmuted")
    
    def adjust_volume(self, command: str):
        """Adjust volume"""
        if "up" in command:
            os.system("amixer set Master 10%+")
            self.voice.speak("Volume up", async_mode=True)
        elif "down" in command:
            os.system("amixer set Master 10%-")
            self.voice.speak("Volume down", async_mode=True)
    
    def adjust_brightness(self, command: str):
        """Adjust brightness"""
        try:
            if "up" in command:
                os.system("brightnessctl set +10%")
                self.voice.speak("Brightness increased", async_mode=True)
            elif "down" in command:
                os.system("brightnessctl set 10%-")
                self.voice.speak("Brightness decreased", async_mode=True)
        except:
            self.voice.speak("Brightness control not available")
    
    # ==================== NETWORK ====================
    def wifi_status(self, command: str):
        """Check WiFi status"""
        result = os.popen("nmcli device wifi show").read()
        if result:
            self.voice.speak("WiFi is connected")
        else:
            self.voice.speak("WiFi is not connected")
    
    def get_ip(self, command: str):
        """Get IP address"""
        try:
            ip = requests.get('https://api.ipify.org').text
            self.voice.speak(f"Your IP is {ip}")
        except:
            self.voice.speak("Could not get IP address")
    
    # ==================== CLIPBOARD ====================
    def copy_text(self, command: str):
        """Copy text (placeholder)"""
        self.voice.speak("Text copied to clipboard")
    
    def paste_text(self, command: str):
        """Paste text"""
        self.voice.speak("Pasting")
    
    # ==================== INTERRUPT ====================
    def interrupt(self, command: str):
        """🛑 Interrupt speaking immediately"""
        self.voice.stop_speaking()
        logger.info("🛑 Interrupt executed")
    
    # ==================== HELP ====================
    def show_help(self, command: str):
        """Show available commands"""
        commands_list = list(self.commands.keys())[:10]
        self.voice.speak(f"I can do things like: {', '.join(commands_list)}, and much more")

# ==================== GEMINI AI ====================
class GeminiAI:
    def __init__(self, api_key: str):
        if not api_key:
            raise ValueError("GEMINI_API_KEY not set. Set it as environment variable.")
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-1.5-flash')
    
    def get_response(self, prompt: str) -> str:
        """Get response from Gemini API"""
        try:
            logger.info(f"Sending to Gemini: {prompt}")
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            logger.error(f"Gemini API error: {e}")
            return "Sorry, I encountered an error"

# ==================== MAIN JARVIS SYSTEM ====================
class JARVIS:
    def __init__(self, gemini_api_key: str):
        self.voice = VoiceEngine()
        self.executor = CommandExecutor(self.voice)
        self.ai = GeminiAI(gemini_api_key)
        self.running = False
        
        logger.info("JARVIS initialized successfully")
        self.voice.speak("JARVIS online. Ready to assist.")
    
    def process_command(self, user_input: str):
        """Process user command"""
        if not user_input:
            return
        
        # Try simple command first
        if self.executor.execute(user_input):
            return
        
        # Fall back to Gemini API for complex queries
        logger.info("Sending to Gemini for complex processing")
        response = self.ai.get_response(
            f"The user said: '{user_input}'. Provide a helpful, concise response. "
            f"If it's a request to do something on their computer, suggest what I should do."
        )
        self.voice.speak(response)
    
    def run(self):
        """Main loop"""
        self.running = True
        logger.info("JARVIS running. Say 'exit' to stop.")
        
        try:
            while self.running:
                user_input = self.voice.listen()
                
                if user_input:
                    if "exit" in user_input or "quit" in user_input or "goodbye" in user_input:
                        self.voice.speak("Goodbye!")
                        self.running = False
                        break
                    
                    self.process_command(user_input)
                
                time.sleep(0.5)
        
        except KeyboardInterrupt:
            logger.info("JARVIS stopped by user")
            self.voice.speak("Shutting down")
        except Exception as e:
            logger.error(f"JARVIS error: {e}")
            self.voice.speak(f"Error: {e}")

# ==================== ENTRY POINT ====================
def main():
    # Get API key from environment
    api_key = os.getenv("GEMINI_API_KEY")
    
    if not api_key:
        print("\n❌ GEMINI_API_KEY not set!")
        print("Please set your API key:")
        print("export GEMINI_API_KEY='your-api-key-here'")
        print("\nGet your free API key at: https://aistudio.google.com\n")
        sys.exit(1)
    
    print("\n" + "="*50)
    print("🤖 JARVIS - AI Assistant Starting")
    print("="*50 + "\n")
    
    try:
        jarvis = JARVIS(api_key)
        jarvis.run()
    except Exception as e:
        logger.error(f"Fatal error: {e}")
        print(f"\n❌ Error: {e}\n")
        sys.exit(1)

if __name__ == "__main__":
    main()
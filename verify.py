#!/usr/bin/env python3
"""
JARVIS Component Verification Script
Tests all dependencies and components before running JARVIS
"""

import os
import sys
import subprocess
import time

class Verifier:
    def __init__(self):
        self.results = []
        self.passed = 0
        self.failed = 0
    
    def test(self, name: str, func):
        """Run a test and log results"""
        print(f"\n🔍 Testing: {name}...")
        try:
            result = func()
            if result:
                print(f"✅ {name}: PASSED")
                self.results.append((name, True, None))
                self.passed += 1
            else:
                print(f"❌ {name}: FAILED")
                self.results.append((name, False, "Check output above"))
                self.failed += 1
        except Exception as e:
            print(f"❌ {name}: ERROR - {str(e)[:100]}")
            self.results.append((name, False, str(e)))
            self.failed += 1
    
    def report(self):
        """Print summary report"""
        print("\n" + "="*50)
        print("📊 VERIFICATION REPORT")
        print("="*50)
        
        for name, passed, error in self.results:
            status = "✅" if passed else "❌"
            print(f"{status} {name}")
            if error:
                print(f"   → {error}")
        
        print("\n" + "="*50)
        print(f"Results: {self.passed} passed, {self.failed} failed")
        print("="*50 + "\n")
        
        if self.failed == 0:
            print("🎉 All checks passed! Ready to run JARVIS!\n")
            return True
        else:
            print("⚠️  Some checks failed. See recommendations above.\n")
            return False

# ==================== TESTS ====================

def test_python_version():
    """Check Python version >= 3.8"""
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"   Python {version.major}.{version.minor}.{version.micro} ✓")
        return True
    return False

def test_speech_recognition():
    """Check speech_recognition library"""
    try:
        import speech_recognition as sr
        print(f"   speech_recognition {sr.__version__} ✓")
        return True
    except ImportError:
        print("   speech_recognition not installed")
        print("   → Run: pip3 install -r requirements.txt")
        return False

def test_pyttsx3():
    """Check pyttsx3 library"""
    try:
        import pyttsx3
        engine = pyttsx3.init()
        print(f"   pyttsx3 initialized ✓")
        return True
    except Exception as e:
        print(f"   pyttsx3 error: {e}")
        print("   → Run: pip3 install pyttsx3")
        return False

def test_gemini_api():
    """Check Gemini API"""
    try:
        import google.generativeai as genai
        print(f"   google-generativeai available ✓")
        
        # Check API key
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            print("   ❌ GEMINI_API_KEY environment variable not set")
            print("   → Run: export GEMINI_API_KEY='your-key'")
            return False
        
        print(f"   API key found: {api_key[:10]}... ✓")
        
        # Test API call
        print("   Testing API call...")
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-2.5-flash')
        response = model.generate_content("Say 'JARVIS is ready' in one sentence")
        print(f"   API response: {response.text[:50]}... ✓")
        return True
    except Exception as e:
        print(f"   Gemini API error: {e}")
        print("   → Check API key and internet connection")
        return False

def test_microphone():
    """Check microphone"""
    try:
        import speech_recognition as sr
        recognizer = sr.Recognizer()
        
        with sr.Microphone() as source:
            print("   🎤 Testing microphone (speak something)...")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            audio = recognizer.listen(source, timeout=5)
            print("   Audio captured ✓")
            
            try:
                text = recognizer.recognize_google(audio)
                print(f"   Recognized: '{text}' ✓")
                return True
            except sr.UnknownValueError:
                print("   Could not understand audio")
                print("   → Try speaking louder or more clearly")
                return False
    except Exception as e:
        print(f"   Microphone error: {e}")
        print("   → Check microphone device and permissions")
        print("   → Run: sudo usermod -a -G audio $USER")
        return False

def test_speaker():
    """Check speaker/audio output"""
    try:
        import pyttsx3
        engine = pyttsx3.init()
        print("   🔊 Testing speaker (should hear a beep)...")
        engine.say("JARVIS audio test")
        engine.runAndWait()
        print("   Speaker working ✓")
        return True
    except Exception as e:
        print(f"   Speaker error: {e}")
        print("   → Check speaker settings and volume")
        return False

def test_internet():
    """Check internet connectivity"""
    try:
        import requests
        response = requests.get('https://www.google.com', timeout=3)
        print("   Internet connection ✓")
        return True
    except Exception as e:
        print(f"   Internet error: {e}")
        print("   → Check your internet connection")
        return False

def test_system_commands():
    """Check system commands"""
    commands = ['gnome-terminal', 'google-chrome', 'nautilus', 'espeak']
    found = []
    missing = []
    
    for cmd in commands:
        try:
            result = subprocess.run(['which', cmd], capture_output=True, timeout=2)
            if result.returncode == 0:
                found.append(cmd)
            else:
                missing.append(cmd)
        except:
            missing.append(cmd)
    
    print(f"   Found: {', '.join(found) if found else 'none'}")
    if missing:
        print(f"   Missing: {', '.join(missing)}")
    return len(missing) == 0

def test_psutil():
    """Check psutil"""
    try:
        import psutil
        cpu = psutil.cpu_percent()
        memory = psutil.virtual_memory().percent
        print(f"   psutil available (CPU: {cpu}%, RAM: {memory}%) ✓")
        return True
    except Exception as e:
        print(f"   psutil error: {e}")
        return False

def test_permissions():
    """Check file permissions"""
    try:
        # Check if can write to /tmp
        test_file = "/tmp/jarvis_test_" + str(os.getpid())
        with open(test_file, 'w') as f:
            f.write("test")
        os.remove(test_file)
        print("   Write permissions ✓")
        return True
    except Exception as e:
        print(f"   Permission error: {e}")
        return False

# ==================== MAIN ====================

def main():
    print("\n" + "="*50)
    print("🤖 JARVIS Component Verification")
    print("="*50)
    
    verifier = Verifier()
    
    # Core Python
    verifier.test("Python Version", test_python_version)
    
    # Libraries
    verifier.test("speech_recognition", test_speech_recognition)
    verifier.test("pyttsx3", test_pyttsx3)
    verifier.test("psutil", test_psutil)
    verifier.test("Gemini API", test_gemini_api)
    
    # Hardware & Connectivity
    verifier.test("Internet Connection", test_internet)
    verifier.test("Microphone", test_microphone)
    verifier.test("Speaker", test_speaker)
    
    # System
    verifier.test("System Commands", test_system_commands)
    verifier.test("File Permissions", test_permissions)
    
    # Print report
    success = verifier.report()
    
    if success:
        print("🚀 Next: python3 jarvis.py")
    else:
        print("🔧 Fix the issues above and run verify.py again")
    
    return 0 if success else 1

if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\n\n❌ Verification cancelled by user\n")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}\n")
        sys.exit(1)
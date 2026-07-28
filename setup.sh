#!/bin/bash

# JARVIS Setup Script for Ubuntu
# This script installs all dependencies and configures JARVIS

echo "================================"
echo "🤖 JARVIS Setup"
echo "================================"
echo ""

# Check if running on Ubuntu/Debian
if ! command -v apt-get &> /dev/null; then
    echo "❌ This script requires Ubuntu/Debian"
    exit 1
fi

echo "📦 Updating package manager..."
sudo apt-get update

echo ""
echo "📦 Installing system dependencies..."

# Audio/Speech dependencies
sudo apt-get install -y \
    python3-dev \
    python3-pip \
    portaudio19-dev \
    pulseaudio \
    libpulse-dev \
    alsa-utils

# TTS dependencies
sudo apt-get install -y espeak

# Media control
sudo apt-get install -y playerctl

# System tools
sudo apt-get install -y \
    brightnessctl \
    gnome-screenshot \
    gnome-calculator \
    gnome-control-center \
    nautilus \
    network-manager

# Optional but recommended
sudo apt-get install -y \
    vlc \
    rhythmbox

echo ""
echo "📦 Installing Python dependencies..."
pip3 install --upgrade pip
pip3 install -r requirements.txt

echo ""
echo "✅ Installation complete!"
echo ""
echo "📋 NEXT STEPS:"
echo "1. Get your Gemini API key:"
echo "   - Visit: https://aistudio.google.com"
echo "   - Copy your API key"
echo ""
echo "2. Set your API key:"
echo "   export GEMINI_API_KEY='your-api-key-here'"
echo ""
echo "3. Test your microphone:"
echo "   python3 -m speech_recognition"
echo ""
echo "4. Run JARVIS:"
echo "   python3 jarvis.py"
echo ""
echo "5. (Optional) Make it executable:"
echo "   chmod +x jarvis.py"
echo "   ./jarvis.py"
echo ""
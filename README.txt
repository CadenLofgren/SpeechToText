Speech to Text Converter

A Python application that converts speech to text using the speech_recognition library.

Features:
- Record audio from microphone and convert to text
- Convert audio files to text
- Object-oriented design with inheritance
- Support for multiple audio input sources

Requirements:
- Python 3.7+
- speech_recognition library
- pyaudio library (for microphone input)

Installation:
1. Install required packages:
   pip install -r requirements.txt

2. Run the application:
   python speech_to_text.py

Usage:
The application provides an interactive menu where you can:
1. Record from microphone
2. Convert from audio file
3. List available microphones
4. Exit

Class Structure:
- BaseAudioInput: Abstract base class for audio input sources
- MicrophoneInput: Inherits from BaseAudioInput, handles microphone recording
- FileAudioInput: Inherits from BaseAudioInput, handles audio file input
- SpeechToTextConverter: Main class that orchestrates the conversion process

Supported Audio Formats:
- WAV files (uncompressed)
- AIFF files
- FLAC files

Note: For microphone input, you may need to install additional system dependencies:
- Windows: Usually works out of the box
- macOS: May require portaudio: brew install portaudio
- Linux: May require: sudo apt-get install portaudio19-dev python3-pyaudio
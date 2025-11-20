"""
Speech to Text Converter Application
Uses speech_recognition library to convert audio to text
Supports both microphone recording and audio file input
"""

import speech_recognition as sr
import os
from abc import ABC, abstractmethod
from typing import Optional


class BaseAudioInput(ABC):
    """Base class for audio input sources"""
    
    def __init__(self, recognizer: sr.Recognizer):
        """
        Initialize base audio input
        
        Args:
            recognizer: SpeechRecognizer instance
        """
        self.recognizer = recognizer
    
    @abstractmethod
    def get_audio(self) -> sr.AudioData:
        """
        Get audio data from the input source
        
        Returns:
            AudioData object containing the audio
        """
        pass
    
    def recognize_audio(self, audio: sr.AudioData, language: str = "en-US") -> Optional[str]:
        """
        Recognize speech from audio data
        
        Args:
            audio: AudioData object
            language: Language code (default: "en-US")
            
        Returns:
            Recognized text or None if recognition fails
        """
        try:
            text = self.recognizer.recognize_google(audio, language=language)
            return text
        except sr.UnknownValueError:
            return None
        except sr.RequestError as e:
            print(f"Error with speech recognition service: {e}")
            return None


class MicrophoneInput(BaseAudioInput):
    """Class for microphone audio input"""
    
    def __init__(self, recognizer: sr.Recognizer, device_index: Optional[int] = None):
        """
        Initialize microphone input
        
        Args:
            recognizer: SpeechRecognizer instance
            device_index: Optional microphone device index
        """
        super().__init__(recognizer)
        self.microphone = sr.Microphone(device_index=device_index)
        self._adjust_for_ambient_noise()
    
    def _adjust_for_ambient_noise(self):
        """Adjust recognizer for ambient noise"""
        print("Adjusting for ambient noise... Please wait.")
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
        print("Ambient noise adjustment complete.")
    
    def get_audio(self, timeout: Optional[float] = None, phrase_time_limit: Optional[float] = None) -> sr.AudioData:
        """
        Record audio from microphone
        
        Args:
            timeout: Maximum time to wait for speech (None = no limit)
            phrase_time_limit: Maximum time for phrase (None = no limit)
            
        Returns:
            AudioData object containing recorded audio
        """
        print("Listening... Speak now!")
        with self.microphone as source:
            try:
                audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
                return audio
            except sr.WaitTimeoutError:
                print("No speech detected within timeout period.")
                return None


class FileAudioInput(BaseAudioInput):
    """Class for audio file input"""
    
    def __init__(self, recognizer: sr.Recognizer, file_path: str):
        """
        Initialize file audio input
        
        Args:
            recognizer: SpeechRecognizer instance
            file_path: Path to audio file
        """
        super().__init__(recognizer)
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Audio file not found: {file_path}")
        self.file_path = file_path
    
    def get_audio(self) -> sr.AudioData:
        """
        Load audio from file
        
        Returns:
            AudioData object containing file audio
        """
        print(f"Loading audio from file: {self.file_path}")
        with sr.AudioFile(self.file_path) as source:
            audio = self.recognizer.record(source)
        return audio


class SpeechToTextConverter:
    """Main class for speech to text conversion"""
    
    def __init__(self, language: str = "en-US"):
        """
        Initialize speech to text converter
        
        Args:
            language: Language code for recognition (default: "en-US")
        """
        self.recognizer = sr.Recognizer()
        self.language = language
        self.audio_input: Optional[BaseAudioInput] = None
    
    def set_microphone_input(self, device_index: Optional[int] = None):
        """
        Set microphone as input source
        
        Args:
            device_index: Optional microphone device index
        """
        self.audio_input = MicrophoneInput(self.recognizer, device_index)
        print("Microphone input configured.")
    
    def set_file_input(self, file_path: str):
        """
        Set audio file as input source
        
        Args:
            file_path: Path to audio file
        """
        self.audio_input = FileAudioInput(self.recognizer, file_path)
        print("File input configured.")
    
    def convert_to_text(self, timeout: Optional[float] = None, phrase_time_limit: Optional[float] = None) -> Optional[str]:
        """
        Convert audio to text
        
        Args:
            timeout: Maximum time to wait for speech (for microphone only)
            phrase_time_limit: Maximum time for phrase (for microphone only)
            
        Returns:
            Recognized text or None if conversion fails
        """
        if self.audio_input is None:
            print("Error: No audio input source configured.")
            return None
        
        # Get audio from the configured input source
        if isinstance(self.audio_input, MicrophoneInput):
            audio = self.audio_input.get_audio(timeout=timeout, phrase_time_limit=phrase_time_limit)
        else:
            audio = self.audio_input.get_audio()
        
        if audio is None:
            return None
        
        # Recognize the audio
        print("Processing audio...")
        text = self.audio_input.recognize_audio(audio, language=self.language)
        
        return text
    
    def list_microphones(self):
        """List available microphone devices"""
        print("Available microphone devices:")
        for index, name in enumerate(sr.Microphone.list_microphone_names()):
            print(f"  {index}: {name}")


def main():
    """Main function to demonstrate the speech to text converter"""
    print("=" * 50)
    print("Speech to Text Converter")
    print("=" * 50)
    print()
    
    converter = SpeechToTextConverter(language="en-US")
    
    while True:
        print("\nOptions:")
        print("1. Record from microphone")
        print("2. Convert from audio file")
        print("3. List available microphones")
        print("4. Exit")
        
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == "1":
            converter.set_microphone_input()
            text = converter.convert_to_text(timeout=5, phrase_time_limit=10)
            if text:
                print(f"\nRecognized text: {text}")
            else:
                print("\nCould not recognize speech. Please try again.")
        
        elif choice == "2":
            file_path = input("Enter the path to the audio file: ").strip()
            try:
                converter.set_file_input(file_path)
                text = converter.convert_to_text()
                if text:
                    print(f"\nRecognized text: {text}")
                else:
                    print("\nCould not recognize speech from the file.")
            except FileNotFoundError as e:
                print(f"\nError: {e}")
        
        elif choice == "3":
            converter.list_microphones()
        
        elif choice == "4":
            print("Goodbye!")
            break
        
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()


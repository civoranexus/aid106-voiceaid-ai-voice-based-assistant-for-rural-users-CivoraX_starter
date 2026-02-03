"""
voice_capture.py

This module handles voice input from the user.
It records audio using the microphone and saves it as a WAV file.
Designed for rural voice-based AI assistant use cases.
"""

import sounddevice as sd
from scipy.io.wavfile import write
import os
from datetime import datetime


def record_voice(duration=5, sample_rate=44100, output_dir="recordings"):
    """
    Records voice from the microphone and saves it as a WAV file.

    Args:
        duration (int): Recording duration in seconds
        sample_rate (int): Audio sampling rate
        output_dir (str): Directory to save recordings

    Returns:
        str: Path to the saved audio file
    """

    # Create recordings directory if it doesn't exist
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    print("🎙️ Recording started...")
    audio_data = sd.rec(int(duration * sample_rate),
                         samplerate=sample_rate,
                         channels=1)
    sd.wait()
    print("✅ Recording finished")

    # Generate unique filename using timestamp
    filename = f"voice_{datetime.now().strftime('%Y%m%d_%H%M%S')}.wav"
    file_path = os.path.join(output_dir, filename)

    # Save audio file
    write(file_path, sample_rate, audio_data)

    print(f"📁 Audio saved at: {file_path}")
    return file_path


if __name__ == "__main__":
    record_voice()

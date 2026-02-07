"""
continuous_voice_listener.py

Implements continuous voice listening for the VoiceAid
AI voice-based assistant. This allows the system to
continuously monitor microphone input and trigger
voice capture when sound is detected.
"""

import sounddevice as sd
import numpy as np
import time


class ContinuousVoiceListener:
    def __init__(self, sample_rate=44100, threshold=0.02):
        """
        Initializes the continuous voice listener.

        Args:
            sample_rate (int): Audio sampling rate
            threshold (float): Volume threshold to detect voice activity
        """
        self.sample_rate = sample_rate
        self.threshold = threshold
        self.is_listening = False

    def _voice_activity_detected(self, audio_chunk):
        """
        Detects voice activity based on audio amplitude.
        """
        volume = np.linalg.norm(audio_chunk) / len(audio_chunk)
        return volume > self.threshold

    def start_listening(self, duration=0.5):
        """
        Starts continuous listening and detects voice activity.
        """
        self.is_listening = True
        print("🎙️ Continuous voice listening started...")

        while self.is_listening:
            audio = sd.rec(
                int(duration * self.sample_rate),
                samplerate=self.sample_rate,
                channels=1,
                blocking=True
            )

            if self._voice_activity_detected(audio):
                print("🗣️ Voice activity detected")
                return audio

            time.sleep(0.1)

    def stop_listening(self):
        """
        Stops continuous listening.
        """
        self.is_listening = False
        print("🛑 Voice listening stopped")

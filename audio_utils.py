"""
audio_utils.py

Utility functions for validating and preparing audio input
for the VoiceAid AI voice-based assistant.

This module helps ensure microphone availability and
basic audio configuration correctness before recording.
"""

import sounddevice as sd


def check_microphone_available():
    """
    Checks if at least one input audio device (microphone) is available.

    Returns:
        bool: True if microphone is detected, False otherwise.
    """
    try:
        devices = sd.query_devices()
        for device in devices:
            if device.get("max_input_channels", 0) > 0:
                return True
        return False
    except Exception:
        return False


def validate_audio_settings(sample_rate, channels):
    """
    Validates basic audio configuration values.

    Args:
        sample_rate (int): Audio sample rate (e.g., 44100)
        channels (int): Number of audio channels (1 for mono)

    Returns:
        bool: True if settings are valid, False otherwise.
    """
    if sample_rate <= 0:
        return False
    if channels not in [1, 2]:
        return False
    return True

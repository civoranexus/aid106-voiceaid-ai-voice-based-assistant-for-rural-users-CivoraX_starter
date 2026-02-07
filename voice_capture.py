import sounddevice as sd
from scipy.io.wavfile import write
from config import SAMPLE_RATE, CHANNELS, RECORD_DURATION, AUDIO_OUTPUT_FILE


def record_voice():
    """
    Records voice input from the microphone and saves it as a WAV file
    using centralized configuration values.
    """
    print("Recording started...")

    recording = sd.rec(
        int(RECORD_DURATION * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=CHANNELS
    )

    sd.wait()
    write(AUDIO_OUTPUT_FILE, SAMPLE_RATE, recording)

    print("Recording finished. File saved as", AUDIO_OUTPUT_FILE)


if __name__ == "__main__":
    record_voice()




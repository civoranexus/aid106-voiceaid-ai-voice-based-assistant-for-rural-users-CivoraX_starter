import speech_recognition as sr

def listen_to_user():
    """
    Initializes the microphone and captures audio for the AI.
    Includes a safety timeout for rural areas with background noise.
    """
    recognizer = sr.Recognizer()

    # Adjusting for ambient noise (important for outdoor/rural environments)
    with sr.Microphone() as source:
        print("Listening for farmer's query...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        audio = recognizer.listen(source, timeout=5)

    try:
        # Converting speech to text using Google's AI engine
        text = recognizer.recognize_google(audio)
        return text
    except sr.UnknownValueError:
        return "Error: Could not understand audio."
    except sr.RequestError:
        return "Error: Speech service is down."

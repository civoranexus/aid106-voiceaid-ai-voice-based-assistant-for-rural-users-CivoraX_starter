# This is the logic for the CivoraX Voice Assistant

def process_voice_command(user_text):
    """
    This function simulates how the AI should think 
    when a farmer speaks to it.
    """
    clean_text = user_text.lower().strip()

    #Check for agricultural keywords
    if "weather" in clean_text:
        return "Fetching the local weather for your crops..."
    elif "pest" in clean_text or "disease" in clean_text:
        return "Opening the pest identification module..."
    elif "price" in clean_text or "mandi" in clean_text:
        return "Checking the latest market prices for your produce..."
    else:
        return "I'm listening. Ask me about weather, pests, or market prices."

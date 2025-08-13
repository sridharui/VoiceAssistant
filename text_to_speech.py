import pyttsx3
import time

# Initialize the speech engine once
engine = pyttsx3.init()
engine.setProperty('rate', 165)    # Speaking speed
engine.setProperty('volume', 1.0)  # Volume (0.0 to 1.0)

def speak(text):
    """Speak the given text aloud and print it."""
    if not text:
        return  # Avoid speaking empty strings

    print(f"Mini: {text}")
    engine.say(text)
    engine.runAndWait()
    time.sleep(0.3)  # Short pause for natural pacing

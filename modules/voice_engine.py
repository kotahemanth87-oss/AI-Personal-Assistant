import speech_recognition as sr
import sounddevice as sd
import numpy as np
import pyttsx3
import io
import wave


recognizer = sr.Recognizer()
engine = pyttsx3.init()


def listen():
    """Listen until the user stops speaking, then convert speech to text."""

    print("JARVIS is listening...")

    try:
        with sr.Microphone() as source:

            # Adjust to the room's background noise
            recognizer.adjust_for_ambient_noise(source, duration=0.5)

            # Wait until speech starts, then stop after silence
            recognizer.pause_threshold = 1.0
            recognizer.non_speaking_duration = 0.5

            audio_data = recognizer.listen(
                source,
                timeout=None,
                phrase_time_limit=None
            )

        print("Processing...")

        text = recognizer.recognize_google(audio_data)

        print(f"You: {text}")

        return text

    except sr.UnknownValueError:
        print("I couldn't understand that.")
        return ""

    except sr.RequestError as e:
        print(f"Speech recognition error: {e}")
        return ""

    except Exception as e:
        print(f"Microphone error: {e}")
        return ""

def speak(text):
    """Convert text to speech."""

    print(f"JARVIS: {text}")

    engine.say(text)
    engine.runAndWait()
from modules.voice_engine import listen, speak
from modules.ai_engine import ask_ai

text = listen()

if text:
    answer = ask_ai(text)

    print(f"JARVIS: {answer}")

    speak(answer)
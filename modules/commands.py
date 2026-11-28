import subprocess
import webbrowser
from datetime import datetime


def handle_command(command):
    command = command.lower().strip()

    # Time
    if "what time" in command or "current time" in command:
        return f"The current time is {datetime.now().strftime('%I:%M %p')}."

    # Open websites
    if "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        return "Opening YouTube."

    if "open google" in command:
        webbrowser.open("https://www.google.com")
        return "Opening Google."

    if "open chatgpt" in command:
        webbrowser.open("https://chatgpt.com")
        return "Opening ChatGPT."

    # Windows applications
    if "open notepad" in command:
        subprocess.Popen("notepad.exe")
        return "Opening Notepad."

    if "open calculator" in command:
        subprocess.Popen("calc.exe")
        return "Opening Calculator."

    return None
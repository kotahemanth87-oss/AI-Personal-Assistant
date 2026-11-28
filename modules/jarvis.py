from modules.voice_engine import listen, speak
from modules.ai_engine import ask_ai
from modules.commands import handle_command

print("================================")
print("       JARVIS is ONLINE")
print("================================")
print("Say 'JARVIS' followed by your command.")
print("Say 'shutdown' to stop.")


while True:
    try:
        text = listen()

        if not text:
            continue

        command = text.lower().strip()

        # Shutdown
        if "shutdown" in command or "shut down" in command:
            speak("Shutting down. Goodbye.")
            print("JARVIS: Shutting down.")
            break

        # Wake word check
        if "jarvis" not in command:
            print("Ignored: Wake word not detected.")
            continue

        # Remove wake word
        command = command.replace("jarvis", "", 1).strip()

        if not command:
            speak("Yes, how can I help?")
            continue

        print(f"Command: {command}")

        answer = handle_command(command)

        if answer is None:
            answer = ask_ai(command)

        print(f"JARVIS: {answer}")

        speak(answer)

    except KeyboardInterrupt:
        print("\nJARVIS stopped.")
        break

    except Exception as e:
        print(f"Error: {e}")
        speak("I encountered an error. Please try again.")
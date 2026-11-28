from modules.ai_engine import ask_ai

question = input("You: ")

answer = ask_ai(question)

print("\nAssistant:")

print(answer)
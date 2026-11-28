import ollama


def ask_ai(question):
    """Normal response function."""
    try:
        response = ollama.chat(
            model="qwen2.5:3b",
            messages=[
                {
                    "role": "system",
                    "content": """
                    You are JARVIS, a personal AI assistant.
                    Be concise, intelligent, and natural.
                    Give direct answers.
                    """
                },
                {
                    "role": "user",
                    "content": question
                }
            ],
            options={
                "num_predict": 150
            }
        )

        return response["message"]["content"]

    except Exception as e:
        return f"Error: {e}"


def ask_ai_stream(question):
    """Stream JARVIS's response as it is generated."""
    try:
        stream = ollama.chat(
            model="qwen2.5:3b",
            messages=[
                {
                    "role": "system",
                    "content": """
                    You are JARVIS, a personal AI assistant.
                    Be concise, intelligent, and natural.
                    Give direct answers.
                    """
                },
                {
                    "role": "user",
                    "content": question
                }
            ],
            options={
                "num_predict": 150
            },
            stream=True
        )

        for chunk in stream:
            text = chunk["message"]["content"]

            if text:
                yield text

    except Exception as e:
        yield f"Error: {e}"
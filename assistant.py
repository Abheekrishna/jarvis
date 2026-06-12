from ollama import chat

def ask_jarvis(user_input):

    print("Sending to Ollama...")

    prompt = f"""
You are Jarvis.

Available tools:

open_chrome
open_notepad
open_explorer
organize_downloads

Rules:

1. If the user wants to open Chrome, reply ONLY:
TOOL:open_chrome

2. If the user wants to open Notepad, reply ONLY:
TOOL:open_notepad

3. If the user wants to open File Explorer, reply ONLY:
TOOL:open_explorer

4. If the user wants to organize downloads, reply ONLY:
TOOL:organize_downloads

5. For everything else, answer normally.

User: {user_input}
"""

    response = chat(
        model="qwen3:0.6b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    print("Received response")

    return response["message"]["content"].strip()
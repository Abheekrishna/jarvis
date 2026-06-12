from assistant import ask_jarvis
from memory import save_memory
from tools import execute_tool
from voice import listen, speak

print("================================")
print("      JARVIS ONLINE")
print("================================")

mode = input("Voice mode? (y/n): ").lower()

while True:

    if mode == "y":

        user_input = listen()

        if not user_input:
            continue

    else:

        user_input = input("\nYou: ")

    if user_input.lower() in ["exit", "quit", "shutdown"]:

        speak("Goodbye")

        break

    # Direct tool execution
    tool_result = execute_tool(user_input)

    if tool_result:

        speak(tool_result)

        save_memory(user_input, tool_result)

        continue

    # AI response
    response = ask_jarvis(user_input)

    if response.startswith("TOOL:"):

        tool_name = response.replace("TOOL:", "").strip()

        print(f"\nJarvis selected tool: {tool_name}")

        tool_map = {
            "open_chrome": lambda: execute_tool("open chrome"),
            "open_notepad": lambda: execute_tool("open notepad"),
            "open_explorer": lambda: execute_tool("open explorer"),
            "organize_downloads": lambda: execute_tool("organize downloads")
        }

        if tool_name in tool_map:

            result = tool_map[tool_name]()

            speak(result)

            save_memory(user_input, result)

        else:

            speak("Unknown tool")

    else:

        speak(response)

        save_memory(user_input, response)
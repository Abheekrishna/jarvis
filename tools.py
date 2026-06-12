from skills.file_manager import organize_folder
from skills.app_launcher import (
    open_chrome,
    open_notepad,
    open_explorer,
    open_vscode
)

def execute_tool(command):

    command = command.lower()

    if "organize downloads" in command:
        return organize_folder(r"C:\Users\abhee\Downloads")

    elif "open chrome" in command:
        return open_chrome()

    elif "open notepad" in command:
        return open_notepad()

    elif "open explorer" in command:
        return open_explorer()
    elif "open vscode" in command:
        return open_vscode()

    elif "open vs code" in command:
        return open_vscode()

    return None
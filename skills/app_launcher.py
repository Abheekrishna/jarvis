import subprocess

def open_chrome():
    subprocess.Popen(
        r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    )
    return "Opening Chrome"

def open_notepad():
    subprocess.Popen("notepad.exe")
    return "Opening Notepad"

def open_explorer():
    subprocess.Popen("explorer.exe")
    return "Opening File Explorer"

def open_vscode():
    subprocess.Popen(
        r"C:\Users\abhee\AppData\Local\Programs\Microsoft VS Code\Code.exe"
    )
    return "Opening VS Code"
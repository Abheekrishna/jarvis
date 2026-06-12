import sys
import random

from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QTextEdit,
    QLineEdit,
    QPushButton,
    QLabel
)

from PyQt6.QtCore import Qt

from assistant import ask_jarvis
from tools import execute_tool
from voice import listen, speak


class JarvisUI(QWidget):

    def __init__(self):

        super().__init__()

        self.setWindowTitle("JARVIS")
        self.resize(900, 700)

        self.setStyleSheet("""
        QWidget {
            background-color: #0b0f14;
            color: #00d9ff;
            font-family: Segoe UI;
            font-size: 14px;
        }

        QTextEdit {
            background-color: #111827;
            border: 2px solid #00d9ff;
            border-radius: 10px;
            padding: 10px;
        }

        QLineEdit {
            background-color: #111827;
            border: 2px solid #00d9ff;
            border-radius: 8px;
            padding: 8px;
        }

        QPushButton {
            background-color: #00d9ff;
            color: black;
            border-radius: 8px;
            padding: 10px;
            font-weight: bold;
        }
        """)

        layout = QVBoxLayout()

        title = QLabel("J A R V I S")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("""
            font-size: 30px;
            font-weight: bold;
        """)
        layout.addWidget(title)

        self.orb = QLabel("◉")
        self.orb.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.orb.setStyleSheet("""
            font-size: 100px;
            color: #00d9ff;
        """)
        layout.addWidget(self.orb)

        self.status = QLabel("🔵 Idle")
        self.status.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.status)

        self.chat = QTextEdit()
        self.chat.setReadOnly(True)
        layout.addWidget(self.chat)

        bottom = QHBoxLayout()

        self.input_box = QLineEdit()
        self.input_box.returnPressed.connect(self.process_message)

        self.send_button = QPushButton("Send")
        self.send_button.clicked.connect(self.process_message)

        self.mic_button = QPushButton("🎤")
        self.mic_button.clicked.connect(self.voice_input)

        bottom.addWidget(self.input_box)
        bottom.addWidget(self.send_button)
        bottom.addWidget(self.mic_button)

        layout.addLayout(bottom)

        self.setLayout(layout)

        greeting = random.choice([
            "Good evening, Abhee. Systems operational.",
            "At your service.",
            "Awaiting your command.",
            "All systems online.",
            "Ready when you are."
        ])

        self.chat.append(f"Jarvis: {greeting}")
        speak(greeting)

    def set_idle(self):

        self.status.setText("🔵 Idle")

        self.orb.setStyleSheet("""
            font-size: 100px;
            color: #00d9ff;
        """)

    def set_listening(self):

        self.status.setText("🟠 Listening")

        self.orb.setStyleSheet("""
            font-size: 100px;
            color: orange;
        """)

    def set_thinking(self):

        self.status.setText("🟡 Thinking")

        self.orb.setStyleSheet("""
            font-size: 100px;
            color: yellow;
        """)

    def set_speaking(self):

        self.status.setText("🟢 Speaking")

        self.orb.setStyleSheet("""
            font-size: 100px;
            color: lime;
        """)

    def voice_input(self):

        self.set_listening()

        text = listen()

        self.set_idle()

        if text:

            self.chat.append(f"\n🎤 You: {text}")

            self.input_box.setText(text)

            self.process_message()

    def process_message(self):

        user_input = self.input_box.text().strip()

        if not user_input:
            return

        self.chat.append(f"\nYou: {user_input}")

        self.input_box.clear()

        # Direct tool execution
        tool_result = execute_tool(user_input)

        if tool_result:

            self.chat.append(f"Jarvis: {tool_result}")

            self.set_speaking()
            speak(tool_result)
            self.set_idle()

            return

        self.set_thinking()

        response = ask_jarvis(user_input)

        # AI selected a tool
        if response.startswith("TOOL:"):

            tool_name = response.replace("TOOL:", "").strip()

            self.chat.append(
                f"Jarvis selected tool: {tool_name}"
            )

            if tool_name == "open_chrome":
                result = execute_tool("open chrome")

            elif tool_name == "open_notepad":
                result = execute_tool("open notepad")

            elif tool_name == "open_explorer":
                result = execute_tool("open explorer")

            elif tool_name == "open_vscode":
                result = execute_tool("open vscode")

            elif tool_name == "organize_downloads":
                result = execute_tool("organize downloads")

            else:
                result = f"Unknown tool: {tool_name}"

            self.chat.append(f"Jarvis: {result}")

            self.set_speaking()
            speak(result)
            self.set_idle()

            return

        # Normal response
        self.chat.append(f"Jarvis: {response}")

        self.set_speaking()
        speak(response)

        self.set_idle()


app = QApplication(sys.argv)

window = JarvisUI()

window.show()

sys.exit(app.exec())
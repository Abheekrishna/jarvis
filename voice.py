import speech_recognition as sr
import pyttsx3
import tempfile
import os

from whisper_voice import transcribe

recognizer = sr.Recognizer()

recognizer.energy_threshold = 300
recognizer.dynamic_energy_threshold = True
recognizer.pause_threshold = 1.2

engine = pyttsx3.init()

engine.setProperty("rate", 180)

voices = engine.getProperty("voices")

engine.setProperty("voice", voices[0].id)

for voice in voices:
    print(voice.name)


def listen():

    with sr.Microphone(device_index=1) as source:

        print("Listening...")

        recognizer.adjust_for_ambient_noise(source, duration=1)

        audio = recognizer.listen(
            source,
            timeout=10,
            phrase_time_limit=15
        )

    temp_file = tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".wav"
    )

    temp_file.write(audio.get_wav_data())

    temp_file.close()

    try:

        text = transcribe(temp_file.name)

        print("You:", text)

        return text

    except Exception as e:

        print("Whisper Error:", e)

        return None

    finally:

        if os.path.exists(temp_file.name):
            os.remove(temp_file.name)


def speak(text):

    print("Jarvis:", text)

    engine.say(text)

    engine.runAndWait()
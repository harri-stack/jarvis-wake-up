from openai import OpenAI
from dotenv import load_dotenv
import speech_recognition as recognition
import os
import sys
import shutil
import subprocess
import winsound
import ctypes
HWND_BROADCAST = 0xFFFF
WM_SYSCOMMAND = 0x0112
SC_MONITORPOWER = 0xF170

project_directory = os.path.dirname(os.path.abspath(__file__))
exe_directory = os.path.dirname(sys.executable)
resource_directory = getattr(sys, "_MEIPASS", project_directory)

load_dotenv(os.path.join(exe_directory, ".env"))
load_dotenv(os.path.join(project_directory, ".env"))

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
recognizer = recognition.Recognizer()
recognizer.pause_threshold = 0.5

def complex_speech():
    response = client.responses.create(model="gpt-4o-mini", input=words, instructions="You are Jarvis. Be concise, informative, use no emojis or slang, address the user as Sir and start every response with 'Yes Sir'. You will keep any and all responses under 25 words in order to minimise token usage.")

    print(response.output_text)
    print("Synthesizing speech...")
    piper = os.path.join(resource_directory, "piper.exe")
    if not os.path.isfile(piper):
        piper = shutil.which("piper")

    model_path = os.path.join(resource_directory, "en_GB-alan-medium.onnx")
    speech_path = os.path.join(exe_directory, "speech.wav")
    subprocess.run([piper, "--model", model_path, "--output_file", speech_path, "--length_scale", "0.75"], input=response.output_text, text=True)
    winsound.PlaySound(speech_path, winsound.SND_FILENAME)
    print("Speech synthesis complete. Playing audio...")


while True:
    with recognition.Microphone() as source:
        audio = recognizer.listen(source)

    try:
        words = recognizer.recognize_google(audio, language="en-GB").lower()
        print(words)

# You can edit the specific commands here if you have a brain

        if "wake up daddy's home" in words or "wake up dad is home" in words or "wake up daddy is home" in words:
            print("Wake up command detected. Simulating Shift key press...")
            ctypes.windll.user32.keybd_event(0x10, 0, 0, 0)
            ctypes.windll.user32.keybd_event(0x10, 0, 2, 0)

        elif "jarvis" in words:
            if "sleep" in words:
                ctypes.windll.user32.PostMessageW(HWND_BROADCAST, WM_SYSCOMMAND, SC_MONITORPOWER, 2)
            else:
                print("Complex speech detected. Initialising Jarvis AI...")
                complex_speech()

    except recognition.UnknownValueError:
        print("Sorry, I could not understand the audio.")



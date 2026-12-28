from asyncio import sleep
from email.mime import audio
import speech_recognition as recognition
import os
import ctypes

HWND_BROADCAST = 0xFFFF
WM_SYSCOMMAND = 0x0112
SC_MONITORPOWER = 0xF170


recognizer = recognition.Recognizer()

while True:

    with recognition.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source)
        recognizer.pause_threshold = 0.5
        audio = recognizer.listen(source)

    try:
        words = recognizer.recognize_google(audio, language="en-GB").lower()
        print(words)
        if "jarvis go to sleep" in words:
            ctypes.windll.user32.PostMessageW(HWND_BROADCAST, WM_SYSCOMMAND, SC_MONITORPOWER, 2)
        if "wake up daddy's home" in words:
            ctypes.windll.user32.keybd_event(0x10, 0, 0, 0)
            ctypes.windll.user32.keybd_event(0x10, 0, 2, 0)

    except recognition.UnknownValueError:
        print("Sorry, I could not understand the audio.")
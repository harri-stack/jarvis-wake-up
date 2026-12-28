from email.mime import audio

import speech_recognition as recognition
recognizer = recognition.Recognizer()

while True:

    with recognition.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source)
        recognizer.pause_threshold = 0.5
        audio = recognizer.listen(source)

    try:
        words = recognizer.recognize_google(audio, language="en-GB")
        if "Jarvis" in words:
            print("Sir, I am listening.")
        else:
            print("Fuck off, I am not listening to you.")

    except recognition.UnknownValueError:
        print("Sorry, I could not understand the audio.")
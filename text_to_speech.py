import pyttsx3

def speak(text):
    try:
        engine = pyttsx3.init()   # 🔥 create new engine every time
        engine.say(text)
        engine.runAndWait()
        engine.stop()
    except RuntimeError:
        pass  # 🔥 prevents crash
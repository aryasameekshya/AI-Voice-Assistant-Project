# actions.py
import webbrowser
import datetime

def tell_time():
    return datetime.datetime.now().strftime("%H:%M")

def open_youtube():
    webbrowser.open("https://youtube.com")
    return "Opening YouTube"

def open_google():
    webbrowser.open("https://google.com")
    return "Opening Google"
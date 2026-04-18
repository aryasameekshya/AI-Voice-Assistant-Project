import webbrowser
import datetime
import os

def process(command):

    command = command.lower().strip()

    # Greetings
    if any(word in command for word in ["hello", "hi", "hey"]):
        return "Hello! How can I help you?"

    # Thank you response
    elif any(word in command for word in ["thank you", "thanks", "thankyou"]):
        return "You're welcome! Happy to help."
    
    # Time
    elif "time" in command:
        time = datetime.datetime.now().strftime("%H:%M")
        return f"The time is {time}"

    # Date
    elif any(word in command for word in ["date", "day", "today"]):
        date = datetime.datetime.now().strftime("%A, %d %B %Y")
        return f"Today is {date}"

    # YouTube open
    elif "youtube" in command:
        webbrowser.open("https://youtube.com")
        return "Opening YouTube"

    # Music / Songs (FIXED 🔥)
    elif "play" in command:

        query = command.replace("play", "").strip()

        # If user didn't specify song → search "latest songs"
        if query == "" or query in ["song", "songs", "music"]:
            webbrowser.open("https://www.youtube.com/results?search_query=latest+songs")
            return "Playing latest songs on YouTube"

        else:
            webbrowser.open(f"https://www.youtube.com/results?search_query={query}")
            return f"Playing {query} on YouTube"
    # Google Search
    elif "search" in command or "tell me" in command:
        query = command.replace("search", "").replace("tell me", "").strip()

        if query == "":
            return "What do you want me to search?"
        
        webbrowser.open(f"https://www.google.com/search?q={query}")
        return f"Searching for {query}"

    # Google open
    elif "google" in command:
        webbrowser.open("https://google.com")
        return "Opening Google"

    # Gmail
    elif "gmail" in command:
        webbrowser.open("https://mail.google.com")
        return "Opening Gmail"

    # Wikipedia
    elif "wikipedia" in command:
        webbrowser.open("https://wikipedia.org")
        return "Opening Wikipedia"

    # Calculator
    elif "calculate" in command:
        try:
            expr = command.replace("calculate", "").strip()
            result = eval(expr)
            return f"The result is {result}"
        except:
            return "Sorry, I couldn't calculate that"

    # Joke
    elif "joke" in command:
        return "Why did the computer get cold? Because it forgot to close its Windows!"

    # Weather
    elif "weather" in command:
        return "The weather is nice and sunny today"

    # Notepad
    elif "notepad" in command:
        os.system("notepad")
        return "Opening Notepad"

    # Exit
    elif any(word in command for word in ["exit", "stop", "bye"]):
        return "Goodbye!"

    # Default (SMART RESPONSE)
    else:
        return "I didn't understand that. Try saying something like 'play music' or 'search AI'"
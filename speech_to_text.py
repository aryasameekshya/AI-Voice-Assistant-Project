import speech_recognition as sr

def listen():
    recognizer = sr.Recognizer()

    try:
        # 🔥 Select correct microphone (change index if needed)
        with sr.Microphone(device_index=1) as source:
            print("Listening... Speak now")

            # 🔥 Reduce background noise
            recognizer.adjust_for_ambient_noise(source, duration=1)

            try:
                audio = recognizer.listen(
                    source,
                    timeout=5,            # wait max 5 sec to start speaking
                    phrase_time_limit=5   # max speech duration
                )
            except sr.WaitTimeoutError:
                return "timeout"

    except Exception as e:
        return f"mic_error: {e}"

    try:
        text = recognizer.recognize_google(audio)
        return text.lower()

    except sr.UnknownValueError:
        return "not_understood"

    except sr.RequestError:
        return "api_error"
if __name__ == "__main__":
    print(listen())
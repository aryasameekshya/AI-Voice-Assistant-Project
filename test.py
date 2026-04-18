import speech_recognition as sr

r = sr.Recognizer()
print(sr.Microphone.list_microphone_names())
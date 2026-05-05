import pyttsx3

# Синтез речи
class Speech:
    def __init__(self):
        self.tts = pyttsx3.init("sapi5")
        voices = self.tts.getProperty("voices")
        self.tts.setProperty("voice", voices[0].id)
        self.tts.setProperty("rate", 160)

    def say(self, text):
        print(f"[Ассистент]: {text}")
        self.tts.say(text)
        self.tts.runAndWait()


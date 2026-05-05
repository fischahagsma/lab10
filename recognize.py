import json
import os
import pyaudio
import vosk


# Распознавание речи
class Recognize:
    MODEL_PATH = "model_small"
    SAMPLE_RATE = 16000
    CHUNK = 4000

    def __init__(self):
        if not os.path.exists(self.MODEL_PATH):
            raise FileNotFoundError(f"Папка с моделью '{self.MODEL_PATH}' не найдена.")
        model = vosk.Model(self.MODEL_PATH)
        self.recognizer = vosk.KaldiRecognizer(model, self.SAMPLE_RATE)
        pa = pyaudio.PyAudio()
        self.stream = pa.open(
            format=pyaudio.paInt16,
            channels=1,
            rate=self.SAMPLE_RATE,
            input=True,
            frames_per_buffer=8000,
        )

    def listen(self):
        while True:
            data = self.stream.read(self.CHUNK, exception_on_overflow=False)
            if self.recognizer.AcceptWaveform(data) and len(data) > 0:
                result = json.loads(self.recognizer.Result())
                phrase = result.get("text", "").strip()
                if phrase:
                    yield phrase

    def pause(self):
        self.stream.stop_stream()

    def resume(self):
        self.stream.start_stream()

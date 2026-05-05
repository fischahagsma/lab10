import time
import requests

from speech import Speech
from recognize import Recognize
from dog_api import DogAPI


# Команды: следующая, показать, сохранить, порода, разрешение, закрыть
class VoiceAssistant:
    COMMANDS = {
        "следующая":  "next",
        "следующий":  "next",
        "показать":   "show",
        "сохранить":  "save",
        "порода":     "breed",
        "назвать":    "breed",
        "разрешение": "resolution",
        "размер":     "resolution",
        "закрыть":    "quit",
        "выход":      "quit",
        "стоп":       "quit",
    }

    def __init__(self):
        self.speech = Speech()
        self.recognize = Recognize()
        self.dog = DogAPI()

    def parse(self, phrase):
        phrase_lower = phrase.lower()
        for keyword, action in self.COMMANDS.items():
            if keyword in phrase_lower:
                return action
        return None

    def cmd_next(self):
        self.speech.say("Загружаю следующую картинку")
        self.dog.fetch_next()
        breed = self.dog.get_breed()
        self.speech.say(f"Готово. Это {breed}")

    def cmd_show(self):
        self.dog.show()
        self.speech.say("Открываю картинку в браузере")

    def cmd_save(self):
        path = self.dog.save()
        self.speech.say(f"Картинка сохранена в файл {os.path.basename(path)}")

    def cmd_breed(self):
        breed = self.dog.get_breed()
        self.speech.say(f"Порода собаки: {breed}")

    def cmd_resolution(self):
        w, h = self.dog.get_resolution()
        self.speech.say(f"Разрешение картинки: {w} на {h} пикселей")

    def run(self):
        self.recognize.pause()
        self.speech.say("Привет! Я голосовой ассистент. Скажите команду.")
        time.sleep(0.4)
        self.recognize.resume()

        try:
            self.dog.fetch_next()
            self.speech.say("Первая картинка загружена и готова к показу")
        except Exception:
            self.speech.say("Не удалось загрузить первую картинку. Проверьте интернет.")

        for phrase in self.recognize.listen():
            print(f"[Распознано]: {phrase}")
            action = self.parse(phrase)

            if action is None:
                self.speech.say("Команда не распознана. Попробуйте ещё раз.")
                continue

            if action == "quit":
                self.speech.say("До свидания!")
                break

            self.recognize.pause()
            try:
                if action == "next":
                    self.cmd_next()
                elif action == "show":
                    self.cmd_show()
                elif action == "save":
                    self.cmd_save()
                elif action == "breed":
                    self.cmd_breed()
                elif action == "resolution":
                    self.cmd_resolution()
            except requests.RequestException:
                self.speech.say("Ошибка сети.")
            except RuntimeError as e:
                self.speech.say(str(e))
            except Exception as e:
                self.speech.say(f"Произошла ошибка: {e}")
            finally:
                time.sleep(0.3)
                self.recognize.resume()


if __name__ == "__main__":
    assistant = VoiceAssistant()
    assistant.run()
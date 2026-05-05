import io
import os
import webbrowser
import requests
from PIL import Image

class DogAPI:
    API_URL = "https://dog.ceo/api/breeds/image/random"
    SAVE_DIR = "dog_images"

    def __init__(self):
        os.makedirs(self.SAVE_DIR, exist_ok=True)
        self.current_url = None
        self.current_image = None

    def fetch_next(self):
        response = requests.get(self.API_URL)
        data = response.json()
        self.current_url = data["message"]
        response_img = requests.get(self.current_url)
        self.current_image = Image.open(io.BytesIO(response_img.content))

    def show(self):
        if self.current_url is None:
            raise RuntimeError("Сначала загрузите картинку командой 'следующая'")
        webbrowser.open(self.current_url)

    def save(self):
        if self.current_image is None:
            raise RuntimeError("Сначала загрузите картинку командой 'следующая'")
        filename = os.path.join(self.SAVE_DIR, self.current_url.split("/")[-1])
        self.current_image.save(filename)
        return filename

    def get_breed(self):
        if self.current_url is None:
            raise RuntimeError("Сначала загрузите картинку командой 'следующая'")
        parts = self.current_url.split("/")
        breed_raw = parts[-2]
        tokens = breed_raw.split("-")
        breed = " ".join(reversed(tokens)).title()
        return breed

    def get_resolution(self):
        if self.current_image is None:
            raise RuntimeError("Сначала загрузите картинку командой 'следующая'")
        return self.current_image.size
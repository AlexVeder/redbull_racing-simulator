import pygame
import threading
import os
import time
import random
from PIL import Image

# Инициализация звука, блядь
pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=512)


class SpamVirus:
    def __init__(self, image_folder, sound_file):
        """
        :param image_folder: Папка с картинками, даун
        :param sound_file: Путь к звуковому файлу, ебанашка
        """
        self.image_folder = image_folder
        self.sound_file = sound_file
        self.running = True
        self.sound = None

        # Проверяем, есть ли файлы, тупой ты пень
        if not os.path.exists(image_folder):
            print(f"Папки {image_folder} не существует, дебил! Создаю нахуй...")
            try:
                os.makedirs(image_folder)
                print(f"Папка {image_folder} создана, положи туда картинки, мудак!")
            except:
                print(f"Не могу создать папку {image_folder}, иди нахуй и создай сам!")
                return

        if not os.path.exists(sound_file):
            print(f"Звука {sound_file} нет, иди нахуй!")
            return

        # Загружаем звук
        try:
            self.sound = pygame.mixer.Sound(sound_file)
            print("Звук загружен, готовимся к пиздецу!")
        except Exception as e:
            print(f"Ошибка загрузки звука: {e}, мудак ты кусок дерьма")

        # Получаем список картинок, чтоб тебя разорвало
        try:
            self.images = [f for f in os.listdir(image_folder)
                           if f.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.bmp'))]
        except Exception as e:
            print(f"Ошибка при чтении папки: {e}, долбоёб!")
            self.images = []

        if not self.images:
            print(f"В папке {image_folder} нет картинок, пидор!")
            print(f"Положи туда хотя бы одну картинку, ебанат!")
            return

        print(f"Найдено {len(self.images)} картинок для спама, готовься к анальной каре!")

    def spam_images(self):
        """Открывает картинки как сумасшедший, блядь"""
        while self.running:
            try:
                if not self.images:
                    print("Картинок нет, иди нахуй!")
                    break

                # Выбираем рандомную картинку, как твой IQ
                img_name = random.choice(self.images)
                img_path = os.path.join(self.image_folder, img_name)

                # Открываем через PIL, чтоб гарантированно открылось
                img = Image.open(img_path)
                img.show()

                print(f"Открыл картинку {img_name}, соси!")

                # Маленькая задержка, чтоб не крашнуть систему сразу
                time.sleep(0.1)
            except Exception as e:
                print(f"Ошибка с картинкой: {e}, иди нахуй!")

    def spam_sound(self):
        """Заёбывает звуком как конченный"""
        while self.running and self.sound:
            try:
                # Создаем несколько копий звука для одновременного воспроизведения
                # Потому что один звук не может играть несколько раз одновременно, ебаный ты в рот
                channels = []
                for i in range(10):  # 5 копий звука одновременно, чтоб наверняка
                    channel = pygame.mixer.find_channel()
                    if channel:
                        channel.play(self.sound)
                        channels.append(channel)

                print(f"Запустил {len(channels)} копий звука, аж жопа горит!")
                time.sleep(0)  # Чтоб не спамить моментально
            except Exception as e:
                print(f"Ошибка звука: {e}, ты ебанутый?")

    def run(self):
        """Запускает всё это говно"""
        print("ЗАПУСКАЕМ ПИЗДЕЦ, ДЕРЖИСЬ!")

        # Поток для картинок
        img_thread = threading.Thread(target=self.spam_images)
        img_thread.daemon = True
        img_thread.start()

        # Поток для звука
        sound_thread = threading.Thread(target=self.spam_sound)
        sound_thread.daemon = True
        sound_thread.start()

        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\nОстановка, но ты всё равно пидор!")
            self.running = False
            pygame.mixer.stop()


if __name__ == "__main__":
    # ТУТ ПРОПИШИ СВОИ ПУТИ, ДЕБИЛ
    # ТЫ УКАЗАЛ ФАЙЛ, А НУЖНА ПАПКА, МУДАК!

    # ПРАВИЛЬНЫЙ ПУТЬ - ЭТО ПАПКА, А НЕ ФАЙЛ!
    image_folder = "C:/Users/B/Downloads/images_for_spam/"  # Создам папку если нет

    virus = SpamVirus(
        image_folder=image_folder,  # Теперь это папка, а не файл, еблан
        sound_file="C:/Users/B/Downloads/Carte_Blanq_Maxx_Power_-_33_Max_Verstappen_75036024.mp3"
    )
    virus.run()
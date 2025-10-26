import cv2
import numpy as np
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Request
from tensorflow.keras.models import load_model
from django.conf import settings
import json
import os
import logging

# Настройка логирования
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
handler = logging.StreamHandler()
formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
handler.setFormatter(formatter)
logger.addHandler(handler)

# Путь к проекту
BASE_DIR = settings.BASE_DIR

# Указываем абсолютные пути к файлам
CHARACTERS_FILE_PATH = os.path.join(BASE_DIR, 'main', 'all_characters.json')
MODEL_FILE_PATH = os.path.join(BASE_DIR, 'main', 'model3_updated19(1).h5')

# Загрузка списка символов
with open(CHARACTERS_FILE_PATH, "r") as f:
    all_characters = json.load(f)

# Маппинг символов
char_to_index = {char: idx for idx, char in enumerate(all_characters)}
index_to_char = {idx: char for char, idx in char_to_index.items()}

# Загрузка модели
model = load_model(MODEL_FILE_PATH)

def preprocess_image(image_path, image_size=(520, 112)):
    """Предобработка изображения для распознавания."""
    # Проверяем, существует ли изображение
    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Изображение по пути {image_path} не найдено.")

    logger.info(f"Чтение изображения: {image_path}")

    # Загрузка изображения
    img = cv2.imread(image_path)

    # Проверка на успешную загрузку
    if img is None:
        raise ValueError(f"Не удалось загрузить изображение: {image_path}")

    # Изменение размера
    img_resized = cv2.resize(img, image_size)

    # Нормализация
    img_normalized = img_resized.astype('float32') / 255.0

    # Добавление дополнительной размерности для батча
    img_expanded = np.expand_dims(img_normalized, axis=0)

    return img_expanded

def predict_license_plate_text(image_path):
    """Предсказание текста с изображения номера."""
    try:
        preprocessed_image = preprocess_image(image_path)
        predictions = model.predict(preprocessed_image)

        predicted_text = ""
        for i in range(predictions.shape[1]):
            char_index = np.argmax(predictions[0, i])  # Индекс символа с наибольшей уверенностью
            predicted_text += index_to_char[char_index]

        return predicted_text
    except Exception as e:
        logger.error(f"Ошибка при предсказании текста: {e}")
        raise

@receiver(post_save, sender=Request)
def update_geolocation_on_save(sender, instance, created, **kwargs):
    """
    """
    if not hasattr(instance, '_is_saving'):  # Чтобы избежать рекурсии
        instance._is_saving = True  # Устанавливаем флаг

        if instance.photo:  # Проверяем, что фото существует
            try:
                predicted_text = predict_license_plate_text(instance.photo.path)
                if instance.actual_plate != predicted_text:
                    instance.actual_plate = predicted_text
                    instance.save(force_insert=False, force_update=True)  # Принудительно сохраняем изменения
                    logger.info(f"Обновление geolocation для объекта Request с ID {instance.id}")
            except Exception as e:
                logger.error(f"Ошибка при предсказании текста для объекта Request с ID {instance.id}: {e}")

        instance._is_saving = False  # Сбрасываем флаг

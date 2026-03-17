# src/registration/registration.py
from pydantic import ValidationError

from registration.models import UserRegistration


def register_user(user_data: dict):
    """
    Пытается зарегистрировать пользователя на основе входного словаря.

    Что делает функция:
    1. Принимает обычный словарь с данными.
    2. Передаёт его в pydantic-модель UserRegistration.
    3. Если данные корректны — возвращает объект модели.
    4. Если есть ошибки валидации — возвращает объект ValidationError.

    Такой подход удобен для демонстрации:
    вызывающий код сам решает, как обрабатывать результат:
    печатать ошибки, логировать их или возвращать пользователю.
    """
    try:
        # Pydantic автоматически валидирует все поля
        # и создаёт объект модели при успешной проверке.
        return UserRegistration(**user_data)
    except ValidationError as exc:
        # Возвращаем объект ошибки, чтобы в main.py
        # можно было красиво вывести список проблем.
        return exc
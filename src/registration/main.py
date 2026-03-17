# src/registration/main.py
from pprint import pprint

from pydantic import ValidationError

from registration.registration import register_user
from registration.nested import parse_nested_data


def print_result(title: str, result) -> None:
    """
    Печатает результат проверки пользовательских данных.

    Если result является объектом ValidationError,
    выводит список ошибок в читаемом виде.

    Если result — корректный объект модели,
    выводит сериализованные данные пользователя,
    исключая чувствительные поля.
    """
    print(f"\n{title}:")

    if isinstance(result, ValidationError):
        print("Validation errors:")
        for error in result.errors():
            # loc — путь к полю, где произошла ошибка.
            # Обычно это кортеж, поэтому объединяем его в строку.
            field_name = ".".join(map(str, error["loc"])) if error.get("loc") else "unknown"
            print(f" - {field_name}: {error['msg']}")
    else:
        print("User is valid. Serialized output (password/password_confirm excluded):")
        # Исключаем пароль и подтверждение пароля из вывода:
        # такие данные не стоит логировать даже в учебном проекте.
        pprint(result.model_dump(exclude={"password", "password_confirm"}))


def main() -> None:
    """
    Демонстрационный сценарий проекта.

    Показывает:
    - успешную регистрацию пользователя;
    - ошибки валидации для разных случаев;
    - работу с рекурсивной структурой TreeNode.
    """

    examples = [
        (
            "Пример #1",
            {
                "username": "vasek",
                "email": "vasya@example.com",
                "password": "Secret123",
                "password_confirm": "Secret123",
                "age": 30,
                "phone": "+7-495-12-34",
                "real_name": "Василий Иванов",
            },
        ),
        (
            "Пример #2",
            {
                "username": "vi",
                "email": "vasya@example.com",
                "password": "Secret123",
                "password_confirm": "Secret123",
                "age": 30,
                "phone": "+7-495-12-34",
                "real_name": "Василий Иванов",
            },
        ),
        (
            "Пример #3",
            {
                "username": "vasek",
                "email": "vasya@example.com",
                "password": "123",
                "password_confirm": "123",
                "age": 30,
                "phone": "+7-495-12-34",
                "real_name": "Василий Иванов",
            },
        ),
        (
            "Пример #4",
            {
                "username": "vasek",
                "email": "vasya@example.com",
                "password": "Secret123",
                "password_confirm": "secret123",
                "age": 30,
                "phone": "+7-495-12-34",
                "real_name": "Василий Иванов",
            },
        ),
        (
            "Пример #5",
            {
                "username": "vasek",
                "email": "vasya@example.com",
                "password": "Secret123",
                "password_confirm": "Secret123",
                "age": 30,
                "phone": "74951234",
                "real_name": "Василий Иванов",
            },
        ),
    ]

    # Последовательно обрабатываем все тестовые примеры,
    # чтобы показать разные сценарии прохождения валидации.
    for title, user_data in examples:
        result = register_user(user_data)
        print_result(title, result)

    nested_data = {
        "data": "root",
        "child": {
            "data": "child1",
            "child": {
                "data": {"nested": "value"},
                "child": {
                    "data": 123,
                    "child": None,
                },
            },
        },
    }

    # В задании 3 реализована рекурсивная pydantic-модель для работы с вложенными данными.
    # Такая реализация нужна, когда структура может содержать дочерние элементы того же типа.
    # Это позволяет автоматически валидировать вложенные словари, преобразовывать их в удобные Python-объекты и
    # сериализовать обратно. Подход полезен для работы с деревьями, иерархиями, комментариями, категориями
    # и другими рекурсивными структурами.
    # Демонстрация задания с рекурсивной структурой:
    # словарь автоматически превращается во вложенные объекты TreeNode.

    tree = parse_nested_data(nested_data)

    print("\nNested TreeNode serialized:")
    pprint(tree.model_dump())


if __name__ == "__main__":
    main()
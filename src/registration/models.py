# src/registration/models.py
from datetime import datetime
import re

from pydantic import BaseModel, EmailStr, Field, model_validator, field_validator, ConfigDict

USERNAME_RE = re.compile(r"^[A-Za-z0-9_]{3,20}$")
PHONE_RE = re.compile(r"^\+\d-\d{3}-\d{2}-\d{2}$")  # формат +X-XXX-XX-XX
REAL_NAME_RE = re.compile(r"^[A-Za-zА-Яа-яЁё\s\-\']+$")  # начинающееся с заглавной, минимум 2 символа


class UserRegistration(BaseModel):
    """
    Модель данных для регистрации пользователя.

    Выполняет:
    - проверку имени пользователя по шаблону;
    - проверку длины пароля;
    - проверку совпадения password и password_confirm;
    - проверку формата телефона;
    - автоматическую установку даты регистрации.

    Используется как основная схема входных данных
    для валидации информации о пользователе.
    """

    # Конфигурация модели для pydantic v2:
    # автоматически удаляет пробелы по краям строковых значений.
    model_config = ConfigDict(str_strip_whitespace=True)

    username: str = Field(..., description="Логин пользователя")
    email: EmailStr = Field(..., description="Email пользователя")
    password: str = Field(..., min_length=8, description="Пароль")
    password_confirm: str = Field(..., description="Подтверждение пароля")
    age: int = Field(..., ge=0, description="Возраст пользователя")
    phone: str = Field(..., description='Телефон в формате "+X-XXX-XX-XX"')
    real_name: str = Field(..., description="Настоящее имя пользователя")
    registration_date: datetime = Field(
        default_factory=datetime.now,
        description="Дата и время регистрации"
    )

    @field_validator("username")
    @classmethod
    def username_valid(cls, value: str) -> str:
        """
        Проверяет корректность username.

        Разрешены:
        - латинские буквы,
        - цифры,
        - символ '_'.

        Длина должна быть от 3 до 20 символов.
        """
        if not re.fullmatch(r"[a-zA-Z0-9_]{3,20}", value):
            raise ValueError(
                "username должен состоять из 3-20 символов: "
                "латинские буквы, цифры и символ '_'"
            )
        return value

    @field_validator("password")
    @classmethod
    def password_strength(cls, value: str) -> str:
        """
        Проверяет пароль.

        Базовое условие:
        - минимум 8 символов.

        При необходимости сюда можно добавить дополнительные правила:
        наличие цифр, букв в разных регистрах и спецсимволов.
        """
        if len(value) < 8:
            raise ValueError("Пароль должен содержать минимум 8 символов")
        if not re.search(r"\d", value):
            raise ValueError("Пароль должен содержать хотя бы одну цифру")
        if not re.search(r"[A-Z]", value):
            raise ValueError("Пароль должен содержать хотя бы одну заглавную букву")
        if not re.search(r"[a-z]", value):
            raise ValueError("Пароль должен содержать хотя бы одну строчную букву")
        return value

    @field_validator("real_name")
    @classmethod
    def real_name_valid(cls, value: str) -> str:
        """
        Дополнительно проверяет корректность имени пользователя.

        Разрешены:
        - минимум 2 символа,
        - начинается с заглавной буквы,
        - допустимые символы: латиница и кириллица (включая Ё/ё), пробел, дефис, апостроф.

        Длина должна быть от 3 до 20 символов.
        """
        if len(value.strip()) < 2:
            raise ValueError("real_name должен содержать минимум 2 символа")
        if not value[0].isupper():
            raise ValueError("real_name должен начинаться с заглавной буквы")
        if not REAL_NAME_RE.match(value):
            raise ValueError("real_name содержит недопустимые символы")
        return value

    @field_validator("phone")
    @classmethod
    def phone_valid(cls, value: str) -> str:
        """
        Проверяет формат телефона.

        Ожидаемый шаблон:
        +X-XXX-XX-XX

        Пример:
        +7-495-12-34
        """
        if not PHONE_RE.match(value):
            raise ValueError('phone должен быть в формате "+X-XXX-XX-XX" (например: +7-495-12-34)')
        return value

    @model_validator(mode="after")
    def passwords_match(self):
        """
        Проверяет, что пароль и подтверждение пароля совпадают.

        Используется model_validator, потому что здесь нужно сравнить
        сразу два поля модели после их индивидуальной валидации.
        """
        if self.password != self.password_confirm:
            raise ValueError("password_confirm должен совпадать с password")
        return self

    model_config = {
        "str_strip_whitespace": True,
    }
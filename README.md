Проект: registration_user
=========================

Кратко
------
Пример валидации данных регистрации пользователя с использованием pydantic (v2) и простой структуры вложенного TreeNode. Скрипт демонстрирует успешные и неуспешные варианты регистрации и сериализацию вложенной структуры.

Требования
----------
- Python 3.8+ (рекомендуется 3.10/3.11)
- virtualenv (рекомендуется использовать встроенное venv)
- pydantic v2 (в проекте рассчитано на pydantic v2.x)

Файловая структура (важные элементы)
-----------------------------------
- src/registration/
  - main.py        — демонстрация (запускаемый модуль)
  - registration.py — логика регистрации / обработка ошибок
  - models.py      — pydantic-модель UserRegistration
  - nested.py      — TreeNode и парсер вложенной структуры
- .venv/           — виртуальное окружение (не в репозитории)
- requirements.txt — список зависимостей (при наличии)

Настройка и запуск (Windows, PowerShell)
---------------------------------------
1) В корне проекта создайте и активируйте виртуальное окружение.

2) Обновите pip и установите зависимости:
   - pip install --upgrade pip
   - pip install -r requirements.txt

   Если в репозитории нет requirements.txt, установите pydantic вручную:
   - pip install "pydantic>=2.0"

   Примечание: в процессе разработки использовалась опция email extras для pydantic,
   поэтому альтернативная команда:
   - pip install 'pydantic[email]'

3) Перейдите в каталог src и запустите модуль:
   - cd src
   - python -m registration.main

   Ожидаемый результат: вывод примеров валидации и сериализованного TreeNode.
   ПРИМЕЧАНИЕ: запуск через python -m registration.main гарантирует корректную работу
   относительных/абсолютных импортов при структуре пакета.

Альтернатива: запуск из корневой папки
-------------------------------------
Можно запустить из корня проекта так, чтобы Python видел пакет registration (src должен быть в PYTHONPATH):
   python src/registration/main.py
Для этого в IDE (PyCharm) отметьте папку src как Sources Root:
  Правый клик на src -> Mark Directory as -> Sources Root

requirements.txt
-------------------------
Рекомендуется иметь файл requirements.txt в корне проекта с содержимым:
pydantic[email]>=2.0

Если добавите другие зависимости, добавьте их в этот файл.

Отладка / частые проблемы
------------------------
- Ошибка ImportError: attempted relative import with no known parent package
  -> Запускайте модуль через python -m registration.main из папки src или
     пометьте src как Sources Root в PyCharm.

- ModuleNotFoundError: No module named 'pydantic'
  -> Убедитесь, что pydantic установлен в том виртуальном окружении, которое используется.
     Выполните:
       python -c "import sys; print(sys.executable); import pydantic; print(pydantic.__version__)"
     Это покажет, какой интерпретатор используется и установлена ли библиотека.

- Предупреждение pydantic о model_config keys:
  -> В pydantic v2 ключи конфигурации изменены (например, str_strip_whitespace).
     В проекте уже использован корректный ключ для pydantic v2.
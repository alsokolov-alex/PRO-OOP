# ПРОЕКТ ООП

Учебный проект для отработки ООП в Python на примере ядра интернет‑магазина.
Реализованы базовые сущности `Product` и `Category`, счётчики классов,
тесты и CI‑ready структура проекта.

## Цель проекта

Отработать применение ООП при проектировании ядра e‑commerce системы:
- работа с классами, атрибутами и конструкторами;
- использование атрибутов класса для накопления статистики;
- изоляция тестов и проверка корректности состояний;
- соблюдение стандартов качества кода (линтеры, форматтеры, покрытие).

## Функционал

Реализованы следующие сущности:

- `Product`:
  - атрибуты: `name` (str), `description` (str), `price` (float), `quantity` (int);
  - инициализация через `__init__`.
- `Category`:
  - атрибуты: `name` (str), `description` (str), `products` (list[Product]);
  - атрибуты класса: `category_count` и `product_count`, автоматически обновляются при создании категорий;
  - инкремент счётчиков происходит в `__init__` на основе длины списка товаров.

## Структура проекта

###  PythonProject_OOP/

##### ├── pyproject.toml # зависимости и настройки Poetry + pytest
##### ├── .gitignore # исключения (venv, cache, coverage, pycache)
##### ├── README.md
##### ├── src/
##### │ └── main.py # классы Product и Category
##### └── tests/
##### └── test_main.py # тесты на инициализацию и счётчики

## Установка и запуск

### Требования
- Python 3.11+
- Poetry

### Установка зависимостей

poetry install

### Запуск тестов

poetry run pytest -v

### Проверка качества кода

poetry run flake8
poetry run black .
poetry run isort .
poetry run mypy .

### Покрытие тестами

poetry add --group dev pytest-cov
poetry run pytest --cov=src --cov-report=html

(pythonproject-pro-oop-py3.11) PS F:\PythonProject_PRO_OOP> pytest --cov=src        
=============================== test session starts ===============================
platform win32 -- Python 3.11.6, pytest-9.2.0, pluggy-1.7.0
rootdir: F:\PythonProject_PRO_OOP
configfile: pyproject.toml
plugins: platformdirs-4.14.10, cov-7.1.0, mock-3.17.0
collected 8 items                                                                  

tests\test_main.py ........                                                  [100%] 

================================= tests coverage ================================== 
_________________ coverage: platform win32, python 3.11.6-final-0 _________________ 

Name              Stmts   Miss  Cover
-------------------------------------
src\__init__.py       0      0   100%
src\main.py          29      0   100%
-------------------------------------
TOTAL                29      0   100%
================================ 8 passed in 0.39s ================================ 
(pythonproject-pro-oop-py3.11) PS F:\PythonProject_PRO_OOP> 

### Пример запуска кода

poetry run python src/main.py
(Файл src/main.py содержит блок if __name__ == "__main__": с демонстрацией создания объектов и вывода счётчиков.)

## Тесты
### Реализованы тесты для:

корректной инициализации объектов Product и Category;
проверки счётчиков классов (category_count, product_count);
проверки накопления значений счётчиков при создании нескольких категорий.
Для изоляции состояния счётчиков между тестами используется фикстура reset_counters с autouse=True.

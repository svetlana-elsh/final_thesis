# Автоматизация тестирования Кинопоиска

## Описание проекта
Проект содержит автоматизированные тесты для сайта Кинопоиск 
(kinopoisk.ru) и его API (kinopoiskapiunofficial.tech).

final_thesis/
├── tests/
│   ├── test_ui.py          # 5 UI-тестов
│   └── test_api.py         # 5 API-тестов
├── pages/
│   ├── __init__.py
│   └── main_page.py        # Page Object для главной страницы
├── api/
│   ├── __init__.py
│   └── kinopoisk_api.py    # Клиент для работы с API
├── config/
│   ├── __init__.py
│   ├── config.py           # Загрузка конфигураций
│   ├── settings.ini        # Настройки окружения
│   └── test_data.json      # Тестовые данные
├── conftest.py             # Общие фикстуры
├── pytest.ini              # Конфигурация pytest
├── requirements.txt        # Зависимости
├── .gitignore             # Игнорируемые файлы
├── LICENSE                # MIT License
└── README.md              # Документация


## Запуск тестов

### Установка зависимостей:
```bash
pip install -r requirements.txt

# Запуск всех тестов:
pytest

# Запуск только UI-тестов:
pytest -m ui

# Запуск только API-тестов:
pytest -m api

# Генерация отчета Allure:
# Запуск тестов с сохранением результатов
pytest --alluredir=allure-results

# Генерация отчета
allure generate allure-results -o allure-report --clean

# Открытие отчета
allure open allure-report

# Тестовые данные
Тестовые данные хранятся в файле config/test_data.json.
Конфигурации окружения - в config/settings.ini.



# Примечания
Для работы API тестов необходим валидный API ключ от kinopoiskapiunofficial.tech
api_key = здесь_настоящий_api_ключ находится в файле .env

UI тесты могут потребовать ручного ввода капчи (пауза 30 секунд)

Проект соответствует стандартам PEP8
Ссылка на финальный проект по ручному тестированию:
https://esv77.yonote.ru/share/82ee29f5-0441-47d1-8c0d-5289d57fa201

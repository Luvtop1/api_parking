# Parking API

REST API для управления парковочной системой с использованием Flask, SQLAlchemy и Marshmallow.

## 🚀 Функциональность

- Управление клиентами (CRUD)
- Управление парковками (CRUD)
- Въезд/выезд автомобилей
- Отслеживание активных парковочных сессий
- Автоматическое обновление количества свободных мест
- Валидация данных
- Пагинация результатов
- Swagger документация

## 📋 Требования

- Python 3.9+
- SQLite (по умолчанию) или PostgreSQL

## ⚙️ Установка

1. Клонируйте репозиторий:
```bash
git clone <repository-url>
cd api_parking

Создайте виртуальное окружение:
python -m venv venv
source venv/bin/activate  # Linux/Mac
# или
venv\Scripts\activate  # Windows

Установите зависимости:
pip install -r requirements.txt

🚀 Запуск приложения
python manage.py runserver или python run.py
Приложение будет доступно по адресу: http://localhost:5000

📚 API Endpoints
Клиенты

    GET /clients - список клиентов с пагинацией

    GET /clients/<id> - информация о клиенте

    POST /clients - создание нового клиента

Парковки

    GET /parkings - список парковок

    GET /parkings/<id> - информация о парковке

    POST /parkings - создание новой парковки

Парковочные сессии

    POST /client_parkings - въезд на парковку

    DELETE /client_parkings - выезд с парковки

    GET /client_parkings/active - активные сессии

📖 Документация API

После запуска приложения документация доступна по адресу:

    Swagger UI: http://localhost:5000/docs

🏗️ Структура проекта
text

api_parking/
├── app/                 # Основное приложение
│   ├── __init__.py     # Инициализация Flask app
│   ├── models.py       # Модели SQLAlchemy
│   ├── routes.py       # API endpoints
│   ├── schemas.py      # Marshmallow схемы
│   └── docs.py         # Документация API
├── tests/              # Тесты
│   ├── test_api.py     # API тесты
│   └── test_factories.py # Тесты фабрик
├── migrations/         # Миграции базы данных
├── instance/           # Файлы базы данных
├── .github/workflows/  # CI/CD конфигурация
├── requirements.txt    # Зависимости
├── config.py          # Конфигурация приложения
├── manage.py          # Утилиты управления
└── run.py             # Точка входа

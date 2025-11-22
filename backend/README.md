# Python Course - Backend API

Backend часть образовательной платформы для изучения Python.

## Технологии

- Python 3.10+
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic

## Установка

1. Создайте виртуальное окружение:

```bash
python -m venv venv
```

2. Активируйте виртуальное окружение:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

3. Установите зависимости:

```bash
pip install -r requirements.txt
```

## Запуск

Запустите сервер разработки:

```bash
uvicorn app.main:app --reload
```

API будет доступен по адресу: `http://localhost:8000`

Документация API (Swagger): `http://localhost:8000/docs`

## API Endpoints

### Лекции

- `GET /lectures` - Получить список всех лекций
- `GET /lectures/{id}` - Получить конкретную лекцию
- `POST /lectures` - Создать новую лекцию
- `PUT /lectures/{id}` - Обновить лекцию
- `DELETE /lectures/{id}` - Удалить лекцию

### Тесты

- `GET /tests` - Получить список всех тестов
- `GET /tests/{id}` - Получить тест с вопросами
- `POST /tests/result` - Отправить результаты теста

### Видео

- `GET /videos` - Получить список всех видео
- `GET /videos/{id}` - Получить конкретное видео
- `POST /videos` - Создать новое видео

### Компилятор

- `POST /compiler/run` - Выполнить Python код

**Пример запроса:**
```json
{
  "code": "print('Hello, World!')"
}
```

**Пример ответа:**
```json
{
  "output": "Hello, World!\n",
  "error": null
}
```

## База данных

При первом запуске автоматически создается база данных SQLite (`python_course.db`) и заполняется начальными данными:

- 10 лекций
- 10 тестов (по одному на каждую лекцию)
- 10 видеолекций

## Структура проекта

```
backend/
├── app/
│   ├── main.py          # Точка входа приложения
│   ├── config.py         # Конфигурация
│   ├── database.py       # Настройка БД
│   ├── models/          # SQLAlchemy модели
│   ├── schemas/         # Pydantic схемы
│   ├── routers/         # API роутеры
│   ├── services/         # Бизнес-логика
│   └── utils/           # Утилиты (автозаполнение БД)
├── requirements.txt
└── README.md
```

## Безопасность компилятора

Компилятор Python работает в безопасном окружении с ограничениями:

- Запрещены опасные модули: `os`, `subprocess`, `socket`, `sys`, `pathlib` и др.
- Запрещены опасные функции: `eval`, `exec`, `open`, `__import__` и др.
- Ограничение времени выполнения: 2 секунды
- Выполнение в изолированном окружении


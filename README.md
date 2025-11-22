# Python Course - Образовательная платформа

Веб-платформа для обучения программированию на Python с лекциями, тестами, видеоматериалами и встроенным онлайн-компилятором.

## 🚀 Быстрый старт

### Backend

1. Перейдите в директорию `backend/`
2. Создайте виртуальное окружение:
   ```bash
   python -m venv venv
   ```
3. Активируйте виртуальное окружение:
   - Windows: `venv\Scripts\activate`
   - Linux/Mac: `source venv/bin/activate`
4. Установите зависимости:
   ```bash
   pip install -r requirements.txt
   ```
5. Запустите сервер:
   ```bash
   uvicorn app.main:app --reload
   ```

Backend будет доступен по адресу: `http://localhost:8000`

### Frontend

1. Перейдите в директорию `frontend/`
2. Установите зависимости:
   ```bash
   npm install
   ```
3. Запустите сервер разработки:
   ```bash
   npm run dev
   ```

Frontend будет доступен по адресу: `http://localhost:5173`

## 📁 Структура проекта

```
python-course/
├── backend/              # Backend на FastAPI
│   ├── app/
│   │   ├── main.py      # Точка входа
│   │   ├── config.py    # Конфигурация
│   │   ├── database.py  # Настройка БД
│   │   ├── models/      # SQLAlchemy модели
│   │   ├── schemas/     # Pydantic схемы
│   │   ├── routers/     # API роутеры
│   │   ├── services/    # Бизнес-логика
│   │   └── utils/       # Утилиты
│   ├── requirements.txt
│   └── README.md
│
└── frontend/            # Frontend на React + Vite
    ├── src/
    │   ├── components/  # Компоненты
    │   ├── pages/       # Страницы
    │   └── App.jsx      # Главный компонент
    ├── package.json
    └── README.md
```

## ✨ Функциональность

- **Лекции** - 10 подробных лекций по основам Python
- **Тесты** - 10 интерактивных тестов с вопросами разных типов
- **Видеолекции** - Видеоматериалы для лучшего понимания
- **Онлайн-компилятор** - Выполнение Python кода прямо в браузере с безопасным sandbox

## 🛠 Технологии

### Backend
- Python 3.10+
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic

### Frontend
- React 18
- Vite
- React Router
- Axios
- CodeMirror 6

## 📚 Документация

Подробная документация доступна в README файлах:
- [Backend README](backend/README.md)
- [Frontend README](frontend/README.md)

API документация (Swagger): `http://localhost:8000/docs`

## 🔒 Безопасность

Компилятор Python работает в безопасном окружении с ограничениями:
- Запрещены опасные модули (os, subprocess, socket и др.)
- Запрещены опасные функции (eval, exec, open и др.)
- Ограничение времени выполнения
- Выполнение в изолированном окружении

## 📝 Лицензия

Этот проект создан в образовательных целях.


# Python Course - Frontend

Frontend часть образовательной платформы для изучения Python.

## Технологии

- React 18
- Vite
- React Router
- Axios
- CodeMirror 6

## Установка

Установите зависимости:

```bash
npm install
```

## Запуск

Запустите сервер разработки:

```bash
npm run dev
```

Приложение будет доступно по адресу: `http://localhost:5173`

## Сборка для продакшена

```bash
npm run build
```

Собранные файлы будут в директории `dist/`

## Структура проекта

```
frontend/
├── src/
│   ├── components/      # Переиспользуемые компоненты
│   │   ├── Layout.jsx
│   │   └── Layout.css
│   ├── pages/           # Страницы приложения
│   │   ├── Home.jsx
│   │   ├── Lectures.jsx
│   │   ├── LectureDetail.jsx
│   │   ├── Tests.jsx
│   │   ├── TestDetail.jsx
│   │   ├── Videos.jsx
│   │   └── Compiler.jsx
│   ├── App.jsx          # Главный компонент
│   ├── main.jsx         # Точка входа
│   └── index.css        # Глобальные стили
├── index.html
├── vite.config.js
├── package.json
└── README.md
```

## Страницы

- **Главная** (`/`) - Обзор платформы и навигация
- **Лекции** (`/lectures`) - Список всех лекций
- **Детали лекции** (`/lectures/:id`) - Подробная информация о лекции
- **Тесты** (`/tests`) - Список всех тестов
- **Прохождение теста** (`/tests/:id`) - Интерактивный тест
- **Видео** (`/videos`) - Список видеолекций
- **Компилятор** (`/compiler`) - Онлайн-компилятор Python

## API

Frontend взаимодействует с Backend API по адресу: `http://localhost:8000`

Убедитесь, что Backend сервер запущен перед запуском Frontend.

## Адаптивность

Приложение полностью адаптивно и корректно отображается на:
- Десктопах
- Планшетах
- Мобильных устройствах


from sqlalchemy.orm import Session
from app.database import Base, engine
from app.models.lecture import Lecture
from app.models.test import Test, TestResult
from app.models.video import Video


# Данные для автозаполнения
LECTURES_DATA = [
    {
        "title": "Введение в Python",
        "content": """
# Введение в Python

Python — это высокоуровневый язык программирования общего назначения. Он был создан Гвидо ван Россумом и впервые выпущен в 1991 году.

## Основные особенности Python:

1. **Простота синтаксиса** — код легко читается и пишется
2. **Интерпретируемость** — код выполняется без компиляции
3. **Динамическая типизация** — типы определяются во время выполнения
4. **Кроссплатформенность** — работает на Windows, Linux, macOS

## Первая программа:

```python
print("Hello, World!")
```

Это классическая первая программа, которая выводит приветствие на экран.
        """,
        "video_url": None
    },
    {
        "title": "Переменные и типы данных",
        "content": """
# Переменные и типы данных

В Python переменные создаются простым присваиванием значения.

## Основные типы данных:

### Числа
- **int** — целые числа: `42`, `-10`
- **float** — числа с плавающей точкой: `3.14`, `-0.5`

### Строки
- **str** — текстовые данные: `"Hello"`, `'World'`

### Логические значения
- **bool** — `True` или `False`

### Примеры:

```python
name = "Python"
age = 30
price = 99.99
is_active = True

print(type(name))  # <class 'str'>
print(type(age))   # <class 'int'>
```
        """,
        "video_url": None
    },
    {
        "title": "Списки и словари",
        "content": """
# Списки и словари

## Списки (List)

Списки — это упорядоченные коллекции элементов.

```python
fruits = ["apple", "banana", "orange"]
numbers = [1, 2, 3, 4, 5]

# Доступ по индексу
print(fruits[0])  # apple

# Добавление элементов
fruits.append("grape")

# Длина списка
print(len(fruits))  # 4
```

## Словари (Dict)

Словари хранят пары ключ-значение.

```python
person = {
    "name": "Иван",
    "age": 25,
    "city": "Москва"
}

# Доступ по ключу
print(person["name"])  # Иван

# Добавление элемента
person["email"] = "ivan@example.com"
```
        """,
        "video_url": None
    },
    {
        "title": "Условные операторы",
        "content": """
# Условные операторы

Условные операторы позволяют выполнять код в зависимости от условий.

## if-elif-else

```python
age = 18

if age < 18:
    print("Несовершеннолетний")
elif age < 65:
    print("Взрослый")
else:
    print("Пенсионер")
```

## Логические операторы

- `and` — логическое И
- `or` — логическое ИЛИ
- `not` — логическое НЕ

```python
x = 10
y = 20

if x > 5 and y > 15:
    print("Оба условия истинны")
```
        """,
        "video_url": None
    },
    {
        "title": "Циклы",
        "content": """
# Циклы

Циклы позволяют повторять выполнение кода.

## Цикл for

```python
# Перебор элементов списка
fruits = ["apple", "banana", "orange"]
for fruit in fruits:
    print(fruit)

# Цикл с range
for i in range(5):
    print(i)  # 0, 1, 2, 3, 4
```

## Цикл while

```python
count = 0
while count < 5:
    print(count)
    count += 1
```

## Управление циклами

- `break` — выход из цикла
- `continue` — переход к следующей итерации
        """,
        "video_url": None
    },
    {
        "title": "Функции",
        "content": """
# Функции

Функции позволяют группировать код для повторного использования.

## Определение функции

```python
def greet(name):
    return f"Привет, {name}!"

print(greet("Мир"))  # Привет, Мир!
```

## Параметры по умолчанию

```python
def power(x, n=2):
    return x ** n

print(power(5))    # 25
print(power(5, 3)) # 125
```

## Лямбда-функции

```python
square = lambda x: x ** 2
print(square(5))  # 25
```
        """,
        "video_url": None
    },
    {
        "title": "Работа с файлами",
        "content": """
# Работа с файлами

## Чтение файла

```python
# Чтение всего файла
with open("file.txt", "r", encoding="utf-8") as f:
    content = f.read()

# Чтение построчно
with open("file.txt", "r", encoding="utf-8") as f:
    for line in f:
        print(line)
```

## Запись в файл

```python
with open("output.txt", "w", encoding="utf-8") as f:
    f.write("Привет, мир!")
```

## Режимы открытия

- `"r"` — чтение
- `"w"` — запись (перезапись)
- `"a"` — добавление
        """,
        "video_url": None
    },
    {
        "title": "Обработка исключений",
        "content": """
# Обработка исключений

Исключения позволяют обрабатывать ошибки в программе.

## try-except

```python
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Деление на ноль!")

# Обработка нескольких исключений
try:
    value = int(input("Введите число: "))
except ValueError:
    print("Это не число!")
except Exception as e:
    print(f"Произошла ошибка: {e}")
```

## finally

```python
try:
    file = open("data.txt")
    # работа с файлом
except FileNotFoundError:
    print("Файл не найден")
finally:
    file.close()  # всегда выполнится
```
        """,
        "video_url": None
    },
    {
        "title": "Классы и объекты",
        "content": """
# Классы и объекты

Классы — это шаблоны для создания объектов.

## Определение класса

```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def introduce(self):
        return f"Меня зовут {self.name}, мне {self.age} лет"

# Создание объекта
person = Person("Иван", 25)
print(person.introduce())
```

## Наследование

```python
class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id
```
        """,
        "video_url": None
    },
    {
        "title": "Модули и пакеты",
        "content": """
# Модули и пакеты

Модули позволяют организовывать код в отдельные файлы.

## Импорт модуля

```python
import math
print(math.pi)  # 3.141592653589793

# Импорт конкретной функции
from math import sqrt
print(sqrt(16))  # 4.0

# Импорт с псевдонимом
import datetime as dt
now = dt.datetime.now()
```

## Создание собственного модуля

Создайте файл `my_module.py`:

```python
def greet(name):
    return f"Привет, {name}!"
```

Использование:

```python
import my_module
print(my_module.greet("Мир"))
```
        """,
        "video_url": None
    }
]

TESTS_DATA = [
    {
        "title": "Тест: Введение в Python",
        "lecture_id": 1,
        "questions": [
            {
                "id": 1,
                "text": "В каком году был создан Python?",
                "type": "single",
                "options": ["1989", "1991", "1995", "2000"],
                "correct_answer": 1
            },
            {
                "id": 2,
                "text": "Python — это компилируемый язык?",
                "type": "true_false",
                "options": ["Да", "Нет"],
                "correct_answer": False
            },
            {
                "id": 3,
                "text": "Какие особенности есть у Python?",
                "type": "multiple",
                "options": ["Простой синтаксис", "Динамическая типизация", "Низкоуровневый", "Кроссплатформенность"],
                "correct_answer": [0, 1, 3]
            }
        ]
    },
    {
        "title": "Тест: Переменные и типы данных",
        "lecture_id": 2,
        "questions": [
            {
                "id": 1,
                "text": "Какой тип данных у значения 3.14?",
                "type": "single",
                "options": ["int", "float", "str", "bool"],
                "correct_answer": 1
            },
            {
                "id": 2,
                "text": "Какие из перечисленных являются типами данных в Python?",
                "type": "multiple",
                "options": ["int", "float", "string", "bool"],
                "correct_answer": [0, 1, 3]
            },
            {
                "id": 3,
                "text": "Переменная может менять тип в Python?",
                "type": "true_false",
                "options": ["Да", "Нет"],
                "correct_answer": True
            }
        ]
    },
    {
        "title": "Тест: Списки и словари",
        "lecture_id": 3,
        "questions": [
            {
                "id": 1,
                "text": "Как получить первый элемент списка?",
                "type": "single",
                "options": ["list[0]", "list[1]", "list.first()", "list.get(0)"],
                "correct_answer": 0
            },
            {
                "id": 2,
                "text": "Как добавить элемент в список?",
                "type": "single",
                "options": ["list.add()", "list.append()", "list.insert()", "list.push()"],
                "correct_answer": 1
            },
            {
                "id": 3,
                "text": "Словари хранят данные в формате ключ-значение?",
                "type": "true_false",
                "options": ["Да", "Нет"],
                "correct_answer": True
            }
        ]
    },
    {
        "title": "Тест: Условные операторы",
        "lecture_id": 4,
        "questions": [
            {
                "id": 1,
                "text": "Какой оператор используется для логического И?",
                "type": "single",
                "options": ["&", "and", "&&", "AND"],
                "correct_answer": 1
            },
            {
                "id": 2,
                "text": "Сколько блоков elif можно использовать?",
                "type": "single",
                "options": ["Один", "Два", "Неограниченно", "Три"],
                "correct_answer": 2
            }
        ]
    },
    {
        "title": "Тест: Циклы",
        "lecture_id": 5,
        "questions": [
            {
                "id": 1,
                "text": "Что выведет код: for i in range(3): print(i)",
                "type": "single",
                "options": ["0 1 2", "1 2 3", "0 1 2 3", "Ничего"],
                "correct_answer": 0
            },
            {
                "id": 2,
                "text": "Какой оператор прерывает выполнение цикла?",
                "type": "single",
                "options": ["stop", "break", "exit", "return"],
                "correct_answer": 1
            }
        ]
    },
    {
        "title": "Тест: Функции",
        "lecture_id": 6,
        "questions": [
            {
                "id": 1,
                "text": "Как объявить функцию в Python?",
                "type": "single",
                "options": ["function name():", "def name():", "func name():", "function name():"],
                "correct_answer": 1
            },
            {
                "id": 2,
                "text": "Можно ли задать параметры по умолчанию?",
                "type": "true_false",
                "options": ["Да", "Нет"],
                "correct_answer": True
            }
        ]
    },
    {
        "title": "Тест: Работа с файлами",
        "lecture_id": 7,
        "questions": [
            {
                "id": 1,
                "text": "Какой режим открывает файл для чтения?",
                "type": "single",
                "options": ["'r'", "'w'", "'a'", "'x'"],
                "correct_answer": 0
            },
            {
                "id": 2,
                "text": "Зачем используется конструкция 'with'?",
                "type": "single",
                "options": ["Для красоты", "Автоматическое закрытие файла", "Для скорости", "Не обязательно"],
                "correct_answer": 1
            }
        ]
    },
    {
        "title": "Тест: Обработка исключений",
        "lecture_id": 8,
        "questions": [
            {
                "id": 1,
                "text": "Какой блок обрабатывает ошибки?",
                "type": "single",
                "options": ["try", "except", "catch", "error"],
                "correct_answer": 1
            },
            {
                "id": 2,
                "text": "Блок finally выполняется всегда?",
                "type": "true_false",
                "options": ["Да", "Нет"],
                "correct_answer": True
            }
        ]
    },
    {
        "title": "Тест: Классы и объекты",
        "lecture_id": 9,
        "questions": [
            {
                "id": 1,
                "text": "Как называется метод инициализации класса?",
                "type": "single",
                "options": ["__init__", "__new__", "__start__", "constructor"],
                "correct_answer": 0
            },
            {
                "id": 2,
                "text": "Python поддерживает множественное наследование?",
                "type": "true_false",
                "options": ["Да", "Нет"],
                "correct_answer": True
            }
        ]
    },
    {
        "title": "Тест: Модули и пакеты",
        "lecture_id": 10,
        "questions": [
            {
                "id": 1,
                "text": "Как импортировать модуль math?",
                "type": "single",
                "options": ["import math", "from math import", "include math", "require math"],
                "correct_answer": 0
            },
            {
                "id": 2,
                "text": "Можно ли создать собственный модуль?",
                "type": "true_false",
                "options": ["Да", "Нет"],
                "correct_answer": True
            }
        ]
    }
]


def init_db(db: Session):
    """Инициализирует базу данных начальными данными"""
    # Создаем таблицы
    Base.metadata.create_all(bind=engine)
    
    # Проверяем, есть ли уже лекции
    existing_lectures = db.query(Lecture).count()
    if existing_lectures > 0:
        print("База данных уже заполнена. Обновляем видео на YouTube ссылки...")
        # Обновляем существующие видео на YouTube
        update_existing_videos(db)
        return
    
    print("Начинаем заполнение базы данных...")
    
    # Создаем лекции
    for lecture_data in LECTURES_DATA:
        lecture = Lecture(**lecture_data)
        db.add(lecture)
    
    db.commit()
    print(f"Создано {len(LECTURES_DATA)} лекций")
    
    # Создаем тесты
    for test_data in TESTS_DATA:
        test = Test(
            title=test_data["title"],
            lecture_id=test_data["lecture_id"],
            questions=test_data["questions"]
        )
        db.add(test)
    
    db.commit()
    print(f"Создано {len(TESTS_DATA)} тестов")
    
    # Создаем видео с реальными YouTube ссылками
    create_youtube_videos(db)
    
    print("База данных успешно инициализирована!")


def get_youtube_video_urls():
    """Возвращает список реальных YouTube ссылок для видеолекций"""
    return [
        "https://www.youtube.com/watch?v=kqtD5dpn9C8",  # Python для начинающих - полный курс (freeCodeCamp, 4.5 часа)
        "https://www.youtube.com/watch?v=ZDa-Z5JzLYM",  # Python Classes - Object Oriented Programming (Corey Schafer)
        "https://www.youtube.com/watch?v=HGOBQPFzWmo",  # Python Lists, Tuples, and Dictionaries (Corey Schafer)
        "https://www.youtube.com/watch?v=DZwmZ8Usvnk",  # Python If Else Statements (Programming with Mosh)
        "https://www.youtube.com/watch?v=6iF8Xa7hdNk",  # Python Loops Tutorial (Corey Schafer)
        "https://www.youtube.com/watch?v=NSbOtYzIQI0",  # Python Functions (Corey Schafer)
        "https://www.youtube.com/watch?v=Uh2ebFW8OYM",  # Python File Handling (Corey Schafer)
        "https://www.youtube.com/watch?v=NIWwJbo-9_8",  # Python Exception Handling (Corey Schafer)
        "https://www.youtube.com/watch?v=ZDa-Z5JzLYM",  # Python OOP Tutorial - Classes and Objects (Corey Schafer)
        "https://www.youtube.com/watch?v=CqvZ3vGoGs0",  # Python Modules and Packages (Corey Schafer)
    ]


def create_youtube_videos(db: Session):
    """Создает или обновляет видео с YouTube ссылками"""
    video_urls = get_youtube_video_urls()
    
    # Названия для видеолекций
    video_titles = [
        "Введение в Python",
        "Переменные и типы данных",
        "Списки и словари",
        "Условные операторы",
        "Циклы в Python",
        "Функции в Python",
        "Работа с файлами",
        "Обработка исключений",
        "Классы и объекты",
        "Модули и пакеты",
    ]
    
    for i in range(1, 11):
        youtube_url = video_urls[i-1] if i <= len(video_urls) else "https://www.youtube.com/watch?v=kqtD5dpn9C8"
        video_title = video_titles[i-1] if i <= len(video_titles) else f"Видеолекция {i}"
        
        # Проверяем, существует ли уже видео
        existing_video = db.query(Video).filter(Video.lecture_id == i).first()
        
        if existing_video:
            # Обновляем существующее видео
            existing_video.url = youtube_url
            existing_video.title = f"Видеолекция {i}: {video_title}"
            existing_video.description = f"Видеолекция по теме: {LECTURES_DATA[i-1]['title']}"
        else:
            # Создаем новое видео
            video = Video(
                title=f"Видеолекция {i}: {video_title}",
                url=youtube_url,
                lecture_id=i,
                description=f"Видеолекция по теме: {LECTURES_DATA[i-1]['title']}"
            )
            db.add(video)
        
        # Также обновляем video_url в лекции
        lecture = db.query(Lecture).filter(Lecture.id == i).first()
        if lecture:
            lecture.video_url = youtube_url
    
    db.commit()
    print(f"Обновлено/создано 10 видеолекций с YouTube ссылками")


def update_existing_videos(db: Session):
    """Обновляет существующие видео на YouTube ссылки"""
    video_urls = get_youtube_video_urls()
    
    # Названия для видеолекций
    video_titles = [
        "Введение в Python",
        "Переменные и типы данных",
        "Списки и словари",
        "Условные операторы",
        "Циклы в Python",
        "Функции в Python",
        "Работа с файлами",
        "Обработка исключений",
        "Классы и объекты",
        "Модули и пакеты",
    ]
    
    # Обновляем видео по lecture_id
    for i in range(1, 11):
        if i <= len(video_urls):
            youtube_url = video_urls[i-1]
            video_title = video_titles[i-1] if i <= len(video_titles) else f"Видеолекция {i}"
            
            # Обновляем видео
            video = db.query(Video).filter(Video.lecture_id == i).first()
            if video:
                video.url = youtube_url
                video.title = f"Видеолекция {i}: {video_title}"
                print(f"Обновлено видео {i}: {video.title}")
            else:
                # Создаем новое видео, если его нет
                video = Video(
                    title=f"Видеолекция {i}: {video_title}",
                    url=youtube_url,
                    lecture_id=i,
                    description=f"Видеолекция по теме: {LECTURES_DATA[i-1]['title']}"
                )
                db.add(video)
                print(f"Создано видео {i}: {video.title}")
            
            # Обновляем video_url в лекции
            lecture = db.query(Lecture).filter(Lecture.id == i).first()
            if lecture:
                lecture.video_url = youtube_url
    
    db.commit()
    print(f"Все видео обновлены на YouTube ссылки")


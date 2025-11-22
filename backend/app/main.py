from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import SessionLocal, engine
from app.routers import lectures, tests, videos, compiler
from app.utils.initializer import init_db

app = FastAPI(
    title="Course.py API",
    description="API для образовательной платформы Course.py",
    version="1.0.0"
)

# Настройка CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],  # Vite default port
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Подключение роутеров
app.include_router(lectures.router)
app.include_router(tests.router)
app.include_router(videos.router)
app.include_router(compiler.router)


@app.on_event("startup")
async def startup_event():
    """Инициализация базы данных при запуске"""
    db = SessionLocal()
    try:
        init_db(db)
    finally:
        db.close()


@app.get("/")
def root():
    """Корневой endpoint"""
    return {
        "message": "Добро пожаловать в Course.py API",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/health")
def health_check():
    """Проверка здоровья API"""
    return {"status": "ok"}


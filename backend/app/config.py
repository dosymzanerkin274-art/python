from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str = "sqlite:///./python_course.db"
    app_name: str = "Python Course API"
    debug: bool = True
    
    class Config:
        env_file = ".env"


settings = Settings()


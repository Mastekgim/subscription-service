import os


class Settings:
    APP_NAME: str = os.getenv("APP_NAME", "subscription-service")
    DB_NAME: str = os.getenv("DB_NAME", "assignmentdb")

    # Для MongoDB Atlas используем URI из переменных окружения
    MONGO_URI: str = os.getenv(
        "MONGO_URI",
        "mongodb://localhost:27017/?replicaSet=rs0"  # fallback для локальной разработки
    )

    JWT_SECRET: str = os.getenv("JWT_SECRET", "change_me_in_production")
    JWT_ALG: str = os.getenv("JWT_ALG", "HS256")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "60"))


settings = Settings()

from fastapi import FastAPI
from sqlalchemy import text

from database.session import engine


app = FastAPI(
    title="E-SHARRI API",
    description="Platforma elektronike e Komunës së Dragashit",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Miresevini ne E-SHARRI API!"
    }


@app.get("/health")
def health():
    return {
        "status": "Backend is running"
    }


@app.get("/health/database")
def database_health():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "Database connection successful"
        }

    except Exception as error:
        return {
            "status": "Database connection failed",
            "detail": str(error)
        }

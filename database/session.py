
import os

from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine, URL


# Leximi i konfigurimeve nga .env
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


# Konfigurimi i MySQL
DATABASE_URL = URL.create(
    drivername="mysql+pymysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD", ""),
    host=os.getenv("DB_HOST", "localhost"),
    port=int(os.getenv("DB_PORT", "3306")),
    database=os.getenv("DB_NAME")
)


# Krijimi i engine
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)


# Krijimi i session
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

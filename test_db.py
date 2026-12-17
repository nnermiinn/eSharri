
import sys
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parent / "backend")
)

from app.data_access.connection import engine, Base
from app.data_access import models

try:
    Base.metadata.create_all(bind=engine)
    print("Tabelat u krijuan me sukses ne MySQL!")

except Exception as error:
    print("Gabim gjate krijimit te tabelave:", error)

from pathlib import Path
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker


ROOT = Path(__file__).resolve().parent
MODE = os.environ.get("KBO_MODE", "test")
if MODE not in ("test", "full"):
    raise ValueError("KBO_MODE doit être test ou full")

DATA_DIR = ROOT / ("data_echantillon" if MODE == "test" else "data")
DB_PATH = ROOT / ("kbo_test.db" if MODE == "test" else "kbo.db")

engine = create_engine(
    f"sqlite:///{DB_PATH}"
)
Base = declarative_base()
Session = sessionmaker(bind=engine)

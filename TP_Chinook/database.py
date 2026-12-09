from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

engine = create_engine(
    f"sqlite:///{Path(__file__).parent / 'chinook.db'}"
)

Base = declarative_base()
Session = sessionmaker(bind=engine)

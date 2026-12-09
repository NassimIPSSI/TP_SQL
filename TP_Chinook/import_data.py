import csv
from pathlib import Path
from decimal import Decimal
from sqlalchemy import Integer, Numeric, select, func
from database import Base, engine, Session
from models import Artist, Album, Genre, Track, Playlist, PlaylistTrack, InvoiceLine

DATA = Path(__file__).parent / 'data'


def import_data():
    Base.metadata.create_all(engine)
    with Session.begin() as session:
        for model in (Artist, Album, Genre, Track, Playlist, PlaylistTrack, InvoiceLine):
            if session.scalar(select(func.count()).select_from(model)) > 0:
                continue
            with (DATA / f'{model.__tablename__}.csv').open(encoding='utf-8-sig', newline='') as file:
                for row in csv.DictReader(file):
                    for column in model.__table__.columns:
                        value = row[column.name]
                        if value == '':
                            row[column.name] = None
                        elif isinstance(column.type, Integer):
                            row[column.name] = int(value)
                        elif isinstance(column.type, Numeric):
                            row[column.name] = Decimal(value)
                    session.add(model(**row))
            session.flush()


if __name__ == '__main__':
    import_data()
    print('Import terminé.')

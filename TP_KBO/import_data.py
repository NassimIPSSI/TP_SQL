import csv
import re
from datetime import datetime
from sqlalchemy import insert, delete, Date
from database import DATA_DIR, Base, engine, Session
from models import (Enterprise, Establishment, Branch, Address, Denomination,
                    Contact, Code, Activity, Meta, ImportedFile)
BATCH_SIZE = 10000
MODELS = [Enterprise, Establishment, Branch, Address, Denomination, Contact, Code, Meta, Activity]

def normalize(name):
    return re.sub(r'([a-z0-9])([A-Z])', r'\1_\2', name).lower()

def import_csv(model, path):
    signature = f'{path.stat().st_size}:{path.stat().st_mtime_ns}'
    with Session.begin() as session:
        previous = session.get(ImportedFile, model.__tablename__)
        if previous and previous.signature == signature:
            print(f'{path.name} : déjà importé')
            return
        session.execute(delete(model))
        columns = {c.name: c for c in model.__table__.columns}
        with path.open(encoding='utf-8-sig', newline='') as file:
            reader = csv.DictReader(file)
            headers = {h: normalize(h) for h in reader.fieldnames}
            expected = set(columns) - ({'id'} if model in (Activity, Address, Contact, Denomination) else set())
            if expected != set(headers.values()):
                raise ValueError(f'{path.name}: colonnes attendues {expected}, reçues {headers}')
            batch = []
            count = 0
            for row in reader:
                values = {}
                for header, key in headers.items():
                    value = row[header] or None
                    if value and isinstance(columns[key].type, Date):
                        value = datetime.strptime(value, '%d-%m-%Y').date()
                    values[key] = value
                batch.append(values)
                if len(batch) >= BATCH_SIZE:
                    session.execute(insert(model.__table__), batch)
                    count += len(batch)
                    batch.clear()
                    if count % 100000 == 0:
                        print(f"{path.name}: {count:,} lignes en cours", flush=True)
            if batch:
                session.execute(insert(model.__table__), batch)
                count += len(batch)
        session.merge(ImportedFile(name=model.__tablename__, signature=signature))
    print(f'{path.name} : {count:,} lignes importées', flush=True)

def prepare_database():
    for model in MODELS:
        if model not in (Branch, Meta) and not (DATA_DIR / f"{model.__tablename__}.csv").is_file():
            raise FileNotFoundError(DATA_DIR / f"{model.__tablename__}.csv")
    Base.metadata.create_all(engine)
    for model in MODELS:
        path = DATA_DIR / f'{model.__tablename__}.csv'
        if path.exists():
            import_csv(model, path)
        else:
            with Session() as session:
                if not session.get(ImportedFile, model.__tablename__):
                    if model in (Activity, Branch, Meta):
                        print(f'{path.name} : absent')
                    else:
                        raise FileNotFoundError(path)

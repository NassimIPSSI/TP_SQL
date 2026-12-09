from datetime import date
from sqlalchemy import select, func, and_, exists
from models import Enterprise, Address, Denomination, Contact, Establishment, Code, Activity, ImportedFile

def exercice_1(session):
    return session.execute(
        select(Enterprise.enterprise_number, Denomination.denomination)
        .join(Address, Address.entity_number == Enterprise.enterprise_number)
        .join(Denomination, Denomination.entity_number == Enterprise.enterprise_number)
        .where(Address.type_of_address == 'REGO', Address.municipality_fr == 'Bruxelles',
               Address.date_striking_off.is_(None), Denomination.language == '1',
               Denomination.type_of_denomination == '001')
        .distinct().order_by(Denomination.denomination)
    ).all()

def exercice_2(session):
    today = date.today()
    try:
        cutoff = today.replace(year=today.year - 100)
    except ValueError:
        cutoff = today.replace(year=today.year - 100, day=28)
    phone = exists(select(Contact.id).where(
        Contact.entity_number == Enterprise.enterprise_number,
        Contact.entity_contact == 'ENT', Contact.contact_type == 'TEL',
        Contact.value.is_not(None), func.trim(Contact.value) != ''))
    return session.execute(
        select(Enterprise.enterprise_number, Enterprise.start_date)
        .where(Enterprise.status == 'AC', Enterprise.start_date < cutoff, ~phone)
        .order_by(Enterprise.start_date)
    ).all()

def exercice_3(session):
    count = func.count(Establishment.establishment_number)
    return session.execute(
        select(Enterprise.enterprise_number, count.label('nombre'))
        .join(Enterprise.establishments)
        .group_by(Enterprise.enterprise_number)
        .order_by(count.desc(), Enterprise.enterprise_number).limit(10)
    ).all()

def exercice_4(session):
    count = func.count(Enterprise.enterprise_number)
    return session.execute(
        select(Code.description, count.label('nombre'))
        .select_from(Enterprise)
        .join(Code, and_(Code.code == Enterprise.juridical_form,
                         Code.category == 'JuridicalForm', Code.language == 'FR'))
        .where(Enterprise.status == 'AC')
        .group_by(Code.code, Code.description).order_by(count.desc())
    ).all()

def restaurant_code(session):
    return session.execute(select(Code.code).where(
        Code.category == 'Nace2025', Code.language == 'FR',
        Code.description == 'Restauration à service complet')).scalar_one()

def restaurant_query(code):
    return (select(Enterprise.enterprise_number)
            .join(Activity, Activity.entity_number == Enterprise.enterprise_number)
            .where(Activity.classification == 'MAIN', Activity.nace_version == '2025',
                   Activity.nace_code == code).distinct())

def exercice_5(session):
    code = restaurant_code(session)
    print(f'Code NACE 2025 : {code}')
    if not session.get(ImportedFile, 'activity'):
        return None
    return session.execute(restaurant_query(code)).all()

def exercice_6(session):
    if not session.get(ImportedFile, 'activity'):
        return None
    query = restaurant_query(restaurant_code(session))
    connection = session.connection()
    sql = str(query.compile(dialect=connection.dialect, compile_kwargs={'literal_binds': True}))
    connection.exec_driver_sql('DROP INDEX IF EXISTS ix_activity_nace_code')
    before = connection.exec_driver_sql('EXPLAIN QUERY PLAN ' + sql).all()
    connection.exec_driver_sql('CREATE INDEX ix_activity_nace_code ON activity (nace_code)')
    after = connection.exec_driver_sql('EXPLAIN QUERY PLAN ' + sql).all()
    session.commit()
    return [('Avant', before), ('Après', after)]

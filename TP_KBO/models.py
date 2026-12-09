from sqlalchemy import Column, String, Integer, Date, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Enterprise(Base):
    __tablename__ = 'enterprise'
    enterprise_number = Column(String, primary_key=True)
    status = Column(String)
    juridical_situation = Column(String)
    type_of_enterprise = Column(String)
    juridical_form = Column(String)
    juridical_form_cac = Column(String)
    start_date = Column(Date)
    establishments = relationship('Establishment', back_populates='enterprise')
    branches = relationship('Branch', back_populates='enterprise')


class Establishment(Base):
    __tablename__ = 'establishment'
    establishment_number = Column(String, primary_key=True)
    start_date = Column(Date)
    enterprise_number = Column(String, ForeignKey('enterprise.enterprise_number'), index=True)
    enterprise = relationship('Enterprise', back_populates='establishments')


class Branch(Base):
    __tablename__ = 'branch'
    id = Column(String, primary_key=True)
    start_date = Column(Date)
    enterprise_number = Column(String, ForeignKey('enterprise.enterprise_number'), index=True)
    enterprise = relationship('Enterprise', back_populates='branches')


class Address(Base):
    __tablename__ = 'address'
    id = Column(Integer, primary_key=True)
    entity_number = Column(String, index=True)
    type_of_address = Column(String)
    country_nl = Column(String)
    country_fr = Column(String)
    zipcode = Column(String)
    municipality_nl = Column(String)
    municipality_fr = Column(String)
    street_nl = Column(String)
    street_fr = Column(String)
    house_number = Column(String)
    box = Column(String)
    extra_address_info = Column(String)
    date_striking_off = Column(Date)


class Denomination(Base):
    __tablename__ = 'denomination'
    id = Column(Integer, primary_key=True)
    entity_number = Column(String, index=True)
    language = Column(String)
    type_of_denomination = Column(String)
    denomination = Column(String)


class Contact(Base):
    __tablename__ = 'contact'
    id = Column(Integer, primary_key=True)
    entity_number = Column(String, index=True)
    entity_contact = Column(String)
    contact_type = Column(String)
    value = Column(String)


class Code(Base):
    __tablename__ = 'code'
    category = Column(String, primary_key=True)
    code = Column(String, primary_key=True)
    language = Column(String, primary_key=True)
    description = Column(String)


class Meta(Base):
    __tablename__ = 'meta'
    variable = Column(String, primary_key=True)
    value = Column(String)


class Activity(Base):
    __tablename__ = 'activity'
    id = Column(Integer, primary_key=True)
    entity_number = Column(String)
    activity_group = Column(String)
    nace_version = Column(String)
    nace_code = Column(String)
    classification = Column(String)


class ImportedFile(Base):
    __tablename__ = 'imported_file'
    name = Column(String, primary_key=True)
    signature = Column(String)

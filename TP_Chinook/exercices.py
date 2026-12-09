from sqlalchemy import select, func
from models import Artist, Album, Genre, Track, Playlist, InvoiceLine


def exercice_1(session):
    return session.execute(select(Artist.name).order_by(Artist.name)).all()

def exercice_2(session):
    return session.execute(select(Artist.name).where(Artist.name.like('A%')).order_by(Artist.name)).all()

def exercice_3(session):
    duree = Track.milliseconds / 60000.0
    return session.execute(select(Track.name, func.round(duree, 2)).order_by(duree.desc()).limit(10)).all()


def exercice_4(session):
    nombre = func.count(Track.track_id)
    return session.execute(select(Genre.name, nombre).outerjoin(Genre.tracks).group_by(Genre.genre_id, Genre.name).order_by(nombre.desc())).all()

def exercice_5(session):
    return session.scalar(select(func.round(func.avg(Track.milliseconds) / 60000.0, 2)))


def exercice_6(session):
    return session.execute(select(Album.title).join(Album.artist).where(Artist.name == 'Queen')).all()


def exercice_7(session):
    nombre = func.count(Album.album_id)
    return session.execute(select(Artist.name, nombre).join(Artist.albums).group_by(Artist.artist_id, Artist.name).order_by(nombre.desc(), Artist.name).limit(10)).all()


def exercice_8(session):
    duree = func.sum(Track.milliseconds) / 60000.0
    return session.execute(select(Album.title, func.round(duree, 2)).join(Album.tracks).group_by(Album.album_id, Album.title).order_by(duree.desc()).limit(5)).all()


def exercice_9(session):
    return session.scalar(select(func.count(Track.track_id)).select_from(Track).join(Track.album).join(Album.artist).where(Artist.name == 'Iron Maiden'))


def exercice_10(session):
    return session.execute(select(Track.name).select_from(Playlist).join(Playlist.tracks).where(Playlist.name == 'Brazilian Music')).all()

def exercice_11(session):
    revenu = func.sum(InvoiceLine.unit_price * InvoiceLine.quantity)
    return session.execute(select(Genre.name, revenu).join(Genre.tracks).join(Track.invoice_lines).group_by(Genre.genre_id, Genre.name).order_by(revenu.desc()).limit(5)).all()

def exercice_12(session):
    revenu = func.sum(InvoiceLine.unit_price * InvoiceLine.quantity)
    return session.execute(select(Artist.name, revenu).join(Artist.albums).join(Album.tracks).join(Track.invoice_lines).group_by(Artist.artist_id, Artist.name).order_by(revenu.desc()).limit(5)).all()
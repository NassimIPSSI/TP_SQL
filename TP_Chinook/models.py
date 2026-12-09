from sqlalchemy import Column, Integer, String, Numeric, ForeignKey
from sqlalchemy.orm import relationship
from database import Base


class Artist(Base):
    __tablename__ = 'artists'
    artist_id = Column(Integer, primary_key=True)
    name = Column(String)
    albums = relationship('Album', back_populates='artist')


class Album(Base):
    __tablename__ = 'albums'
    album_id = Column(Integer, primary_key=True)
    title = Column(String)
    artist_id = Column(Integer, ForeignKey('artists.artist_id'))
    artist = relationship('Artist', back_populates='albums')
    tracks = relationship('Track', back_populates='album')


class Genre(Base):
    __tablename__ = 'genres'
    genre_id = Column(Integer, primary_key=True)
    name = Column(String)
    tracks = relationship('Track', back_populates='genre')


class Track(Base):
    __tablename__ = 'tracks'
    track_id = Column(Integer, primary_key=True)
    name = Column(String)
    album_id = Column(Integer, ForeignKey('albums.album_id'))
    genre_id = Column(Integer, ForeignKey('genres.genre_id'))
    composer = Column(String)
    milliseconds = Column(Integer)
    unit_price = Column(Numeric(10, 2))
    album = relationship('Album', back_populates='tracks')
    genre = relationship('Genre', back_populates='tracks')
    playlists = relationship('Playlist', secondary='playlist_track', back_populates='tracks')
    invoice_lines = relationship('InvoiceLine', back_populates='track')


class Playlist(Base):
    __tablename__ = 'playlists'
    playlist_id = Column(Integer, primary_key=True)
    name = Column(String)
    tracks = relationship('Track', secondary='playlist_track', back_populates='playlists')


class PlaylistTrack(Base):
    __tablename__ = 'playlist_track'
    playlist_id = Column(Integer, ForeignKey('playlists.playlist_id'), primary_key=True)
    track_id = Column(Integer, ForeignKey('tracks.track_id'), primary_key=True)


class InvoiceLine(Base):
    __tablename__ = 'invoice_line'
    invoice_line_id = Column(Integer, primary_key=True)
    invoice_id = Column(Integer)
    track_id = Column(Integer, ForeignKey('tracks.track_id'))
    unit_price = Column(Numeric(10, 2))
    quantity = Column(Integer)
    track = relationship('Track', back_populates='invoice_lines')

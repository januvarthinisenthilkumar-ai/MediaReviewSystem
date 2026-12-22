from dataclasses import dataclass
from typing import Optional


@dataclass
class Media:
    title: str
    media_type: str
    genre: str = ""
    id: Optional[int] = None


@dataclass
class Movie(Media):
    director: str = ""
    media_type: str = "movie"


@dataclass
class WebShow(Media):
    author: str = ""
    media_type: str = "webshow"


@dataclass
class Song(Media):
    artist: str = ""
    media_type: str = "song"


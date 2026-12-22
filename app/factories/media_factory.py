from app.models.media import WebShow, Media, Movie, Song


class MediaFactory:
    @staticmethod
    def create(title: str, media_type: str, genre: str, **kwargs) -> Media:
        normalized = media_type.lower()
        media_classes = {
            "movie": Movie,
            "webshow": WebShow,
            "song": Song,
        }
        cls = media_classes.get(normalized)
        if cls is None:
            raise ValueError(f"Unsupported media type: {media_type}")
        kwargs.pop("media_type", None)
        return cls(title=title,genre=genre,**kwargs)

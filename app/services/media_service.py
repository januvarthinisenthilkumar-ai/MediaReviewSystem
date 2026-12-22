from app.factories.media_factory import MediaFactory
from app.repositories.media_repository import MediaRepository


class MediaService:
    def __init__(self, repository: MediaRepository = None):
        self.repository = repository or MediaRepository()

    def create(self, title: str, media_type: str, genre: str, **kwargs):
        media = MediaFactory.create(
            title=title,
            media_type=media_type,
            genre=genre,
            **kwargs
        )
    

        return self.repository.create(media)

"""Media model and service tests."""

from unittest.mock import Mock

from app.models.media import Media
from app.services.media_service import MediaService


def test_media_creation():
    media = Media(
        id=10,
        title="Inception",
        media_type="movie",
        genre="Sci-Fi",
    )

    assert media.id == 10
    assert media.title == "Inception"
    assert media.genre == "Sci-Fi"


def test_media_service_create_uses_factory_and_repository():
    repository = Mock()
    repository.create.side_effect = lambda media: media
    service = MediaService(repository=repository)

    media = service.create("Inception", "movie", "Sci-Fi", director="Christopher Nolan")

    assert media.title == "Inception"
    assert media.media_type == "movie"
    assert media.director == "Christopher Nolan"
    repository.create.assert_called_once()

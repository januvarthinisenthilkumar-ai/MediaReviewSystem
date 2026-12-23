"""Media factory tests."""

import pytest

from app.factories.media_factory import MediaFactory
from app.models.media import Movie, Song, WebShow


@pytest.mark.parametrize(
    "media_type,expected_class",
    [
        ("movie", Movie),
        ("webshow", WebShow),
        ("song", Song),
    ],
)
def test_factory_creates_supported_media(media_type, expected_class):
    media = MediaFactory.create("Test title", media_type, "Drama")

    assert isinstance(media, expected_class)
    assert media.media_type == media_type
    assert media.genre == "Drama"


def test_factory_rejects_unsupported_media():
    with pytest.raises(ValueError, match="Unsupported media type"):
        MediaFactory.create("Test", "book", "Fiction")

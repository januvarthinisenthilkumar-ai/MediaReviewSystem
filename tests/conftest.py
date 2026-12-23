"""Shared pytest fixtures."""

import pytest

from app.models.media import Media
from app.models.review import Review
from app.models.user import User


@pytest.fixture
def user():
    return User(id=1, name="Alice", email="alice@example.com")


@pytest.fixture
def another_user():
    return User(id=2, name="Bob", email="bob@example.com")


@pytest.fixture
def media():
    return Media(id=10, title="Inception", media_type="movie", genre="Sci-Fi")


@pytest.fixture
def review(user, media):
    return Review(
        id=100,
        user_id=user.id,
        media_id=media.id,
        rating=5,
        comment="Excellent",
    )

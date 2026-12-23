"""User model and service tests."""

from unittest.mock import Mock

import pytest

from app.models.user import User
from app.services.user_service import UserService


def test_user_creation_trims_name_and_email():
    user = User(id=1, name="  Alice  ", email="  alice@example.com  ")

    assert user.name == "Alice"
    assert user.email == "alice@example.com"


@pytest.mark.parametrize(
    "name,email",
    [
        ("", "alice@example.com"),
        ("Alice", ""),
        ("Alice", "invalid-email"),
        ("Alice", "alice@localhost"),
    ],
)
def test_user_rejects_invalid_values(name, email):
    with pytest.raises(ValueError):
        User(name=name, email=email)


def test_user_service_register_creates_user():
    repository = Mock()
    repository.create.side_effect = lambda user: user
    service = UserService(repository=repository)

    user = service.register("Alice", "alice@example.com")

    assert user.name == "Alice"
    assert user.email == "alice@example.com"
    repository.create.assert_called_once()

from app.models.user import User
from app.repositories.user_repository import UserRepository


class UserService:
    def __init__(self, repository: UserRepository = None):
        self.repository = repository or UserRepository()

    def register(self, name: str, email: str) -> User:
        return self.repository.create(User(name=name, email=email))

    def create(self, name: str, email: str) -> User:
        return self.register(name, email)

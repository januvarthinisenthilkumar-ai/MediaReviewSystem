from app.database.connection import get_connection
from app.database.queries import GET_USER_BY_ID, INSERT_USER
from app.models.user import User

class UserRepository:
    def create(self, user: User) -> User:
        with get_connection() as conn:
            cursor = conn.execute(
                INSERT_USER,
                (user.name, user.email),
            )
            user_id = cursor.fetchone()["id"]
            user.id = user_id
        return user

    def create_user(self, user: User) -> User:
        return self.create(user)

    def get_by_id(self, user_id: int):
        with get_connection() as conn:
            row = conn.execute(GET_USER_BY_ID, (user_id,)).fetchone()
        if row is None:
            return None
        return User(id=row["id"], name=row["name"], email=row["email"])

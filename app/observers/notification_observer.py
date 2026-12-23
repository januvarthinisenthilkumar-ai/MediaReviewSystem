from app.database.connection import get_connection
from app.database.queries import GET_FAVORITE_USER_IDS, INSERT_NOTIFICATION


class NotificationObserver:
    def __init__(self):
        self.notifications = []

    def update(self, event: str, data=None) -> None:
        self.notifications.append((event, data))

        if event != "review_added" or data is None:
            return

        with get_connection() as connection:
            rows = connection.execute(
                GET_FAVORITE_USER_IDS,
                (data.media_id, data.user_id),
            ).fetchall()

            for row in rows:
                connection.execute(
                    INSERT_NOTIFICATION,
                    (row["user_id"], data.id),
                )

    def clear(self) -> None:
        self.notifications.clear()

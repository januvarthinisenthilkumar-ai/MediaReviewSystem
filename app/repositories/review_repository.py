from app.database.connection import get_connection
from app.models.review import Review, ReviewDetail
from app.database.queries import (
    GET_REVIEWS_BY_MEDIA,
    INSERT_REVIEW,
    GET_ALL_REVIEW,
    ADD_FAVORITE,
    GET_NOTIFICATIONS_BY_MEDIA,
    GET_LIKED_GENRES_BY_USER,
    GET_RECOMMENDATIONS_BY_GENRE,
)


class ReviewRepository:
    def create(self, review: Review) -> Review:
        with get_connection() as connection:
            cursor = connection.execute(
                INSERT_REVIEW,
                (review.user_id, review.media_id, review.rating, review.comment),
            )
            review.id = cursor.fetchone()["id"]
        return review

    def get_by_id(self, title: str):
        with get_connection() as connection:
            row = connection.execute(
                GET_REVIEWS_BY_MEDIA,
                (title,),
            ).fetchone()
        return (
            ReviewDetail(
                name=row["name"],
                title=row["title"],
                rating=row["rating"],
                comment=row["comment"],
                created_at=row["created_at"]
            )
            if row
            else None
        )

    def get_liked_genres(self, user_id: int) -> list[str]:
        with get_connection() as connection:
            rows = connection.execute(
                GET_LIKED_GENRES_BY_USER, (user_id,)
            ).fetchall()
        return [row["genre"] for row in rows]

    def get_recommendations_by_genres(self, genres: list[str], user_id: int, limit: int):
        with get_connection() as connection:
            return connection.execute(
                GET_RECOMMENDATIONS_BY_GENRE, (genres, user_id, limit)
            ).fetchall()

    def list(self):
        with get_connection() as connection:
            rows = connection.execute(
               GET_ALL_REVIEW
            ).fetchall()
        return [
            Review(row["user_id"], row["media_id"], row["rating"], row["comment"], row["id"])
            for row in rows
        ]

    def add_favorite(self, user_id: int, media_id: int) -> None:
        with get_connection() as connection:
            connection.execute(ADD_FAVORITE, (user_id, media_id))

    def get_notifications_by_media(self, media_id: int):
        with get_connection() as connection:
            return connection.execute(
                GET_NOTIFICATIONS_BY_MEDIA,
                (media_id,),
            ).fetchall()

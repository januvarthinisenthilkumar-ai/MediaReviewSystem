from app.database.connection import get_connection
from app.models.review import Review, ReviewDetail
from app.database.queries import GET_REVIEWS_BY_MEDIA,INSERT_REVIEW,GET_ALL_REVIEW


class ReviewRepository:
    def create(self, review: Review) -> Review:
        with get_connection() as connection:
            cursor = connection.execute(
                INSERT_REVIEW,
                (review.user_id, review.media_id, review.rating, review.comment),
            )
            review.id = cursor.fetchone()[0]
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

    def list(self):
        with get_connection() as connection:
            rows = connection.execute(
               GET_ALL_REVIEW
            ).fetchall()
        return [
            Review(row["user_id"], row["media_id"], row["rating"], row["comment"], row["id"])
            for row in rows
        ]

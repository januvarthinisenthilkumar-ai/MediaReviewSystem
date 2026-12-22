from app.database.connection import get_connection
from app.models.media import Media
from app.database.queries import GET_MEDIA_BY_ID,GET_MEDIA_BY_TITLE,INSERT_MEDIA,GET_ALL_MEDIA,GET_TOP_RATED

class MediaRepository:
    def create(self, media: Media) -> Media:
        with get_connection() as connection:
            cursor = connection.execute(
                INSERT_MEDIA,
                (media.title, media.media_type,media.genre),
            )
            media.id = cursor.fetchone()["id"]
        return media

    def get_by_id(self, media_id: int):
        with get_connection() as connection:
            row = connection.execute(
                GET_MEDIA_BY_ID, (media_id,)
            ).fetchone()

        return self._to_media(row)

    def get_by_title(self, title: str):
        with get_connection() as connection:
            row = connection.execute(
                GET_MEDIA_BY_TITLE, (title,)
            ).fetchone()

        return self._to_media(row)
    
    def get_top_rated(self,min_reviews: int=1,limit:int=5):
        with get_connection() as conn:
            rows=conn.execute(GET_TOP_RATED,(min_reviews,limit)).fetchall()
        return rows

    @staticmethod
    def _to_media(row):
        if row is None:
            return None
        return Media(id=row["id"],
                     title=row["title"],
                     media_type=row["media_type"],
                     genre=row["genre"])

    def list(self):
        with get_connection() as connection:
            rows = connection.execute(
                GET_ALL_MEDIA
            ).fetchall()
        return [Media(title=row["title"], media_type=row["media_type"],genre=row["genre"],id=row["id"]) for row in rows]

from app.database.connection import get_connection
from app.models.media import Media
from app.database.queries import GET_MEDIA_BY_ID,INSERT_MEDIA,GET_ALL_MEDIA

class MediaRepository:
    def create(self, media: Media) -> Media:
        with get_connection() as connection:
            cursor = connection.execute(
                INSERT_MEDIA,
                (media.title, media.media_type,media.genre),
            )
            media.id = cursor.fetchone()[0]
        return media

    def get_by_title(self, media_id: int):
        with get_connection() as connection:
            row = connection.execute(
                GET_MEDIA_BY_ID, (media_id,)
            ).fetchone()

        return Media(id=row[0],
                     title=row[1],
                     media_type= row[2],
                      genre=row[3],
                       ) if row else None

    def list(self):
        with get_connection() as connection:
            rows = connection.execute(
                GET_ALL_MEDIA
            ).fetchall()
        return [Media(title=row["title"], media_type=row["media_type"],genre=row["genre"],id=row["id"]) for row in rows]

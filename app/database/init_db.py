from pathlib import Path

from app.database.connection import get_connection


def init_db() -> None:
    schema_path = Path(__file__).with_name("schema.sql")
    schema = schema_path.read_text(encoding="utf-8")
    with get_connection() as connection:
        connection.execute(schema)
        connection.execute(
            "ALTER TABLE users ADD COLUMN IF NOT EXISTS email VARCHAR(255)"
        )
        connection.execute(
            "CREATE UNIQUE INDEX IF NOT EXISTS uq_users_email ON users(email)"
        )
    print("Database initialized successfully")


if __name__ == "__main__":
    init_db()
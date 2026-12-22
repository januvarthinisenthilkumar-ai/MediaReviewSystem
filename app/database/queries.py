# User queries

INSERT_USER = """
    INSERT INTO users (name, email)
    VALUES (%s, %s)
    RETURNING id;
"""

GET_USER_BY_ID = """
    SELECT * FROM users
    WHERE id = %s;
"""

GET_USER_BY_EMAIL = """
    SELECT * FROM users
    WHERE email = %s;
"""


# Review queries

INSERT_REVIEW = """
    INSERT INTO reviews (user_id, media_id, rating, comment)
    VALUES (%s, %s, %s, %s)
    RETURNING id;
"""

GET_REVIEWS_BY_MEDIA = """
    SELECT u.name, m.title, r.rating, r.comment, r.created_at 
    FROM reviews r
    INNER JOIN users u ON r.user_id = u.id
    INNER JOIN media m ON r.media_id = m.id
    WHERE m.title = %s;
"""

GET_ALL_REVIEW="""
     SELECT id,user_id,media_id,rating,comment,created_at from reviews;
"""

GET_TOP_RATED="""
    SELECT m.id,
       m.title,
       m.type AS media_type,
       m.genre,
       ROUND(AVG(r.rating), 2) AS avg_rating,
       COUNT(r.id) AS review_count
    FROM media m
    INNER JOIN reviews r ON r.media_id = m.id
    GROUP BY m.id, m.title, m.type, m.genre
    HAVING COUNT(r.id) >= %s
    ORDER BY avg_rating DESC, review_count DESC, m.title
    LIMIT %s;
"""

GET_RECOMMENDATION="""

"""
# media queries

INSERT_MEDIA="""
      insert into media(title,type,genre)
      values(%s,%s,%s)
      returning id;
"""

GET_MEDIA_BY_ID="""
       select id,title,type AS media_type,genre from media
       where id=%s;
"""

GET_MEDIA_BY_TITLE="""
       select id,title,type AS media_type,genre from media
       where lower(title)=lower(%s);
"""

GET_ALL_MEDIA="""
        select id,title,type AS media_type,genre from media;
"""

# Recommendation queries

GET_LIKED_GENRES_BY_USER="""
    SELECT DISTINCT m.genre
    FROM reviews r
    INNER JOIN media m ON m.id = r.media_id
    WHERE r.user_id = %s
      AND r.rating >= 4;
"""

GET_RECOMMENDATIONS_BY_GENRE="""
    SELECT m.id,
           m.title,
           m.type AS media_type,
           m.genre,
           ROUND(AVG(r.rating), 2) AS avg_rating,
           COUNT(r.id) AS review_count
    FROM media m
    LEFT JOIN reviews r ON r.media_id = m.id
    WHERE m.genre = ANY(%s)
      AND NOT EXISTS (
            SELECT 1
            FROM reviews ur
            WHERE ur.media_id = m.id
              AND ur.user_id = %s
      )
    GROUP BY m.id, m.title, m.type, m.genre
    ORDER BY avg_rating DESC NULLS LAST, review_count DESC, m.title
    LIMIT %s;
"""
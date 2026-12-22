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

GET_ALL_MEDIA="""
        select id,title,type AS media_type,genre from media;
"""
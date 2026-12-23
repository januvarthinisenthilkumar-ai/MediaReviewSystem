"""Redis cache fallback tests."""

from app.cache.redis_cache import RedisCache


def test_cache_set_and_get():
    cache = RedisCache()

    cache.set("media:10", {"title": "Inception"}, ttl=60)

    assert cache.get("media:10") == {"title": "Inception"}


def test_cache_delete():
    cache = RedisCache()
    cache.set("top-rated", [1, 2, 3])

    cache.delete("top-rated")

    assert cache.get("top-rated") is None


def test_missing_key_returns_none():
    cache = RedisCache()

    assert cache.get("missing") is None

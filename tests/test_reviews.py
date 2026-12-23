"""Review service tests."""

from unittest.mock import Mock

import pytest

from app.models.review import Review
from app.services.review_service import ReviewService


def test_add_review_creates_review_and_notifies(user, media):
    repository = Mock()
    repository.create.side_effect = lambda review: Review(
        id=100,
        user_id=review.user_id,
        media_id=review.media_id,
        rating=review.rating,
        comment=review.comment,
    )
    user_repository = Mock()
    user_repository.get_by_id.return_value = user
    media_repository = Mock()
    media_repository.get_by_id.return_value = media
    observer = Mock()

    service = ReviewService(
        repository=repository,
        user_repository=user_repository,
        media_repository=media_repository,
        observer=observer,
    )

    review = service.add_review(user.id, media.id, 5, "Excellent")

    assert review.id == 100
    assert review.rating == 5
    repository.create.assert_called_once()
    observer.update.assert_called_once_with("review_added", review)


@pytest.mark.parametrize("rating", [0, 6, -1])
def test_add_review_rejects_rating_outside_range(rating):
    service = ReviewService(
        repository=Mock(),
        user_repository=Mock(),
        media_repository=Mock(),
        observer=Mock(),
    )

    with pytest.raises(ValueError, match="between 1 and 5"):
        service.add_review(1, 10, rating, "Comment")


def test_add_review_rejects_unknown_user():
    user_repository = Mock()
    user_repository.get_by_id.return_value = None
    service = ReviewService(
        repository=Mock(),
        user_repository=user_repository,
        media_repository=Mock(),
        observer=Mock(),
    )

    with pytest.raises(ValueError, match="User does not exist"):
        service.add_review(999, 10, 4, "Comment")


def test_add_review_rejects_unknown_media(user):
    user_repository = Mock()
    user_repository.get_by_id.return_value = user
    media_repository = Mock()
    media_repository.get_by_id.return_value = None
    service = ReviewService(
        repository=Mock(),
        user_repository=user_repository,
        media_repository=media_repository,
        observer=Mock(),
    )

    with pytest.raises(ValueError, match="Media does not exist"):
        service.add_review(user.id, 999, 4, "Comment")


def test_recommendations_require_liked_genres():
    from app.services.recommendation_service import RecommendationService

    repository = Mock()
    repository.get_liked_genres.return_value = []
    service = RecommendationService(review_repository=repository)

    assert service.recommend_for_user(1) == []
    repository.get_recommendations_by_genres.assert_not_called()


def test_recommendations_use_liked_genres():
    from app.services.recommendation_service import RecommendationService

    repository = Mock()
    repository.get_liked_genres.return_value = ["Sci-Fi", "Drama"]
    repository.get_recommendations_by_genres.return_value = [{"title": "Inception"}]
    service = RecommendationService(review_repository=repository)

    recommendations = service.recommend_for_user(1, 5)

    assert recommendations == [{"title": "Inception"}]
    repository.get_recommendations_by_genres.assert_called_once_with(
        ["Sci-Fi", "Drama"], 1, 5
    )

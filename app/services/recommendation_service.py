from app.repositories.review_repository import ReviewRepository


class RecommendationService:
    def __init__(self, review_repository: ReviewRepository = None):
        self.review_repository = review_repository or ReviewRepository()

    def top_rated_media(self, limit: int = 10):
        reviews = self.review_repository.list()
        totals = {}
        counts = {}
        for review in reviews:
            totals[review.media_id] = totals.get(review.media_id, 0) + review.rating
            counts[review.media_id] = counts.get(review.media_id, 0) + 1
        averages = [(media_id, totals[media_id] / counts[media_id]) for media_id in totals]
        return sorted(averages, key=lambda item: item[1], reverse=True)[:limit]

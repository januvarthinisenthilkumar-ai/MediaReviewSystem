from app.models.review import Review
from app.repositories.review_repository import ReviewRepository
from app.repositories.user_repository import UserRepository
from app.repositories.media_repository import MediaRepository
from app.observers.notification_observer import NotificationObserver


class ReviewService:
    def __init__(
        self,
        repository: ReviewRepository = None,
        user_repository=None,
        media_repository=None,
        observer: NotificationObserver = None,
    ):
        self.repository = repository or ReviewRepository()
        self.user_repository=user_repository or UserRepository()
        self.media_repository=media_repository or MediaRepository()
        self.observer = observer or NotificationObserver()

    def add_review(self, user_id, media_id, rating, comment=""):

        if not 1 <= rating <= 5:
            raise ValueError("Rating must be between 1 and 5")

        user = self.user_repository.get_by_id(user_id)

        if user is None:
            raise ValueError("User does not exist")

        media = self.media_repository.get_by_id(media_id)

        if media is None:
            raise ValueError("Media does not exist")

        review = self.repository.create(
            Review(
                user_id=user_id,
                media_id=media_id,
                rating=rating,
                comment=comment,
            )
        )
        self.observer.update("review_added", review)
        return review

"""Notification observer tests."""

from unittest.mock import Mock, patch

from app.observers.notification_observer import NotificationObserver


def test_observer_records_event(review):
    observer = NotificationObserver()

    observer.update("review_added", review)

    assert ("review_added", review) in observer.notifications


def test_observer_ignores_unrelated_event():
    observer = NotificationObserver()

    observer.update("other_event", {"value": 1})

    assert len(observer.notifications) == 1


def test_observer_clear_removes_events(review):
    observer = NotificationObserver()
    observer.update("review_added", review)

    observer.clear()

    assert observer.notifications == []


@patch("app.observers.notification_observer.INSERT_NOTIFICATION")
@patch("app.observers.notification_observer.GET_FAVORITE_USER_IDS")
@patch("app.observers.notification_observer.get_connection")
def test_observer_creates_notifications_for_favorite_users(
    get_connection,
    get_favorites_query,
    insert_notification_query,
    review,
):
    connection = Mock()
    connection.execute.side_effect = [
        Mock(fetchall=Mock(return_value=[{"user_id": 1}, {"user_id": 2}])),
        Mock(),
        Mock(),
    ]
    get_connection.return_value.__enter__.return_value = connection

    observer = NotificationObserver()
    observer.update("review_added", review)

    assert connection.execute.call_count == 3

class NotificationObserver:
    def __init__(self):
        self.notifications = []

    def update(self, event: str, data=None) -> None:
        self.notifications.append((event, data))

    def clear(self) -> None:
        self.notifications.clear()

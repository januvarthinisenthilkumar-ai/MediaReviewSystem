from dataclasses import dataclass
from typing import Optional


@dataclass
class User:
    name: str
    email: str
    id: Optional[int] = None

    def __post_init__(self) -> None:
        self.name = self.name.strip()
        self.email = self.email.strip()

        if not self.name:
            raise ValueError("Name cannot be empty")
        if not self.is_valid_email(self.email):
            raise ValueError("Invalid email")

    @staticmethod
    def is_valid_email(email: str) -> bool:
        if "@" not in email:
            return False
        local, separator, domain = email.partition("@")
        return bool(separator and local and "." in domain)
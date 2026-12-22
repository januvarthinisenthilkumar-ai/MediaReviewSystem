from dataclasses import dataclass
from typing import Optional
from datetime import datetime


@dataclass
class Review:
    user_id: int
    media_id: int
    rating: float
    comment: str = ""
    id: Optional[int] = None


@dataclass
class ReviewDetail:
    """Review with user and media details for display"""
    name: str
    title: str
    rating: float
    comment: str
    created_at: datetime

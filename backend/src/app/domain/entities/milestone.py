"""Milestone entity."""

from dataclasses import dataclass
from datetime import datetime
from uuid import UUID
from app.domain.entities.base import BaseEntity


@dataclass
class Milestone(BaseEntity):
    """Milestone entity."""

    title: str
    description: str | None = None
    due_date: datetime | None = None
    is_completed: bool = False

    @classmethod
    def create(
        cls,
        title: str,
        description: str | None = None,
        due_date: datetime | None = None,
    ) -> "Milestone":
        """Create a new milestone."""
        if not title or len(title.strip()) == 0:
            raise ValueError("Title cannot be empty")
        return cls(
            id=cls.generate_id(),
            title=title.strip(),
            description=description,
            due_date=due_date,
            is_completed=False,
        )

    def update(
        self,
        title: str | None = None,
        description: str | None = None,
        due_date: datetime | None = None,
        is_completed: bool | None = None,
    ) -> None:
        """Update milestone fields."""
        if title is not None:
            if not title or len(title.strip()) == 0:
                raise ValueError("Title cannot be empty")
            self.title = title.strip()
        if description is not None:
            self.description = description
        if due_date is not None:
            self.due_date = due_date
        if is_completed is not None:
            self.is_completed = is_completed

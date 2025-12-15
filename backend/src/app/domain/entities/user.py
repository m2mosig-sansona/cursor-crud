"""User entity."""

from dataclasses import dataclass
from uuid import UUID
from app.domain.entities.base import BaseEntity


@dataclass
class User(BaseEntity):
    """User entity representing authors and assignees."""

    username: str
    email: str
    full_name: str | None = None

    @classmethod
    def create(cls, username: str, email: str, full_name: str | None = None) -> "User":
        """Create a new user."""
        if len(username) < 3:
            raise ValueError("Username must be at least 3 characters")
        if "@" not in email:
            raise ValueError("Invalid email format")
        return cls(
            id=cls.generate_id(),
            username=username,
            email=email,
            full_name=full_name,
        )

    def update(self, username: str | None = None, email: str | None = None, full_name: str | None = None) -> None:
        """Update user fields."""
        if username is not None:
            if len(username) < 3:
                raise ValueError("Username must be at least 3 characters")
            self.username = username
        if email is not None:
            if "@" not in email:
                raise ValueError("Invalid email format")
            self.email = email
        if full_name is not None:
            self.full_name = full_name

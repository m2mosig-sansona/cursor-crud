"""User repository interface."""

from typing import Protocol
from uuid import UUID
from app.domain.entities.user import User


class UserRepository(Protocol):
    """User repository interface."""

    async def save(self, user: User) -> None:
        """Save a user."""
        ...

    async def find_by_id(self, user_id: UUID) -> User | None:
        """Find user by ID."""
        ...

    async def find_by_username(self, username: str) -> User | None:
        """Find user by username."""
        ...

    async def find_by_email(self, email: str) -> User | None:
        """Find user by email."""
        ...

    async def find_all(self) -> list[User]:
        """Find all users."""
        ...

    async def delete(self, user_id: UUID) -> None:
        """Delete a user."""
        ...

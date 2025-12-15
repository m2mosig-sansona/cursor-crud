"""User DTOs."""

from dataclasses import dataclass
from typing import TypedDict
from uuid import UUID


@dataclass
class CreateUserDTO:
    """DTO for creating a user."""

    username: str
    email: str
    full_name: str | None = None


@dataclass
class UpdateUserDTO:
    """DTO for updating a user."""

    username: str | None = None
    email: str | None = None
    full_name: str | None = None


class UserResponse(TypedDict):
    """Response DTO for user."""

    id: str
    username: str
    email: str
    full_name: str | None

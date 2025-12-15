"""Get user query."""

from uuid import UUID
from app.application.dto.user_dto import UserResponse
from app.domain.ports.repositories.user_repository import UserRepository


class GetUserQueryService:
    """Query service for getting a user."""

    def __init__(self, user_repository: UserRepository):
        self._user_repository = user_repository

    async def execute(self, user_id: UUID) -> UserResponse:
        """Get a user by ID."""
        user = await self._user_repository.find_by_id(user_id)
        if not user:
            raise ValueError("User not found")

        return UserResponse(
            id=str(user.id),
            username=user.username,
            email=user.email,
            full_name=user.full_name,
        )

"""List users query."""

from app.application.dto.user_dto import UserResponse
from app.domain.ports.repositories.user_repository import UserRepository


class ListUsersQueryService:
    """Query service for listing users."""

    def __init__(self, user_repository: UserRepository):
        self._user_repository = user_repository

    async def execute(self) -> list[UserResponse]:
        """List all users."""
        users = await self._user_repository.find_all()
        return [
            UserResponse(
                id=str(user.id),
                username=user.username,
                email=user.email,
                full_name=user.full_name,
            )
            for user in users
        ]

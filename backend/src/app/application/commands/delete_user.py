"""Delete user command."""

from uuid import UUID
from app.domain.ports.repositories.user_repository import UserRepository


class DeleteUserInteractor:
    """Interactor for deleting a user."""

    def __init__(self, user_repository: UserRepository):
        self._user_repository = user_repository

    async def execute(self, user_id: UUID) -> None:
        """Delete a user."""
        user = await self._user_repository.find_by_id(user_id)
        if not user:
            raise ValueError("User not found")

        await self._user_repository.delete(user_id)

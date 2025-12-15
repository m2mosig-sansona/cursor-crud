"""Update user command."""

from uuid import UUID
from app.application.dto.user_dto import UpdateUserDTO
from app.domain.ports.repositories.user_repository import UserRepository


class UpdateUserInteractor:
    """Interactor for updating a user."""

    def __init__(self, user_repository: UserRepository):
        self._user_repository = user_repository

    async def execute(self, user_id: UUID, dto: UpdateUserDTO) -> None:
        """Update a user."""
        user = await self._user_repository.find_by_id(user_id)
        if not user:
            raise ValueError("User not found")

        # Check uniqueness if updating username or email
        if dto.username is not None:
            existing = await self._user_repository.find_by_username(dto.username)
            if existing and existing.id != user_id:
                raise ValueError("Username already exists")

        if dto.email is not None:
            existing = await self._user_repository.find_by_email(dto.email)
            if existing and existing.id != user_id:
                raise ValueError("Email already exists")

        # Update entity
        user.update(
            username=dto.username,
            email=dto.email,
            full_name=dto.full_name,
        )

        # Persist
        await self._user_repository.save(user)

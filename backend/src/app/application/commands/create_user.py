"""Create user command."""

from app.application.dto.user_dto import CreateUserDTO
from app.domain.entities.user import User
from app.domain.ports.repositories.user_repository import UserRepository


class CreateUserInteractor:
    """Interactor for creating a user."""

    def __init__(self, user_repository: UserRepository):
        self._user_repository = user_repository

    async def execute(self, dto: CreateUserDTO) -> User:
        """Create a new user."""
        # Check uniqueness
        existing = await self._user_repository.find_by_username(dto.username)
        if existing:
            raise ValueError("Username already exists")

        existing = await self._user_repository.find_by_email(dto.email)
        if existing:
            raise ValueError("Email already exists")

        # Create domain entity
        user = User.create(
            username=dto.username,
            email=dto.email,
            full_name=dto.full_name,
        )

        # Persist
        await self._user_repository.save(user)
        return user

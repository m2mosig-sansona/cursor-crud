"""SQLAlchemy user repository implementation."""

from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.domain.entities.user import User
from app.domain.ports.repositories.user_repository import UserRepository
from app.infrastructure.persistence.models.user_model import UserModel


class SQLAlchemyUserRepository:
    """SQLAlchemy implementation of UserRepository."""

    def __init__(self, session: AsyncSession):
        self._session = session

    def _to_entity(self, model: UserModel) -> User:
        """Convert model to entity."""
        from uuid import UUID
        return User(
            id=UUID(model.id) if isinstance(model.id, str) else model.id,
            username=model.username,
            email=model.email,
            full_name=model.full_name,
        )

    def _to_model(self, entity: User) -> UserModel:
        """Convert entity to model."""
        return UserModel(
            id=str(entity.id),
            username=entity.username,
            email=entity.email,
            full_name=entity.full_name,
        )

    async def save(self, user: User) -> None:
        """Save a user."""
        stmt = select(UserModel).where(UserModel.id == str(user.id))
        result = await self._session.execute(stmt)
        existing = result.scalar_one_or_none()

        if existing:
            existing.username = user.username
            existing.email = user.email
            existing.full_name = user.full_name
        else:
            model = self._to_model(user)
            self._session.add(model)

        await self._session.flush()

    async def find_by_id(self, user_id: UUID) -> User | None:
        """Find user by ID."""
        stmt = select(UserModel).where(UserModel.id == str(user_id))
        result = await self._session.execute(stmt)
        model = result.scalar_one_or_none()
        return self._to_entity(model) if model else None

    async def find_by_username(self, username: str) -> User | None:
        """Find user by username."""
        stmt = select(UserModel).where(UserModel.username == username)
        result = await self._session.execute(stmt)
        model = result.scalar_one_or_none()
        return self._to_entity(model) if model else None

    async def find_by_email(self, email: str) -> User | None:
        """Find user by email."""
        stmt = select(UserModel).where(UserModel.email == email)
        result = await self._session.execute(stmt)
        model = result.scalar_one_or_none()
        return self._to_entity(model) if model else None

    async def find_all(self) -> list[User]:
        """Find all users."""
        stmt = select(UserModel)
        result = await self._session.execute(stmt)
        models = result.scalars().all()
        return [self._to_entity(model) for model in models]

    async def delete(self, user_id: UUID) -> None:
        """Delete a user."""
        stmt = select(UserModel).where(UserModel.id == str(user_id))
        result = await self._session.execute(stmt)
        model = result.scalar_one_or_none()
        if model:
            await self._session.delete(model)
            await self._session.flush()

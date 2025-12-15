"""SQLAlchemy label repository implementation."""

from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.domain.entities.label import Label
from app.domain.ports.repositories.label_repository import LabelRepository
from app.infrastructure.persistence.models.label_model import LabelModel


class SQLAlchemyLabelRepository:
    """SQLAlchemy implementation of LabelRepository."""

    def __init__(self, session: AsyncSession):
        self._session = session

    def _to_entity(self, model: LabelModel) -> Label:
        """Convert model to entity."""
        from uuid import UUID
        return Label(
            id=UUID(model.id) if isinstance(model.id, str) else model.id,
            name=model.name,
            color=model.color,
            description=model.description,
        )

    def _to_model(self, entity: Label) -> LabelModel:
        """Convert entity to model."""
        return LabelModel(
            id=str(entity.id),
            name=entity.name,
            color=entity.color,
            description=entity.description,
        )

    async def save(self, label: Label) -> None:
        """Save a label."""
        stmt = select(LabelModel).where(LabelModel.id == str(label.id))
        result = await self._session.execute(stmt)
        existing = result.scalar_one_or_none()

        if existing:
            existing.name = label.name
            existing.color = label.color
            existing.description = label.description
        else:
            model = self._to_model(label)
            self._session.add(model)

        await self._session.flush()

    async def find_by_id(self, label_id: UUID) -> Label | None:
        """Find label by ID."""
        stmt = select(LabelModel).where(LabelModel.id == str(label_id))
        result = await self._session.execute(stmt)
        model = result.scalar_one_or_none()
        return self._to_entity(model) if model else None

    async def find_by_name(self, name: str) -> Label | None:
        """Find label by name."""
        stmt = select(LabelModel).where(LabelModel.name == name)
        result = await self._session.execute(stmt)
        model = result.scalar_one_or_none()
        return self._to_entity(model) if model else None

    async def find_all(self) -> list[Label]:
        """Find all labels."""
        stmt = select(LabelModel)
        result = await self._session.execute(stmt)
        models = result.scalars().all()
        return [self._to_entity(model) for model in models]

    async def delete(self, label_id: UUID) -> None:
        """Delete a label."""
        stmt = select(LabelModel).where(LabelModel.id == str(label_id))
        result = await self._session.execute(stmt)
        model = result.scalar_one_or_none()
        if model:
            await self._session.delete(model)
            await self._session.flush()

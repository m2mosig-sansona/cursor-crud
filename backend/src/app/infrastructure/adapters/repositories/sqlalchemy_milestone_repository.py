"""SQLAlchemy milestone repository implementation."""

from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.domain.entities.milestone import Milestone
from app.domain.ports.repositories.milestone_repository import MilestoneRepository
from app.infrastructure.persistence.models.milestone_model import MilestoneModel


class SQLAlchemyMilestoneRepository:
    """SQLAlchemy implementation of MilestoneRepository."""

    def __init__(self, session: AsyncSession):
        self._session = session

    def _to_entity(self, model: MilestoneModel) -> Milestone:
        """Convert model to entity."""
        from uuid import UUID
        return Milestone(
            id=UUID(model.id) if isinstance(model.id, str) else model.id,
            title=model.title,
            description=model.description,
            due_date=model.due_date,
            is_completed=model.is_completed,
        )

    def _to_model(self, entity: Milestone) -> MilestoneModel:
        """Convert entity to model."""
        return MilestoneModel(
            id=str(entity.id),
            title=entity.title,
            description=entity.description,
            due_date=entity.due_date,
            is_completed=entity.is_completed,
        )

    async def save(self, milestone: Milestone) -> None:
        """Save a milestone."""
        stmt = select(MilestoneModel).where(MilestoneModel.id == str(milestone.id))
        result = await self._session.execute(stmt)
        existing = result.scalar_one_or_none()

        if existing:
            existing.title = milestone.title
            existing.description = milestone.description
            existing.due_date = milestone.due_date
            existing.is_completed = milestone.is_completed
        else:
            model = self._to_model(milestone)
            self._session.add(model)

        await self._session.flush()

    async def find_by_id(self, milestone_id: UUID) -> Milestone | None:
        """Find milestone by ID."""
        stmt = select(MilestoneModel).where(MilestoneModel.id == str(milestone_id))
        result = await self._session.execute(stmt)
        model = result.scalar_one_or_none()
        return self._to_entity(model) if model else None

    async def find_all(self) -> list[Milestone]:
        """Find all milestones."""
        stmt = select(MilestoneModel)
        result = await self._session.execute(stmt)
        models = result.scalars().all()
        return [self._to_entity(model) for model in models]

    async def delete(self, milestone_id: UUID) -> None:
        """Delete a milestone."""
        stmt = select(MilestoneModel).where(MilestoneModel.id == str(milestone_id))
        result = await self._session.execute(stmt)
        model = result.scalar_one_or_none()
        if model:
            await self._session.delete(model)
            await self._session.flush()

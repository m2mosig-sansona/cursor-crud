"""Get milestone query."""

from uuid import UUID
from app.application.dto.milestone_dto import MilestoneResponse
from app.domain.ports.repositories.milestone_repository import MilestoneRepository


class GetMilestoneQueryService:
    """Query service for getting a milestone."""

    def __init__(self, milestone_repository: MilestoneRepository):
        self._milestone_repository = milestone_repository

    async def execute(self, milestone_id: UUID) -> MilestoneResponse:
        """Get a milestone by ID."""
        milestone = await self._milestone_repository.find_by_id(milestone_id)
        if not milestone:
            raise ValueError("Milestone not found")

        return MilestoneResponse(
            id=str(milestone.id),
            title=milestone.title,
            description=milestone.description,
            due_date=milestone.due_date.isoformat() if milestone.due_date else None,
            is_completed=milestone.is_completed,
        )

"""List milestones query."""

from app.application.dto.milestone_dto import MilestoneResponse
from app.domain.ports.repositories.milestone_repository import MilestoneRepository


class ListMilestonesQueryService:
    """Query service for listing milestones."""

    def __init__(self, milestone_repository: MilestoneRepository):
        self._milestone_repository = milestone_repository

    async def execute(self) -> list[MilestoneResponse]:
        """List all milestones."""
        milestones = await self._milestone_repository.find_all()
        return [
            MilestoneResponse(
                id=str(milestone.id),
                title=milestone.title,
                description=milestone.description,
                due_date=milestone.due_date.isoformat() if milestone.due_date else None,
                is_completed=milestone.is_completed,
            )
            for milestone in milestones
        ]

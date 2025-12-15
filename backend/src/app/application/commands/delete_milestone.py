"""Delete milestone command."""

from uuid import UUID
from app.domain.ports.repositories.milestone_repository import MilestoneRepository


class DeleteMilestoneInteractor:
    """Interactor for deleting a milestone."""

    def __init__(self, milestone_repository: MilestoneRepository):
        self._milestone_repository = milestone_repository

    async def execute(self, milestone_id: UUID) -> None:
        """Delete a milestone."""
        milestone = await self._milestone_repository.find_by_id(milestone_id)
        if not milestone:
            raise ValueError("Milestone not found")

        await self._milestone_repository.delete(milestone_id)

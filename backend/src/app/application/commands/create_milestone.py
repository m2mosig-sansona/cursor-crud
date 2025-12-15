"""Create milestone command."""

from app.application.dto.milestone_dto import CreateMilestoneDTO
from app.domain.entities.milestone import Milestone
from app.domain.ports.repositories.milestone_repository import MilestoneRepository


class CreateMilestoneInteractor:
    """Interactor for creating a milestone."""

    def __init__(self, milestone_repository: MilestoneRepository):
        self._milestone_repository = milestone_repository

    async def execute(self, dto: CreateMilestoneDTO) -> Milestone:
        """Create a new milestone."""
        milestone = Milestone.create(
            title=dto.title,
            description=dto.description,
            due_date=dto.due_date,
        )

        await self._milestone_repository.save(milestone)
        return milestone

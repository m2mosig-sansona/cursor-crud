"""Update milestone command."""

from uuid import UUID
from app.application.dto.milestone_dto import UpdateMilestoneDTO
from app.domain.ports.repositories.milestone_repository import MilestoneRepository


class UpdateMilestoneInteractor:
    """Interactor for updating a milestone."""

    def __init__(self, milestone_repository: MilestoneRepository):
        self._milestone_repository = milestone_repository

    async def execute(self, milestone_id: UUID, dto: UpdateMilestoneDTO) -> None:
        """Update a milestone."""
        milestone = await self._milestone_repository.find_by_id(milestone_id)
        if not milestone:
            raise ValueError("Milestone not found")

        milestone.update(
            title=dto.title,
            description=dto.description,
            due_date=dto.due_date,
            is_completed=dto.is_completed,
        )

        await self._milestone_repository.save(milestone)

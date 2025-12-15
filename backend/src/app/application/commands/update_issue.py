"""Update issue command."""

from uuid import UUID
from app.application.dto.issue_dto import UpdateIssueDTO
from app.domain.ports.repositories.issue_repository import IssueRepository
from app.domain.ports.repositories.milestone_repository import MilestoneRepository


class UpdateIssueInteractor:
    """Interactor for updating an issue."""

    def __init__(
        self,
        issue_repository: IssueRepository,
        milestone_repository: MilestoneRepository,
    ):
        self._issue_repository = issue_repository
        self._milestone_repository = milestone_repository

    async def execute(self, issue_id: UUID, dto: UpdateIssueDTO) -> None:
        """Update an issue."""
        issue = await self._issue_repository.find_by_id(issue_id)
        if not issue:
            raise ValueError("Issue not found")

        # Validate milestone exists if provided
        if dto.milestone_id is not None:
            milestone = await self._milestone_repository.find_by_id(dto.milestone_id)
            if not milestone:
                raise ValueError("Milestone not found")

        issue.update(
            title=dto.title,
            description=dto.description,
            milestone_id=dto.milestone_id,
            status=dto.status,
        )

        await self._issue_repository.save(issue)

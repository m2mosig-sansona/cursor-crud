"""Create issue command."""

from app.application.dto.issue_dto import CreateIssueDTO
from app.domain.entities.issue import Issue
from app.domain.ports.repositories.issue_repository import IssueRepository
from app.domain.ports.repositories.user_repository import UserRepository
from app.domain.ports.repositories.milestone_repository import MilestoneRepository


class CreateIssueInteractor:
    """Interactor for creating an issue."""

    def __init__(
        self,
        issue_repository: IssueRepository,
        user_repository: UserRepository,
        milestone_repository: MilestoneRepository,
    ):
        self._issue_repository = issue_repository
        self._user_repository = user_repository
        self._milestone_repository = milestone_repository

    async def execute(self, dto: CreateIssueDTO) -> Issue:
        """Create a new issue."""
        # Validate author exists
        author = await self._user_repository.find_by_id(dto.author_id)
        if not author:
            raise ValueError("Author not found")

        # Validate milestone exists if provided
        if dto.milestone_id is not None:
            milestone = await self._milestone_repository.find_by_id(dto.milestone_id)
            if not milestone:
                raise ValueError("Milestone not found")

        # Validate parent issue exists if provided
        if dto.parent_issue_id is not None:
            parent = await self._issue_repository.find_by_id(dto.parent_issue_id)
            if not parent:
                raise ValueError("Parent issue not found")

        issue = Issue.create(
            title=dto.title,
            author_id=dto.author_id,
            description=dto.description,
            milestone_id=dto.milestone_id,
            parent_issue_id=dto.parent_issue_id,
        )

        await self._issue_repository.save(issue)
        return issue

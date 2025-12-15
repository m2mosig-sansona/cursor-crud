"""Add assignee to issue command."""

from uuid import UUID
from app.domain.ports.repositories.issue_repository import IssueRepository
from app.domain.ports.repositories.user_repository import UserRepository


class AddAssigneeToIssueInteractor:
    """Interactor for adding an assignee to an issue."""

    def __init__(
        self,
        issue_repository: IssueRepository,
        user_repository: UserRepository,
    ):
        self._issue_repository = issue_repository
        self._user_repository = user_repository

    async def execute(self, issue_id: UUID, user_id: UUID) -> None:
        """Add an assignee to an issue."""
        issue = await self._issue_repository.find_by_id(issue_id)
        if not issue:
            raise ValueError("Issue not found")

        user = await self._user_repository.find_by_id(user_id)
        if not user:
            raise ValueError("User not found")

        issue.add_assignee(user_id)
        await self._issue_repository.save(issue)

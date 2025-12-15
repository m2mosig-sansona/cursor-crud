"""Remove assignee from issue command."""

from uuid import UUID
from app.domain.ports.repositories.issue_repository import IssueRepository


class RemoveAssigneeFromIssueInteractor:
    """Interactor for removing an assignee from an issue."""

    def __init__(self, issue_repository: IssueRepository):
        self._issue_repository = issue_repository

    async def execute(self, issue_id: UUID, user_id: UUID) -> None:
        """Remove an assignee from an issue."""
        issue = await self._issue_repository.find_by_id(issue_id)
        if not issue:
            raise ValueError("Issue not found")

        issue.remove_assignee(user_id)
        await self._issue_repository.save(issue)

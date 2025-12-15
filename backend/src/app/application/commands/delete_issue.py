"""Delete issue command."""

from uuid import UUID
from app.domain.ports.repositories.issue_repository import IssueRepository


class DeleteIssueInteractor:
    """Interactor for deleting an issue."""

    def __init__(self, issue_repository: IssueRepository):
        self._issue_repository = issue_repository

    async def execute(self, issue_id: UUID) -> None:
        """Delete an issue."""
        issue = await self._issue_repository.find_by_id(issue_id)
        if not issue:
            raise ValueError("Issue not found")

        await self._issue_repository.delete(issue_id)

"""Remove label from issue command."""

from uuid import UUID
from app.domain.ports.repositories.issue_repository import IssueRepository


class RemoveLabelFromIssueInteractor:
    """Interactor for removing a label from an issue."""

    def __init__(self, issue_repository: IssueRepository):
        self._issue_repository = issue_repository

    async def execute(self, issue_id: UUID, label_id: UUID) -> None:
        """Remove a label from an issue."""
        issue = await self._issue_repository.find_by_id(issue_id)
        if not issue:
            raise ValueError("Issue not found")

        issue.remove_label(label_id)
        await self._issue_repository.save(issue)

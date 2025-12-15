"""Add label to issue command."""

from uuid import UUID
from app.domain.ports.repositories.issue_repository import IssueRepository
from app.domain.ports.repositories.label_repository import LabelRepository


class AddLabelToIssueInteractor:
    """Interactor for adding a label to an issue."""

    def __init__(
        self,
        issue_repository: IssueRepository,
        label_repository: LabelRepository,
    ):
        self._issue_repository = issue_repository
        self._label_repository = label_repository

    async def execute(self, issue_id: UUID, label_id: UUID) -> None:
        """Add a label to an issue."""
        issue = await self._issue_repository.find_by_id(issue_id)
        if not issue:
            raise ValueError("Issue not found")

        label = await self._label_repository.find_by_id(label_id)
        if not label:
            raise ValueError("Label not found")

        issue.add_label(label_id)
        await self._issue_repository.save(issue)

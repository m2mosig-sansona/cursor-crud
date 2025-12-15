"""List issues query."""

from app.application.dto.issue_dto import IssueResponse
from app.domain.ports.repositories.issue_repository import IssueRepository


class ListIssuesQueryService:
    """Query service for listing issues."""

    def __init__(self, issue_repository: IssueRepository):
        self._issue_repository = issue_repository

    async def execute(self) -> list[IssueResponse]:
        """List all issues."""
        issues = await self._issue_repository.find_all()
        return [
            IssueResponse(
                id=str(issue.id),
                title=issue.title,
                description=issue.description,
                author_id=str(issue.author_id) if issue.author_id else "",
                milestone_id=str(issue.milestone_id) if issue.milestone_id else None,
                parent_issue_id=str(issue.parent_issue_id) if issue.parent_issue_id else None,
                assignee_ids=[str(uid) for uid in issue.assignee_ids],
                label_ids=[str(lid) for lid in issue.label_ids],
                status=issue.status,
                created_at=issue.created_at.isoformat(),
                updated_at=issue.updated_at.isoformat(),
            )
            for issue in issues
        ]

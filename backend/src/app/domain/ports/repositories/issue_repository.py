"""Issue repository interface."""

from typing import Protocol
from uuid import UUID
from app.domain.entities.issue import Issue


class IssueRepository(Protocol):
    """Issue repository interface."""

    async def save(self, issue: Issue) -> None:
        """Save an issue."""
        ...

    async def find_by_id(self, issue_id: UUID) -> Issue | None:
        """Find issue by ID."""
        ...

    async def find_all(self) -> list[Issue]:
        """Find all issues."""
        ...

    async def find_by_milestone(self, milestone_id: UUID) -> list[Issue]:
        """Find issues by milestone."""
        ...

    async def find_by_author(self, author_id: UUID) -> list[Issue]:
        """Find issues by author."""
        ...

    async def find_by_assignee(self, assignee_id: UUID) -> list[Issue]:
        """Find issues by assignee."""
        ...

    async def find_by_label(self, label_id: UUID) -> list[Issue]:
        """Find issues by label."""
        ...

    async def find_sub_issues(self, parent_issue_id: UUID) -> list[Issue]:
        """Find sub-issues of a parent issue."""
        ...

    async def delete(self, issue_id: UUID) -> None:
        """Delete an issue."""
        ...

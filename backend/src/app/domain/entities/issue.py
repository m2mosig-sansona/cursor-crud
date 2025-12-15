"""Issue entity."""

from dataclasses import dataclass, field
from datetime import datetime
from uuid import UUID
from app.domain.entities.base import BaseEntity


@dataclass
class Issue(BaseEntity):
    """Issue entity with support for sub-issues."""

    title: str
    description: str | None = None
    author_id: UUID | None = None
    milestone_id: UUID | None = None
    parent_issue_id: UUID | None = None  # For sub-issues
    assignee_ids: set[UUID] = field(default_factory=set)
    label_ids: set[UUID] = field(default_factory=set)
    status: str = "open"  # open, closed, in_progress
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)

    @classmethod
    def create(
        cls,
        title: str,
        author_id: UUID,
        description: str | None = None,
        milestone_id: UUID | None = None,
        parent_issue_id: UUID | None = None,
    ) -> "Issue":
        """Create a new issue."""
        if not title or len(title.strip()) == 0:
            raise ValueError("Title cannot be empty")
        return cls(
            id=cls.generate_id(),
            title=title.strip(),
            description=description,
            author_id=author_id,
            milestone_id=milestone_id,
            parent_issue_id=parent_issue_id,
            assignee_ids=set(),
            label_ids=set(),
            status="open",
            created_at=datetime.now(),
            updated_at=datetime.now(),
        )

    def update(
        self,
        title: str | None = None,
        description: str | None = None,
        milestone_id: UUID | None = None,
        status: str | None = None,
    ) -> None:
        """Update issue fields."""
        if title is not None:
            if not title or len(title.strip()) == 0:
                raise ValueError("Title cannot be empty")
            self.title = title.strip()
        if description is not None:
            self.description = description
        if milestone_id is not None:
            self.milestone_id = milestone_id
        if status is not None:
            if status not in ["open", "closed", "in_progress"]:
                raise ValueError("Status must be one of: open, closed, in_progress")
            self.status = status
        self.updated_at = datetime.now()

    def add_assignee(self, user_id: UUID) -> None:
        """Add an assignee to the issue."""
        self.assignee_ids.add(user_id)
        self.updated_at = datetime.now()

    def remove_assignee(self, user_id: UUID) -> None:
        """Remove an assignee from the issue."""
        self.assignee_ids.discard(user_id)
        self.updated_at = datetime.now()

    def add_label(self, label_id: UUID) -> None:
        """Add a label to the issue."""
        self.label_ids.add(label_id)
        self.updated_at = datetime.now()

    def remove_label(self, label_id: UUID) -> None:
        """Remove a label from the issue."""
        self.label_ids.discard(label_id)
        self.updated_at = datetime.now()

    def set_parent(self, parent_issue_id: UUID | None) -> None:
        """Set or remove the parent issue (for sub-issues)."""
        if parent_issue_id == self.id:
            raise ValueError("Issue cannot be its own parent")
        self.parent_issue_id = parent_issue_id
        self.updated_at = datetime.now()

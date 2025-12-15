"""SQLAlchemy issue repository implementation."""

from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from app.domain.entities.issue import Issue
from app.domain.ports.repositories.issue_repository import IssueRepository
from app.infrastructure.persistence.models.issue_model import IssueModel, IssueAssigneeModel, IssueLabelModel


class SQLAlchemyIssueRepository:
    """SQLAlchemy implementation of IssueRepository."""

    def __init__(self, session: AsyncSession):
        self._session = session

    def _to_entity(self, model: IssueModel) -> Issue:
        """Convert model to entity."""
        from uuid import UUID
        assignee_ids = {UUID(assignee.user_id) if isinstance(assignee.user_id, str) else assignee.user_id for assignee in model.assignees}
        label_ids = {UUID(label.label_id) if isinstance(label.label_id, str) else label.label_id for label in model.labels}

        return Issue(
            id=UUID(model.id) if isinstance(model.id, str) else model.id,
            title=model.title,
            description=model.description,
            author_id=UUID(model.author_id) if model.author_id and isinstance(model.author_id, str) else model.author_id,
            milestone_id=UUID(model.milestone_id) if model.milestone_id and isinstance(model.milestone_id, str) else model.milestone_id,
            parent_issue_id=UUID(model.parent_issue_id) if model.parent_issue_id and isinstance(model.parent_issue_id, str) else model.parent_issue_id,
            assignee_ids=assignee_ids,
            label_ids=label_ids,
            status=model.status,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )

    def _to_model(self, entity: Issue) -> IssueModel:
        """Convert entity to model."""
        model = IssueModel(
            id=str(entity.id),
            title=entity.title,
            description=entity.description,
            author_id=str(entity.author_id) if entity.author_id else None,
            milestone_id=str(entity.milestone_id) if entity.milestone_id else None,
            parent_issue_id=str(entity.parent_issue_id) if entity.parent_issue_id else None,
            status=entity.status,
            created_at=entity.created_at,
            updated_at=entity.updated_at,
        )
        return model

    async def save(self, issue: Issue) -> None:
        """Save an issue."""
        stmt = select(IssueModel).options(
            selectinload(IssueModel.assignees),
            selectinload(IssueModel.labels),
        ).where(IssueModel.id == str(issue.id))
        result = await self._session.execute(stmt)
        existing = result.scalar_one_or_none()

        if existing:
            existing.title = issue.title
            existing.description = issue.description
            existing.author_id = str(issue.author_id) if issue.author_id else None
            existing.milestone_id = str(issue.milestone_id) if issue.milestone_id else None
            existing.parent_issue_id = str(issue.parent_issue_id) if issue.parent_issue_id else None
            existing.status = issue.status
            existing.updated_at = issue.updated_at

            # Update assignees
            existing_assignee_ids = {UUID(a.user_id) if isinstance(a.user_id, str) else a.user_id for a in existing.assignees}
            to_add = issue.assignee_ids - existing_assignee_ids
            to_remove = existing_assignee_ids - issue.assignee_ids

            for user_id in to_add:
                assignee = IssueAssigneeModel(issue_id=str(issue.id), user_id=str(user_id))
                self._session.add(assignee)

            for assignee in existing.assignees:
                assignee_uuid = UUID(assignee.user_id) if isinstance(assignee.user_id, str) else assignee.user_id
                if assignee_uuid in to_remove:
                    await self._session.delete(assignee)

            # Update labels
            existing_label_ids = {UUID(l.label_id) if isinstance(l.label_id, str) else l.label_id for l in existing.labels}
            to_add_labels = issue.label_ids - existing_label_ids
            to_remove_labels = existing_label_ids - issue.label_ids

            for label_id in to_add_labels:
                label = IssueLabelModel(issue_id=str(issue.id), label_id=str(label_id))
                self._session.add(label)

            for label in existing.labels:
                label_uuid = UUID(label.label_id) if isinstance(label.label_id, str) else label.label_id
                if label_uuid in to_remove_labels:
                    await self._session.delete(label)
        else:
            model = self._to_model(issue)
            self._session.add(model)

            # Add assignees
            for user_id in issue.assignee_ids:
                assignee = IssueAssigneeModel(issue_id=str(issue.id), user_id=str(user_id))
                self._session.add(assignee)

            # Add labels
            for label_id in issue.label_ids:
                label = IssueLabelModel(issue_id=str(issue.id), label_id=str(label_id))
                self._session.add(label)

        await self._session.flush()

    async def find_by_id(self, issue_id: UUID) -> Issue | None:
        """Find issue by ID."""
        stmt = select(IssueModel).options(
            selectinload(IssueModel.assignees),
            selectinload(IssueModel.labels),
        ).where(IssueModel.id == str(issue_id))
        result = await self._session.execute(stmt)
        model = result.scalar_one_or_none()
        return self._to_entity(model) if model else None

    async def find_all(self) -> list[Issue]:
        """Find all issues."""
        stmt = select(IssueModel).options(
            selectinload(IssueModel.assignees),
            selectinload(IssueModel.labels),
        )
        result = await self._session.execute(stmt)
        models = result.scalars().all()
        return [self._to_entity(model) for model in models]

    async def find_by_milestone(self, milestone_id: UUID) -> list[Issue]:
        """Find issues by milestone."""
        stmt = select(IssueModel).options(
            selectinload(IssueModel.assignees),
            selectinload(IssueModel.labels),
        ).where(IssueModel.milestone_id == str(milestone_id))
        result = await self._session.execute(stmt)
        models = result.scalars().all()
        return [self._to_entity(model) for model in models]

    async def find_by_author(self, author_id: UUID) -> list[Issue]:
        """Find issues by author."""
        stmt = select(IssueModel).options(
            selectinload(IssueModel.assignees),
            selectinload(IssueModel.labels),
        ).where(IssueModel.author_id == str(author_id))
        result = await self._session.execute(stmt)
        models = result.scalars().all()
        return [self._to_entity(model) for model in models]

    async def find_by_assignee(self, assignee_id: UUID) -> list[Issue]:
        """Find issues by assignee."""
        stmt = select(IssueModel).options(
            selectinload(IssueModel.assignees),
            selectinload(IssueModel.labels),
        ).join(IssueAssigneeModel).where(IssueAssigneeModel.user_id == str(assignee_id))
        result = await self._session.execute(stmt)
        models = result.scalars().all()
        return [self._to_entity(model) for model in models]

    async def find_by_label(self, label_id: UUID) -> list[Issue]:
        """Find issues by label."""
        stmt = select(IssueModel).options(
            selectinload(IssueModel.assignees),
            selectinload(IssueModel.labels),
        ).join(IssueLabelModel).where(IssueLabelModel.label_id == str(label_id))
        result = await self._session.execute(stmt)
        models = result.scalars().all()
        return [self._to_entity(model) for model in models]

    async def find_sub_issues(self, parent_issue_id: UUID) -> list[Issue]:
        """Find sub-issues of a parent issue."""
        stmt = select(IssueModel).options(
            selectinload(IssueModel.assignees),
            selectinload(IssueModel.labels),
        ).where(IssueModel.parent_issue_id == str(parent_issue_id))
        result = await self._session.execute(stmt)
        models = result.scalars().all()
        return [self._to_entity(model) for model in models]

    async def delete(self, issue_id: UUID) -> None:
        """Delete an issue."""
        stmt = select(IssueModel).where(IssueModel.id == str(issue_id))
        result = await self._session.execute(stmt)
        model = result.scalar_one_or_none()
        if model:
            await self._session.delete(model)
            await self._session.flush()

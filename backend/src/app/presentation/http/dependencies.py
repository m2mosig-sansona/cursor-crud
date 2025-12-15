"""FastAPI dependencies."""

from typing import Annotated
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.infrastructure.persistence.database import get_db
from app.infrastructure.adapters.repositories.sqlalchemy_user_repository import SQLAlchemyUserRepository
from app.infrastructure.adapters.repositories.sqlalchemy_milestone_repository import SQLAlchemyMilestoneRepository
from app.infrastructure.adapters.repositories.sqlalchemy_label_repository import SQLAlchemyLabelRepository
from app.infrastructure.adapters.repositories.sqlalchemy_issue_repository import SQLAlchemyIssueRepository
from app.domain.ports.repositories.user_repository import UserRepository
from app.domain.ports.repositories.milestone_repository import MilestoneRepository
from app.domain.ports.repositories.label_repository import LabelRepository
from app.domain.ports.repositories.issue_repository import IssueRepository


async def get_user_repository(
    session: Annotated[AsyncSession, Depends(get_db)]
) -> UserRepository:
    """Get user repository."""
    return SQLAlchemyUserRepository(session)


async def get_milestone_repository(
    session: Annotated[AsyncSession, Depends(get_db)]
) -> MilestoneRepository:
    """Get milestone repository."""
    return SQLAlchemyMilestoneRepository(session)


async def get_label_repository(
    session: Annotated[AsyncSession, Depends(get_db)]
) -> LabelRepository:
    """Get label repository."""
    return SQLAlchemyLabelRepository(session)


async def get_issue_repository(
    session: Annotated[AsyncSession, Depends(get_db)]
) -> IssueRepository:
    """Get issue repository."""
    return SQLAlchemyIssueRepository(session)

"""Milestone repository interface."""

from typing import Protocol
from uuid import UUID
from app.domain.entities.milestone import Milestone


class MilestoneRepository(Protocol):
    """Milestone repository interface."""

    async def save(self, milestone: Milestone) -> None:
        """Save a milestone."""
        ...

    async def find_by_id(self, milestone_id: UUID) -> Milestone | None:
        """Find milestone by ID."""
        ...

    async def find_all(self) -> list[Milestone]:
        """Find all milestones."""
        ...

    async def delete(self, milestone_id: UUID) -> None:
        """Delete a milestone."""
        ...

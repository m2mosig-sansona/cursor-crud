"""Label repository interface."""

from typing import Protocol
from uuid import UUID
from app.domain.entities.label import Label


class LabelRepository(Protocol):
    """Label repository interface."""

    async def save(self, label: Label) -> None:
        """Save a label."""
        ...

    async def find_by_id(self, label_id: UUID) -> Label | None:
        """Find label by ID."""
        ...

    async def find_by_name(self, name: str) -> Label | None:
        """Find label by name."""
        ...

    async def find_all(self) -> list[Label]:
        """Find all labels."""
        ...

    async def delete(self, label_id: UUID) -> None:
        """Delete a label."""
        ...

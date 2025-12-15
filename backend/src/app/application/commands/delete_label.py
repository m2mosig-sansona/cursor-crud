"""Delete label command."""

from uuid import UUID
from app.domain.ports.repositories.label_repository import LabelRepository


class DeleteLabelInteractor:
    """Interactor for deleting a label."""

    def __init__(self, label_repository: LabelRepository):
        self._label_repository = label_repository

    async def execute(self, label_id: UUID) -> None:
        """Delete a label."""
        label = await self._label_repository.find_by_id(label_id)
        if not label:
            raise ValueError("Label not found")

        await self._label_repository.delete(label_id)

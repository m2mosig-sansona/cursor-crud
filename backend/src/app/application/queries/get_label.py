"""Get label query."""

from uuid import UUID
from app.application.dto.label_dto import LabelResponse
from app.domain.ports.repositories.label_repository import LabelRepository


class GetLabelQueryService:
    """Query service for getting a label."""

    def __init__(self, label_repository: LabelRepository):
        self._label_repository = label_repository

    async def execute(self, label_id: UUID) -> LabelResponse:
        """Get a label by ID."""
        label = await self._label_repository.find_by_id(label_id)
        if not label:
            raise ValueError("Label not found")

        return LabelResponse(
            id=str(label.id),
            name=label.name,
            color=label.color,
            description=label.description,
        )

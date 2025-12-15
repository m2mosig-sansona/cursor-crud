"""List labels query."""

from app.application.dto.label_dto import LabelResponse
from app.domain.ports.repositories.label_repository import LabelRepository


class ListLabelsQueryService:
    """Query service for listing labels."""

    def __init__(self, label_repository: LabelRepository):
        self._label_repository = label_repository

    async def execute(self) -> list[LabelResponse]:
        """List all labels."""
        labels = await self._label_repository.find_all()
        return [
            LabelResponse(
                id=str(label.id),
                name=label.name,
                color=label.color,
                description=label.description,
            )
            for label in labels
        ]

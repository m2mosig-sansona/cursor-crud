"""Update label command."""

from uuid import UUID
from app.application.dto.label_dto import UpdateLabelDTO
from app.domain.ports.repositories.label_repository import LabelRepository


class UpdateLabelInteractor:
    """Interactor for updating a label."""

    def __init__(self, label_repository: LabelRepository):
        self._label_repository = label_repository

    async def execute(self, label_id: UUID, dto: UpdateLabelDTO) -> None:
        """Update a label."""
        label = await self._label_repository.find_by_id(label_id)
        if not label:
            raise ValueError("Label not found")

        # Check uniqueness if updating name
        if dto.name is not None:
            existing = await self._label_repository.find_by_name(dto.name)
            if existing and existing.id != label_id:
                raise ValueError("Label name already exists")

        label.update(
            name=dto.name,
            color=dto.color,
            description=dto.description,
        )

        await self._label_repository.save(label)

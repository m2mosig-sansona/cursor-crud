"""Create label command."""

from app.application.dto.label_dto import CreateLabelDTO
from app.domain.entities.label import Label
from app.domain.ports.repositories.label_repository import LabelRepository


class CreateLabelInteractor:
    """Interactor for creating a label."""

    def __init__(self, label_repository: LabelRepository):
        self._label_repository = label_repository

    async def execute(self, dto: CreateLabelDTO) -> Label:
        """Create a new label."""
        # Check uniqueness
        existing = await self._label_repository.find_by_name(dto.name)
        if existing:
            raise ValueError("Label name already exists")

        label = Label.create(
            name=dto.name,
            color=dto.color,
            description=dto.description,
        )

        await self._label_repository.save(label)
        return label

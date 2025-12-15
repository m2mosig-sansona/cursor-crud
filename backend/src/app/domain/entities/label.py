"""Label entity."""

from dataclasses import dataclass
from uuid import UUID
from app.domain.entities.base import BaseEntity


@dataclass
class Label(BaseEntity):
    """Label entity."""

    name: str
    color: str  # Hex color code
    description: str | None = None

    @classmethod
    def create(cls, name: str, color: str, description: str | None = None) -> "Label":
        """Create a new label."""
        if not name or len(name.strip()) == 0:
            raise ValueError("Label name cannot be empty")
        if not color.startswith("#") or len(color) != 7:
            raise ValueError("Color must be a valid hex color code (e.g., #FF5733)")
        return cls(
            id=cls.generate_id(),
            name=name.strip(),
            color=color.upper(),
            description=description,
        )

    def update(
        self,
        name: str | None = None,
        color: str | None = None,
        description: str | None = None,
    ) -> None:
        """Update label fields."""
        if name is not None:
            if not name or len(name.strip()) == 0:
                raise ValueError("Label name cannot be empty")
            self.name = name.strip()
        if color is not None:
            if not color.startswith("#") or len(color) != 7:
                raise ValueError("Color must be a valid hex color code (e.g., #FF5733)")
            self.color = color.upper()
        if description is not None:
            self.description = description

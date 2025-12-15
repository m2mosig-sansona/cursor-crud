"""Base entity class."""

from dataclasses import dataclass
from uuid import UUID, uuid4


@dataclass
class BaseEntity:
    """Base entity with ID."""

    id: UUID

    @classmethod
    def generate_id(cls) -> UUID:
        """Generate a new UUID."""
        return uuid4()

    def __eq__(self, other: object) -> bool:
        """Entities are equal by ID."""
        if not isinstance(other, BaseEntity):
            return False
        return self.id == other.id

    def __hash__(self) -> int:
        """Hash based on ID."""
        return hash(self.id)

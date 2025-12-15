"""Label DTOs."""

from dataclasses import dataclass
from typing import TypedDict


@dataclass
class CreateLabelDTO:
    """DTO for creating a label."""

    name: str
    color: str
    description: str | None = None


@dataclass
class UpdateLabelDTO:
    """DTO for updating a label."""

    name: str | None = None
    color: str | None = None
    description: str | None = None


class LabelResponse(TypedDict):
    """Response DTO for label."""

    id: str
    name: str
    color: str
    description: str | None

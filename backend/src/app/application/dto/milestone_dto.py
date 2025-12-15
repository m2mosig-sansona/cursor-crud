"""Milestone DTOs."""

from dataclasses import dataclass
from datetime import datetime
from typing import TypedDict
from uuid import UUID


@dataclass
class CreateMilestoneDTO:
    """DTO for creating a milestone."""

    title: str
    description: str | None = None
    due_date: datetime | None = None


@dataclass
class UpdateMilestoneDTO:
    """DTO for updating a milestone."""

    title: str | None = None
    description: str | None = None
    due_date: datetime | None = None
    is_completed: bool | None = None


class MilestoneResponse(TypedDict):
    """Response DTO for milestone."""

    id: str
    title: str
    description: str | None
    due_date: str | None  # ISO format string
    is_completed: bool

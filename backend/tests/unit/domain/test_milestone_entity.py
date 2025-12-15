"""Tests for Milestone entity."""

import pytest
from datetime import datetime
from app.domain.entities.milestone import Milestone


def test_milestone_create():
    """Test creating a milestone."""
    milestone = Milestone.create(
        title="Test Milestone",
        description="Test description",
        due_date=datetime(2024, 12, 31)
    )
    
    assert milestone.title == "Test Milestone"
    assert milestone.description == "Test description"
    assert milestone.due_date == datetime(2024, 12, 31)
    assert milestone.is_completed is False
    assert milestone.id is not None


def test_milestone_create_empty_title():
    """Test creating a milestone with empty title."""
    with pytest.raises(ValueError, match="Title cannot be empty"):
        Milestone.create(title="")


def test_milestone_update():
    """Test updating a milestone."""
    milestone = Milestone.create(title="Original")
    
    milestone.update(
        title="Updated",
        description="New description",
        is_completed=True
    )
    
    assert milestone.title == "Updated"
    assert milestone.description == "New description"
    assert milestone.is_completed is True

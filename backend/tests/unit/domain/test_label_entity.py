"""Tests for Label entity."""

import pytest
from app.domain.entities.label import Label


def test_label_create():
    """Test creating a label."""
    label = Label.create(
        name="bug",
        color="#FF5733",
        description="Bug label"
    )
    
    assert label.name == "bug"
    assert label.color == "#FF5733"
    assert label.description == "Bug label"
    assert label.id is not None


def test_label_create_empty_name():
    """Test creating a label with empty name."""
    with pytest.raises(ValueError, match="Label name cannot be empty"):
        Label.create(name="", color="#FF5733")


def test_label_create_invalid_color():
    """Test creating a label with invalid color."""
    with pytest.raises(ValueError, match="Color must be a valid hex color code"):
        Label.create(name="bug", color="FF5733")  # Missing #
    
    with pytest.raises(ValueError, match="Color must be a valid hex color code"):
        Label.create(name="bug", color="#FF57")  # Too short


def test_label_color_uppercase():
    """Test that color is converted to uppercase."""
    label = Label.create(name="bug", color="#ff5733")
    assert label.color == "#FF5733"

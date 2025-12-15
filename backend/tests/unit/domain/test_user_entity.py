"""Tests for User entity."""

import pytest
from uuid import uuid4
from app.domain.entities.user import User


def test_user_create():
    """Test creating a user."""
    user = User.create(
        username="testuser",
        email="test@example.com",
        full_name="Test User"
    )
    
    assert user.username == "testuser"
    assert user.email == "test@example.com"
    assert user.full_name == "Test User"
    assert user.id is not None


def test_user_create_short_username():
    """Test creating a user with too short username."""
    with pytest.raises(ValueError, match="Username must be at least 3 characters"):
        User.create(username="ab", email="test@example.com")


def test_user_create_invalid_email():
    """Test creating a user with invalid email."""
    with pytest.raises(ValueError, match="Invalid email format"):
        User.create(username="testuser", email="invalid-email")


def test_user_update():
    """Test updating a user."""
    user = User.create(username="testuser", email="test@example.com")
    
    user.update(username="newuser", email="new@example.com", full_name="New Name")
    
    assert user.username == "newuser"
    assert user.email == "new@example.com"
    assert user.full_name == "New Name"


def test_user_equality():
    """Test user equality by ID."""
    user1 = User.create(username="user1", email="user1@example.com")
    user2 = User.create(username="user2", email="user2@example.com")
    user1_copy = User(id=user1.id, username="different", email="different@example.com")
    
    assert user1 == user1_copy
    assert user1 != user2

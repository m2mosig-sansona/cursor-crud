"""Integration tests for user repository."""

import pytest
from uuid import uuid4
from app.domain.entities.user import User
from app.infrastructure.adapters.repositories.sqlalchemy_user_repository import SQLAlchemyUserRepository


@pytest.mark.asyncio
async def test_save_and_find_user(db_session):
    """Test saving and finding a user."""
    repo = SQLAlchemyUserRepository(db_session)
    
    user = User.create(username="testuser", email="test@example.com")
    await repo.save(user)
    await db_session.commit()
    
    found = await repo.find_by_id(user.id)
    assert found is not None
    assert found.username == "testuser"
    assert found.email == "test@example.com"


@pytest.mark.asyncio
async def test_find_by_username(db_session):
    """Test finding user by username."""
    repo = SQLAlchemyUserRepository(db_session)
    
    user = User.create(username="testuser", email="test@example.com")
    await repo.save(user)
    await db_session.commit()
    
    found = await repo.find_by_username("testuser")
    assert found is not None
    assert found.username == "testuser"


@pytest.mark.asyncio
async def test_find_all_users(db_session):
    """Test finding all users."""
    repo = SQLAlchemyUserRepository(db_session)
    
    user1 = User.create(username="user1", email="user1@example.com")
    user2 = User.create(username="user2", email="user2@example.com")
    
    await repo.save(user1)
    await repo.save(user2)
    await db_session.commit()
    
    users = await repo.find_all()
    assert len(users) == 2


@pytest.mark.asyncio
async def test_delete_user(db_session):
    """Test deleting a user."""
    repo = SQLAlchemyUserRepository(db_session)
    
    user = User.create(username="testuser", email="test@example.com")
    await repo.save(user)
    await db_session.commit()
    
    await repo.delete(user.id)
    await db_session.commit()
    
    found = await repo.find_by_id(user.id)
    assert found is None

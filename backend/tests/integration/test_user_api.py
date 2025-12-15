"""Integration tests for user API endpoints."""

import pytest
from fastapi import status


@pytest.mark.asyncio
async def test_create_user(client):
    """Test creating a user via API."""
    response = await client.post(
        "/api/v1/users/",
        json={
            "username": "testuser",
            "email": "test@example.com",
            "full_name": "Test User"
        }
    )
    
    assert response.status_code == status.HTTP_201_CREATED
    assert "id" in response.json()
    assert response.json()["status"] == "created"


@pytest.mark.asyncio
async def test_create_user_duplicate_username(client):
    """Test creating a user with duplicate username."""
    # Create first user
    await client.post(
        "/api/v1/users/",
        json={"username": "testuser", "email": "test1@example.com"}
    )
    
    # Try to create second user with same username
    response = await client.post(
        "/api/v1/users/",
        json={"username": "testuser", "email": "test2@example.com"}
    )
    
    assert response.status_code == status.HTTP_400_BAD_REQUEST


@pytest.mark.asyncio
async def test_list_users(client):
    """Test listing users."""
    # Create a user first
    await client.post(
        "/api/v1/users/",
        json={"username": "testuser", "email": "test@example.com"}
    )
    
    response = await client.get("/api/v1/users/")
    
    assert response.status_code == status.HTTP_200_OK
    assert isinstance(response.json(), list)
    assert len(response.json()) > 0


@pytest.mark.asyncio
async def test_get_user(client):
    """Test getting a user by ID."""
    # Create a user
    create_response = await client.post(
        "/api/v1/users/",
        json={"username": "testuser", "email": "test@example.com"}
    )
    user_id = create_response.json()["id"]
    
    # Get the user
    response = await client.get(f"/api/v1/users/{user_id}")
    
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["username"] == "testuser"
    assert response.json()["email"] == "test@example.com"


@pytest.mark.asyncio
async def test_update_user(client):
    """Test updating a user."""
    # Create a user
    create_response = await client.post(
        "/api/v1/users/",
        json={"username": "testuser", "email": "test@example.com"}
    )
    user_id = create_response.json()["id"]
    
    # Update the user
    response = await client.put(
        f"/api/v1/users/{user_id}",
        json={"username": "updateduser", "full_name": "Updated Name"}
    )
    
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["status"] == "updated"
    
    # Verify update
    get_response = await client.get(f"/api/v1/users/{user_id}")
    assert get_response.json()["username"] == "updateduser"


@pytest.mark.asyncio
async def test_delete_user(client):
    """Test deleting a user."""
    # Create a user
    create_response = await client.post(
        "/api/v1/users/",
        json={"username": "testuser", "email": "test@example.com"}
    )
    user_id = create_response.json()["id"]
    
    # Delete the user
    response = await client.delete(f"/api/v1/users/{user_id}")
    
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["status"] == "deleted"
    
    # Verify deletion
    get_response = await client.get(f"/api/v1/users/{user_id}")
    assert get_response.status_code == status.HTTP_404_NOT_FOUND

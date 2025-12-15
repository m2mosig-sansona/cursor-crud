"""Integration tests for milestone API endpoints."""

import pytest
from fastapi import status


@pytest.mark.asyncio
async def test_create_milestone(client):
    """Test creating a milestone."""
    response = await client.post(
        "/api/v1/milestones/",
        json={
            "title": "Test Milestone",
            "description": "Test description"
        }
    )
    
    assert response.status_code == status.HTTP_201_CREATED
    assert "id" in response.json()


@pytest.mark.asyncio
async def test_list_milestones(client):
    """Test listing milestones."""
    # Create a milestone first
    await client.post(
        "/api/v1/milestones/",
        json={"title": "Test Milestone"}
    )
    
    response = await client.get("/api/v1/milestones/")
    
    assert response.status_code == status.HTTP_200_OK
    assert isinstance(response.json(), list)
    assert len(response.json()) > 0


@pytest.mark.asyncio
async def test_get_milestone(client):
    """Test getting a milestone by ID."""
    # Create a milestone
    create_response = await client.post(
        "/api/v1/milestones/",
        json={"title": "Test Milestone"}
    )
    milestone_id = create_response.json()["id"]
    
    # Get the milestone
    response = await client.get(f"/api/v1/milestones/{milestone_id}")
    
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["title"] == "Test Milestone"


@pytest.mark.asyncio
async def test_update_milestone(client):
    """Test updating a milestone."""
    # Create a milestone
    create_response = await client.post(
        "/api/v1/milestones/",
        json={"title": "Original Title"}
    )
    milestone_id = create_response.json()["id"]
    
    # Update the milestone
    response = await client.put(
        f"/api/v1/milestones/{milestone_id}",
        json={"title": "Updated Title", "is_completed": True}
    )
    
    assert response.status_code == status.HTTP_200_OK
    
    # Verify update
    get_response = await client.get(f"/api/v1/milestones/{milestone_id}")
    assert get_response.json()["title"] == "Updated Title"
    assert get_response.json()["is_completed"] is True

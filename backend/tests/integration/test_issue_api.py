"""Integration tests for issue API endpoints."""

import pytest
from fastapi import status


@pytest.mark.asyncio
async def test_create_issue(client):
    """Test creating an issue."""
    # First create a user (author)
    user_response = await client.post(
        "/api/v1/users/",
        json={"username": "author", "email": "author@example.com"}
    )
    author_id = user_response.json()["id"]
    
    # Create an issue
    response = await client.post(
        "/api/v1/issues/",
        json={
            "title": "Test Issue",
            "description": "Test description",
            "author_id": author_id
        }
    )
    
    assert response.status_code == status.HTTP_201_CREATED
    assert "id" in response.json()


@pytest.mark.asyncio
async def test_create_issue_with_milestone(client):
    """Test creating an issue with a milestone."""
    # Create user
    user_response = await client.post(
        "/api/v1/users/",
        json={"username": "author", "email": "author@example.com"}
    )
    author_id = user_response.json()["id"]
    
    # Create milestone
    milestone_response = await client.post(
        "/api/v1/milestones/",
        json={"title": "Test Milestone"}
    )
    milestone_id = milestone_response.json()["id"]
    
    # Create issue with milestone
    response = await client.post(
        "/api/v1/issues/",
        json={
            "title": "Test Issue",
            "author_id": author_id,
            "milestone_id": milestone_id
        }
    )
    
    assert response.status_code == status.HTTP_201_CREATED


@pytest.mark.asyncio
async def test_add_assignee_to_issue(client):
    """Test adding an assignee to an issue."""
    # Create user (author)
    author_response = await client.post(
        "/api/v1/users/",
        json={"username": "author", "email": "author@example.com"}
    )
    author_id = author_response.json()["id"]
    
    # Create assignee
    assignee_response = await client.post(
        "/api/v1/users/",
        json={"username": "assignee", "email": "assignee@example.com"}
    )
    assignee_id = assignee_response.json()["id"]
    
    # Create issue
    issue_response = await client.post(
        "/api/v1/issues/",
        json={"title": "Test Issue", "author_id": author_id}
    )
    issue_id = issue_response.json()["id"]
    
    # Add assignee
    response = await client.post(
        f"/api/v1/issues/{issue_id}/assignees/{assignee_id}"
    )
    
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["status"] == "assignee added"
    
    # Verify assignee was added
    get_response = await client.get(f"/api/v1/issues/{issue_id}")
    assert assignee_id in get_response.json()["assignee_ids"]


@pytest.mark.asyncio
async def test_add_label_to_issue(client):
    """Test adding a label to an issue."""
    # Create user (author)
    author_response = await client.post(
        "/api/v1/users/",
        json={"username": "author", "email": "author@example.com"}
    )
    author_id = author_response.json()["id"]
    
    # Create label
    label_response = await client.post(
        "/api/v1/labels/",
        json={"name": "bug", "color": "#FF5733"}
    )
    label_id = label_response.json()["id"]
    
    # Create issue
    issue_response = await client.post(
        "/api/v1/issues/",
        json={"title": "Test Issue", "author_id": author_id}
    )
    issue_id = issue_response.json()["id"]
    
    # Add label
    response = await client.post(
        f"/api/v1/issues/{issue_id}/labels/{label_id}"
    )
    
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["status"] == "label added"
    
    # Verify label was added
    get_response = await client.get(f"/api/v1/issues/{issue_id}")
    assert label_id in get_response.json()["label_ids"]

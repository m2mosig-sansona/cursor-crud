"""Integration tests for label API endpoints."""

import pytest
from fastapi import status


@pytest.mark.asyncio
async def test_create_label(client):
    """Test creating a label."""
    response = await client.post(
        "/api/v1/labels/",
        json={
            "name": "bug",
            "color": "#FF5733",
            "description": "Bug label"
        }
    )
    
    assert response.status_code == status.HTTP_201_CREATED
    assert "id" in response.json()


def test_create_label_duplicate_name(client):
    """Test creating a label with duplicate name."""
    # Create first label
    client.post(
        "/api/v1/labels/",
        json={"name": "bug", "color": "#FF5733"}
    )
    
    # Try to create second label with same name
    response = client.post(
        "/api/v1/labels/",
        json={"name": "bug", "color": "#00FF00"}
    )
    
    assert response.status_code == status.HTTP_400_BAD_REQUEST


def test_list_labels(client):
    """Test listing labels."""
    # Create a label first
    client.post(
        "/api/v1/labels/",
        json={"name": "bug", "color": "#FF5733"}
    )
    
    response = client.get("/api/v1/labels/")
    
    assert response.status_code == status.HTTP_200_OK
    assert isinstance(response.json(), list)
    assert len(response.json()) > 0

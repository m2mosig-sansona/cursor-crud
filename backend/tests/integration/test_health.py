"""Integration tests for health check endpoint."""

import pytest
from fastapi import status


@pytest.mark.asyncio
async def test_health_check(client):
    """Test health check endpoint."""
    response = await client.get("/api/v1/health/")
    
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {"status": "ok"}

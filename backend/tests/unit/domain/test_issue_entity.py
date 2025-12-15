"""Tests for Issue entity."""

import pytest
from uuid import uuid4
from app.domain.entities.issue import Issue


def test_issue_create():
    """Test creating an issue."""
    author_id = uuid4()
    issue = Issue.create(
        title="Test Issue",
        author_id=author_id,
        description="Test description"
    )
    
    assert issue.title == "Test Issue"
    assert issue.author_id == author_id
    assert issue.description == "Test description"
    assert issue.status == "open"
    assert issue.assignee_ids == set()
    assert issue.label_ids == set()
    assert issue.id is not None


def test_issue_create_empty_title():
    """Test creating an issue with empty title."""
    with pytest.raises(ValueError, match="Title cannot be empty"):
        Issue.create(title="", author_id=uuid4())


def test_issue_add_assignee():
    """Test adding an assignee to an issue."""
    issue = Issue.create(title="Test", author_id=uuid4())
    assignee_id = uuid4()
    
    issue.add_assignee(assignee_id)
    
    assert assignee_id in issue.assignee_ids


def test_issue_remove_assignee():
    """Test removing an assignee from an issue."""
    issue = Issue.create(title="Test", author_id=uuid4())
    assignee_id = uuid4()
    
    issue.add_assignee(assignee_id)
    issue.remove_assignee(assignee_id)
    
    assert assignee_id not in issue.assignee_ids


def test_issue_add_label():
    """Test adding a label to an issue."""
    issue = Issue.create(title="Test", author_id=uuid4())
    label_id = uuid4()
    
    issue.add_label(label_id)
    
    assert label_id in issue.label_ids


def test_issue_update_status():
    """Test updating issue status."""
    issue = Issue.create(title="Test", author_id=uuid4())
    
    issue.update(status="closed")
    
    assert issue.status == "closed"


def test_issue_update_invalid_status():
    """Test updating issue with invalid status."""
    issue = Issue.create(title="Test", author_id=uuid4())
    
    with pytest.raises(ValueError, match="Status must be one of"):
        issue.update(status="invalid")

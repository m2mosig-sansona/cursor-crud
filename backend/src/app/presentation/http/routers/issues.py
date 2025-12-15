"""Issue endpoints router."""

from typing import Annotated
from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from app.application.commands.create_issue import CreateIssueInteractor
from app.application.commands.update_issue import UpdateIssueInteractor
from app.application.commands.delete_issue import DeleteIssueInteractor
from app.application.commands.add_assignee_to_issue import AddAssigneeToIssueInteractor
from app.application.commands.remove_assignee_from_issue import RemoveAssigneeFromIssueInteractor
from app.application.commands.add_label_to_issue import AddLabelToIssueInteractor
from app.application.commands.remove_label_from_issue import RemoveLabelFromIssueInteractor
from app.application.queries.get_issue import GetIssueQueryService
from app.application.queries.list_issues import ListIssuesQueryService
from app.application.dto.issue_dto import CreateIssueDTO, UpdateIssueDTO
from app.presentation.http.dependencies import (
    get_issue_repository,
    get_user_repository,
    get_milestone_repository,
    get_label_repository,
)


router = APIRouter(
    prefix="/api/v1/issues",
    tags=["issues"],
)


class CreateIssueRequest(BaseModel):
    """Request model for creating an issue."""

    title: str
    description: str | None = None
    author_id: UUID
    milestone_id: UUID | None = None
    parent_issue_id: UUID | None = None


class UpdateIssueRequest(BaseModel):
    """Request model for updating an issue."""

    title: str | None = None
    description: str | None = None
    milestone_id: UUID | None = None
    status: str | None = None


@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_issue(
    request: CreateIssueRequest,
    issue_repository: Annotated[object, Depends(get_issue_repository)],
    user_repository: Annotated[object, Depends(get_user_repository)],
    milestone_repository: Annotated[object, Depends(get_milestone_repository)],
):
    """Create a new issue."""
    interactor = CreateIssueInteractor(issue_repository, user_repository, milestone_repository)
    try:
        dto = CreateIssueDTO(
            title=request.title,
            description=request.description,
            author_id=request.author_id,
            milestone_id=request.milestone_id,
            parent_issue_id=request.parent_issue_id,
        )
        issue = await interactor.execute(dto)
        return {"id": str(issue.id), "status": "created"}
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get("/")
async def list_issues(
    issue_repository: Annotated[object, Depends(get_issue_repository)],
):
    """List all issues."""
    query_service = ListIssuesQueryService(issue_repository)
    return await query_service.execute()


@router.get("/{issue_id}")
async def get_issue(
    issue_id: UUID,
    issue_repository: Annotated[object, Depends(get_issue_repository)],
):
    """Get an issue by ID."""
    query_service = GetIssueQueryService(issue_repository)
    try:
        return await query_service.execute(issue_id)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.put("/{issue_id}")
async def update_issue(
    issue_id: UUID,
    request: UpdateIssueRequest,
    issue_repository: Annotated[object, Depends(get_issue_repository)],
    milestone_repository: Annotated[object, Depends(get_milestone_repository)],
):
    """Update an issue."""
    interactor = UpdateIssueInteractor(issue_repository, milestone_repository)
    try:
        dto = UpdateIssueDTO(
            title=request.title,
            description=request.description,
            milestone_id=request.milestone_id,
            status=request.status,
        )
        await interactor.execute(issue_id, dto)
        return {"status": "updated"}
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.delete("/{issue_id}")
async def delete_issue(
    issue_id: UUID,
    issue_repository: Annotated[object, Depends(get_issue_repository)],
):
    """Delete an issue."""
    interactor = DeleteIssueInteractor(issue_repository)
    try:
        await interactor.execute(issue_id)
        return {"status": "deleted"}
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.post("/{issue_id}/assignees/{user_id}")
async def add_assignee(
    issue_id: UUID,
    user_id: UUID,
    issue_repository: Annotated[object, Depends(get_issue_repository)],
    user_repository: Annotated[object, Depends(get_user_repository)],
):
    """Add an assignee to an issue."""
    interactor = AddAssigneeToIssueInteractor(issue_repository, user_repository)
    try:
        await interactor.execute(issue_id, user_id)
        return {"status": "assignee added"}
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.delete("/{issue_id}/assignees/{user_id}")
async def remove_assignee(
    issue_id: UUID,
    user_id: UUID,
    issue_repository: Annotated[object, Depends(get_issue_repository)],
):
    """Remove an assignee from an issue."""
    interactor = RemoveAssigneeFromIssueInteractor(issue_repository)
    try:
        await interactor.execute(issue_id, user_id)
        return {"status": "assignee removed"}
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.post("/{issue_id}/labels/{label_id}")
async def add_label(
    issue_id: UUID,
    label_id: UUID,
    issue_repository: Annotated[object, Depends(get_issue_repository)],
    label_repository: Annotated[object, Depends(get_label_repository)],
):
    """Add a label to an issue."""
    interactor = AddLabelToIssueInteractor(issue_repository, label_repository)
    try:
        await interactor.execute(issue_id, label_id)
        return {"status": "label added"}
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.delete("/{issue_id}/labels/{label_id}")
async def remove_label(
    issue_id: UUID,
    label_id: UUID,
    issue_repository: Annotated[object, Depends(get_issue_repository)],
):
    """Remove a label from an issue."""
    interactor = RemoveLabelFromIssueInteractor(issue_repository)
    try:
        await interactor.execute(issue_id, label_id)
        return {"status": "label removed"}
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

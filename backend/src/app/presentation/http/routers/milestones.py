"""Milestone endpoints router."""

from typing import Annotated
from uuid import UUID
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from app.application.commands.create_milestone import CreateMilestoneInteractor
from app.application.commands.update_milestone import UpdateMilestoneInteractor
from app.application.commands.delete_milestone import DeleteMilestoneInteractor
from app.application.queries.get_milestone import GetMilestoneQueryService
from app.application.queries.list_milestones import ListMilestonesQueryService
from app.application.dto.milestone_dto import CreateMilestoneDTO, UpdateMilestoneDTO
from app.presentation.http.dependencies import get_milestone_repository


router = APIRouter(
    prefix="/api/v1/milestones",
    tags=["milestones"],
)


class CreateMilestoneRequest(BaseModel):
    """Request model for creating a milestone."""

    title: str
    description: str | None = None
    due_date: datetime | None = None


class UpdateMilestoneRequest(BaseModel):
    """Request model for updating a milestone."""

    title: str | None = None
    description: str | None = None
    due_date: datetime | None = None
    is_completed: bool | None = None


@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_milestone(
    request: CreateMilestoneRequest,
    milestone_repository: Annotated[object, Depends(get_milestone_repository)],
):
    """Create a new milestone."""
    interactor = CreateMilestoneInteractor(milestone_repository)
    try:
        dto = CreateMilestoneDTO(
            title=request.title,
            description=request.description,
            due_date=request.due_date,
        )
        milestone = await interactor.execute(dto)
        return {"id": str(milestone.id), "status": "created"}
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get("/")
async def list_milestones(
    milestone_repository: Annotated[object, Depends(get_milestone_repository)],
):
    """List all milestones."""
    query_service = ListMilestonesQueryService(milestone_repository)
    return await query_service.execute()


@router.get("/{milestone_id}")
async def get_milestone(
    milestone_id: UUID,
    milestone_repository: Annotated[object, Depends(get_milestone_repository)],
):
    """Get a milestone by ID."""
    query_service = GetMilestoneQueryService(milestone_repository)
    try:
        return await query_service.execute(milestone_id)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.put("/{milestone_id}")
async def update_milestone(
    milestone_id: UUID,
    request: UpdateMilestoneRequest,
    milestone_repository: Annotated[object, Depends(get_milestone_repository)],
):
    """Update a milestone."""
    interactor = UpdateMilestoneInteractor(milestone_repository)
    try:
        dto = UpdateMilestoneDTO(
            title=request.title,
            description=request.description,
            due_date=request.due_date,
            is_completed=request.is_completed,
        )
        await interactor.execute(milestone_id, dto)
        return {"status": "updated"}
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.delete("/{milestone_id}")
async def delete_milestone(
    milestone_id: UUID,
    milestone_repository: Annotated[object, Depends(get_milestone_repository)],
):
    """Delete a milestone."""
    interactor = DeleteMilestoneInteractor(milestone_repository)
    try:
        await interactor.execute(milestone_id)
        return {"status": "deleted"}
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))

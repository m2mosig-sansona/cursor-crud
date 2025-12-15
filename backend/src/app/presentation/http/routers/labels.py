"""Label endpoints router."""

from typing import Annotated
from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from app.application.commands.create_label import CreateLabelInteractor
from app.application.commands.update_label import UpdateLabelInteractor
from app.application.commands.delete_label import DeleteLabelInteractor
from app.application.queries.get_label import GetLabelQueryService
from app.application.queries.list_labels import ListLabelsQueryService
from app.application.dto.label_dto import CreateLabelDTO, UpdateLabelDTO
from app.presentation.http.dependencies import get_label_repository


router = APIRouter(
    prefix="/api/v1/labels",
    tags=["labels"],
)


class CreateLabelRequest(BaseModel):
    """Request model for creating a label."""

    name: str
    color: str
    description: str | None = None


class UpdateLabelRequest(BaseModel):
    """Request model for updating a label."""

    name: str | None = None
    color: str | None = None
    description: str | None = None


@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_label(
    request: CreateLabelRequest,
    label_repository: Annotated[object, Depends(get_label_repository)],
):
    """Create a new label."""
    interactor = CreateLabelInteractor(label_repository)
    try:
        dto = CreateLabelDTO(
            name=request.name,
            color=request.color,
            description=request.description,
        )
        label = await interactor.execute(dto)
        return {"id": str(label.id), "status": "created"}
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get("/")
async def list_labels(
    label_repository: Annotated[object, Depends(get_label_repository)],
):
    """List all labels."""
    query_service = ListLabelsQueryService(label_repository)
    return await query_service.execute()


@router.get("/{label_id}")
async def get_label(
    label_id: UUID,
    label_repository: Annotated[object, Depends(get_label_repository)],
):
    """Get a label by ID."""
    query_service = GetLabelQueryService(label_repository)
    try:
        return await query_service.execute(label_id)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.put("/{label_id}")
async def update_label(
    label_id: UUID,
    request: UpdateLabelRequest,
    label_repository: Annotated[object, Depends(get_label_repository)],
):
    """Update a label."""
    interactor = UpdateLabelInteractor(label_repository)
    try:
        dto = UpdateLabelDTO(
            name=request.name,
            color=request.color,
            description=request.description,
        )
        await interactor.execute(label_id, dto)
        return {"status": "updated"}
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.delete("/{label_id}")
async def delete_label(
    label_id: UUID,
    label_repository: Annotated[object, Depends(get_label_repository)],
):
    """Delete a label."""
    interactor = DeleteLabelInteractor(label_repository)
    try:
        await interactor.execute(label_id)
        return {"status": "deleted"}
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))

"""User endpoints router."""

from typing import Annotated
from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from app.application.commands.create_user import CreateUserInteractor
from app.application.commands.update_user import UpdateUserInteractor
from app.application.commands.delete_user import DeleteUserInteractor
from app.application.queries.get_user import GetUserQueryService
from app.application.queries.list_users import ListUsersQueryService
from app.application.dto.user_dto import CreateUserDTO, UpdateUserDTO
from app.presentation.http.dependencies import get_user_repository


router = APIRouter(
    prefix="/api/v1/users",
    tags=["users"],
)


class CreateUserRequest(BaseModel):
    """Request model for creating a user."""

    username: str
    email: str
    full_name: str | None = None


class UpdateUserRequest(BaseModel):
    """Request model for updating a user."""

    username: str | None = None
    email: str | None = None
    full_name: str | None = None


@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_user(
    request: CreateUserRequest,
    user_repository: Annotated[object, Depends(get_user_repository)],
):
    """Create a new user."""
    interactor = CreateUserInteractor(user_repository)
    try:
        dto = CreateUserDTO(
            username=request.username,
            email=request.email,
            full_name=request.full_name,
        )
        user = await interactor.execute(dto)
        return {"id": str(user.id), "status": "created"}
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get("/")
async def list_users(
    user_repository: Annotated[object, Depends(get_user_repository)],
):
    """List all users."""
    query_service = ListUsersQueryService(user_repository)
    return await query_service.execute()


@router.get("/{user_id}")
async def get_user(
    user_id: UUID,
    user_repository: Annotated[object, Depends(get_user_repository)],
):
    """Get a user by ID."""
    query_service = GetUserQueryService(user_repository)
    try:
        return await query_service.execute(user_id)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.put("/{user_id}")
async def update_user(
    user_id: UUID,
    request: UpdateUserRequest,
    user_repository: Annotated[object, Depends(get_user_repository)],
):
    """Update a user."""
    interactor = UpdateUserInteractor(user_repository)
    try:
        dto = UpdateUserDTO(
            username=request.username,
            email=request.email,
            full_name=request.full_name,
        )
        await interactor.execute(user_id, dto)
        return {"status": "updated"}
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.delete("/{user_id}")
async def delete_user(
    user_id: UUID,
    user_repository: Annotated[object, Depends(get_user_repository)],
):
    """Delete a user."""
    interactor = DeleteUserInteractor(user_repository)
    try:
        await interactor.execute(user_id)
        return {"status": "deleted"}
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))

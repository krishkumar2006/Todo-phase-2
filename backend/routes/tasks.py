from fastapi import APIRouter, Depends, Query
from typing import List, Optional
from sqlmodel import Session
from backend.database.session import get_db_session
from backend.dependencies.auth import get_current_user
from backend.services.task_service import TaskService
from backend.schemas.task import TaskResponse, TaskListResponse, TaskCreate, TaskUpdate
from backend.models.task import Task
from backend.utils.exceptions import forbidden_exception
from uuid import UUID

router = APIRouter()

@router.get("/{user_id}/tasks", response_model=TaskListResponse)
async def get_tasks(
    user_id: str,
    completed: Optional[bool] = Query(None, description="Filter by completion status"),
    current_user: str = Depends(get_current_user),
    session: Session = Depends(get_db_session)
):
    """
    Retrieve all tasks for the specified user.
    The user_id in the path must match the user_id from the JWT token.
    """
    # Verify that the requested user_id matches the authenticated user_id
    if user_id != current_user:
        raise forbidden_exception()

    task_service = TaskService(session)
    tasks = task_service.get_tasks_by_user(user_id, completed)

    return TaskListResponse(tasks=tasks, total=len(tasks))


@router.post("/{user_id}/tasks", response_model=TaskResponse, status_code=201)
async def create_task(
    user_id: str,
    task_create: TaskCreate,
    current_user: str = Depends(get_current_user),
    session: Session = Depends(get_db_session)
):
    """
    Create a new task for the specified user.
    The user_id in the path must match the user_id from the JWT token.
    """
    # Verify that the requested user_id matches the authenticated user_id
    if user_id != current_user:
        raise forbidden_exception()

    # Ensure the task is created for the authenticated user
    task_create.user_id = user_id

    task_service = TaskService(session)
    task = task_service.create_task(task_create)

    return task


@router.get("/{user_id}/tasks/{id}", response_model=TaskResponse)
async def get_task(
    user_id: str,
    id: UUID,
    current_user: str = Depends(get_current_user),
    session: Session = Depends(get_db_session)
):
    """
    Retrieve a specific task by ID for the specified user.
    The user_id in the path must match the user_id from the JWT token.
    """
    # Verify that the requested user_id matches the authenticated user_id
    if user_id != current_user:
        raise forbidden_exception()

    task_service = TaskService(session)
    task = task_service.get_task_by_id_and_user(id, user_id)

    return task


@router.put("/{user_id}/tasks/{id}", response_model=TaskResponse)
async def update_task(
    user_id: str,
    id: UUID,
    task_update: TaskUpdate,
    current_user: str = Depends(get_current_user),
    session: Session = Depends(get_db_session)
):
    """
    Update a specific task by ID for the specified user.
    The user_id in the path must match the user_id from the JWT token.
    """
    # Verify that the requested user_id matches the authenticated user_id
    if user_id != current_user:
        raise forbidden_exception()

    task_service = TaskService(session)
    task = task_service.update_task(id, user_id, task_update)

    return task


@router.delete("/{user_id}/tasks/{id}", status_code=204)
async def delete_task(
    user_id: str,
    id: UUID,
    current_user: str = Depends(get_current_user),
    session: Session = Depends(get_db_session)
):
    """
    Delete a specific task by ID for the specified user.
    The user_id in the path must match the user_id from the JWT token.
    """
    # Verify that the requested user_id matches the authenticated user_id
    if user_id != current_user:
        raise forbidden_exception()

    task_service = TaskService(session)
    task_service.delete_task(id, user_id)


@router.patch("/{user_id}/tasks/{id}/complete", response_model=TaskResponse)
async def toggle_task_completion(
    user_id: str,
    id: UUID,
    current_user: str = Depends(get_current_user),
    session: Session = Depends(get_db_session)
):
    """
    Toggle the completion status of a specific task by ID for the specified user.
    The user_id in the path must match the user_id from the JWT token.
    """
    # Verify that the requested user_id matches the authenticated user_id
    if user_id != current_user:
        raise forbidden_exception()

    task_service = TaskService(session)
    task = task_service.toggle_completion(id, user_id)

    return task
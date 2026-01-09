from typing import List, Optional
from sqlmodel import select, Session, update
from backend.models.task import Task, TaskCreate, TaskUpdate
from backend.utils.exceptions import TaskNotFoundException, ValidationError
from uuid import UUID
import logging

# Configure logging
logger = logging.getLogger(__name__)

class TaskService:
    """Service class to handle business logic for tasks"""

    def __init__(self, session: Session):
        self.session = session

    def create_task(self, task_create: TaskCreate) -> Task:
        """Create a new task"""
        logger.info(f"Creating new task for user {task_create.user_id}")

        # Validate title length
        if not (1 <= len(task_create.title) <= 200):
            logger.warning(f"Invalid title length for user {task_create.user_id}")
            raise ValidationError("Title must be between 1 and 200 characters")

        # Validate description length if provided
        if task_create.description and len(task_create.description) > 1000:
            logger.warning(f"Invalid description length for user {task_create.user_id}")
            raise ValidationError("Description must be no more than 1000 characters")

        task = Task.from_orm(task_create) if hasattr(Task, 'from_orm') else Task(**task_create.dict())
        self.session.add(task)
        self.session.commit()
        self.session.refresh(task)

        logger.info(f"Successfully created task {task.id} for user {task_create.user_id}")
        return task

    def get_tasks_by_user(self, user_id: str, completed: Optional[bool] = None) -> List[Task]:
        """Get all tasks for a specific user, optionally filtered by completion status"""
        logger.info(f"Retrieving tasks for user {user_id}, completed={completed}")

        query = select(Task).where(Task.user_id == user_id)

        if completed is not None:
            query = query.where(Task.completed == completed)

        tasks = self.session.exec(query).all()

        logger.info(f"Retrieved {len(tasks)} tasks for user {user_id}")
        return tasks

    def get_task_by_id_and_user(self, task_id: UUID, user_id: str) -> Task:
        """Get a specific task by ID and user ID to ensure user owns the task"""
        logger.info(f"Retrieving task {task_id} for user {user_id}")

        query = select(Task).where(Task.id == task_id, Task.user_id == user_id)
        task = self.session.exec(query).first()
        if not task:
            logger.warning(f"Task {task_id} not found for user {user_id}")
            raise TaskNotFoundException(str(task_id))

        logger.info(f"Successfully retrieved task {task_id} for user {user_id}")
        return task

    def update_task(self, task_id: UUID, user_id: str, task_update: TaskUpdate) -> Task:
        """Update a task if it belongs to the user"""
        logger.info(f"Updating task {task_id} for user {user_id}")

        # First get the task to ensure it exists and belongs to the user
        task = self.get_task_by_id_and_user(task_id, user_id)

        # Validate title length if provided
        if task_update.title is not None and not (1 <= len(task_update.title) <= 200):
            logger.warning(f"Invalid title length for task {task_id} update")
            raise ValidationError("Title must be between 1 and 200 characters")

        # Validate description length if provided
        if task_update.description is not None and len(task_update.description) > 1000:
            logger.warning(f"Invalid description length for task {task_id} update")
            raise ValidationError("Description must be no more than 1000 characters")

        # Update the task with the provided values
        update_data = task_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(task, field, value)

        # Update the updated_at timestamp
        from datetime import datetime
        task.updated_at = datetime.utcnow()

        self.session.add(task)
        self.session.commit()
        self.session.refresh(task)

        logger.info(f"Successfully updated task {task_id} for user {user_id}")
        return task

    def delete_task(self, task_id: UUID, user_id: str) -> bool:
        """Delete a task if it belongs to the user"""
        logger.info(f"Deleting task {task_id} for user {user_id}")

        task = self.get_task_by_id_and_user(task_id, user_id)
        self.session.delete(task)
        self.session.commit()

        logger.info(f"Successfully deleted task {task_id} for user {user_id}")
        return True

    def toggle_completion(self, task_id: UUID, user_id: str) -> Task:
        """Toggle the completion status of a task"""
        logger.info(f"Toggling completion status for task {task_id} for user {user_id}")

        task = self.get_task_by_id_and_user(task_id, user_id)
        new_status = not task.completed
        task.completed = new_status

        from datetime import datetime
        task.updated_at = datetime.utcnow()

        self.session.add(task)
        self.session.commit()
        self.session.refresh(task)

        logger.info(f"Successfully toggled completion status for task {task_id} for user {user_id}, new status: {new_status}")
        return task
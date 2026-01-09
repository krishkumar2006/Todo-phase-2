from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
import uuid

class TaskBase(BaseModel):
    title: str
    description: Optional[str] = None
    completed: bool = False

class TaskCreate(TaskBase):
    title: str
    user_id: str

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None

class TaskResponse(TaskBase):
    id: uuid.UUID
    user_id: str
    created_at: datetime
    updated_at: datetime

class TaskCompletionUpdate(BaseModel):
    completed: bool

class TaskListResponse(BaseModel):
    tasks: List[TaskResponse]
    total: int
from fastapi import HTTPException, status
from fastapi.responses import JSONResponse
from typing import Union
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Define custom exceptions
class TaskNotFoundException(Exception):
    def __init__(self, task_id: str):
        self.task_id = task_id
        super().__init__(f"Task with id {task_id} not found")

class UserMismatchException(Exception):
    def __init__(self):
        super().__init__("User ID in token does not match user ID in URL")

class ValidationError(Exception):
    def __init__(self, message: str):
        self.message = message
        super().__init__(message)

# Exception handlers
async def task_not_found_handler(request, exc: TaskNotFoundException):
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={"detail": f"Task with id {exc.task_id} not found"}
    )

async def user_mismatch_handler(request, exc: UserMismatchException):
    return JSONResponse(
        status_code=status.HTTP_403_FORBIDDEN,
        content={"detail": "User ID in token does not match user ID in URL"}
    )

async def validation_error_handler(request, exc: ValidationError):
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={"detail": exc.message}
    )

# HTTP Exception for unauthorized access
def unauthorized_exception(detail: str = "Could not validate credentials"):
    return HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail=detail,
        headers={"WWW-Authenticate": "Bearer"},
    )

# HTTP Exception for forbidden access
def forbidden_exception(detail: str = "User ID in token does not match user ID in URL"):
    return HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail=detail
    )
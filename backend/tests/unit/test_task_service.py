import pytest
from unittest.mock import MagicMock, patch
from backend.services.task_service import TaskService
from backend.models.task import TaskCreate
from backend.utils.exceptions import ValidationError

def test_create_task_validates_title_length():
    """Test that TaskService validates title length when creating a task"""
    # Create a mock session
    mock_session = MagicMock()
    
    # Create a TaskService instance with the mock session
    task_service = TaskService(mock_session)
    
    # Create a task with a title that's too long
    long_title = "a" * 201  # 201 characters, exceeding the 200 limit
    task_create = TaskCreate(title=long_title, user_id="test_user")
    
    # Expect a ValidationError to be raised
    with pytest.raises(ValidationError) as exc_info:
        task_service.create_task(task_create)
    
    # Verify the error message
    assert "Title must be between 1 and 200 characters" in str(exc_info.value)

def test_create_task_validates_description_length():
    """Test that TaskService validates description length when creating a task"""
    # Create a mock session
    mock_session = MagicMock()
    
    # Create a TaskService instance with the mock session
    task_service = TaskService(mock_session)
    
    # Create a task with a description that's too long
    long_description = "a" * 1001  # 1001 characters, exceeding the 1000 limit
    task_create = TaskCreate(title="Valid title", description=long_description, user_id="test_user")
    
    # Expect a ValidationError to be raised
    with pytest.raises(ValidationError) as exc_info:
        task_service.create_task(task_create)
    
    # Verify the error message
    assert "Description must be no more than 1000 characters" in str(exc_info.value)

def test_update_task_validates_title_length():
    """Test that TaskService validates title length when updating a task"""
    # Create a mock session
    mock_session = MagicMock()
    
    # Create a TaskService instance with the mock session
    task_service = TaskService(mock_session)
    
    # Mock the get_task_by_id_and_user method to return a valid task
    with patch.object(task_service, 'get_task_by_id_and_user') as mock_get_task:
        from backend.models.task import Task
        from uuid import UUID
        mock_task = Task(id=UUID(int=1), user_id="test_user", title="old title", completed=False)
        mock_get_task.return_value = mock_task
        
        # Create an update with a title that's too long
        long_title = "a" * 201  # 201 characters, exceeding the 200 limit
        from backend.models.task import TaskUpdate
        task_update = TaskUpdate(title=long_title)
        
        # Expect a ValidationError to be raised
        with pytest.raises(ValidationError) as exc_info:
            task_service.update_task(UUID(int=1), "test_user", task_update)
        
        # Verify the error message
        assert "Title must be between 1 and 200 characters" in str(exc_info.value)
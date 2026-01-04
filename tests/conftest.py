import pytest
from pathlib import Path
from src.storage import JSONStorage
from src.service import TodoService

@pytest.fixture
def temp_db_path(tmp_path):
    """Returns a path to a temporary tasks.json file."""
    return tmp_path / "tasks.json"

@pytest.fixture
def storage(temp_db_path):
    """Returns a JSONStorage instance using the temp file."""
    return JSONStorage(temp_db_path)

@pytest.fixture
def service(storage):
    """Returns a TodoService instance with the temp storage."""
    return TodoService(storage)

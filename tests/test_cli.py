from typer.testing import CliRunner
from src.cli import app, service
from src.storage import JSONStorage
import pytest
from src.models import TaskStatus

runner = CliRunner()

@pytest.fixture
def mock_cli_service(service, monkeypatch):
    monkeypatch.setattr("src.cli.service", service)
    return service

def test_cli_add(mock_cli_service):
    result = runner.invoke(app, ["add", "Buy Coffee", "--description", "Hot"])
    assert result.exit_code == 0
    assert "Task added" in result.stdout
    assert "Buy Coffee" in result.stdout
    
    tasks = mock_cli_service.list_tasks()
    assert len(tasks) == 1
    assert tasks[0].title == "Buy Coffee"

def test_cli_list(mock_cli_service):
    mock_cli_service.add_task("Task A")
    result = runner.invoke(app, ["list"])
    assert result.exit_code == 0
    assert "Task A" in result.stdout
    assert "Pending" in result.stdout

def test_cli_complete(mock_cli_service):
    task = mock_cli_service.add_task("Finish me")
    result = runner.invoke(app, ["complete", str(task.id)])
    assert result.exit_code == 0
    assert f"Task {task.id} marked as Done" in result.stdout
    
    tasks = mock_cli_service.list_tasks()
    assert tasks[0].status == TaskStatus.DONE

def test_cli_delete(mock_cli_service):
    task = mock_cli_service.add_task("Delete me")
    result = runner.invoke(app, ["delete", str(task.id)])
    assert result.exit_code == 0
    assert f"Task {task.id} deleted" in result.stdout
    
    assert len(mock_cli_service.list_tasks()) == 0

def test_cli_update(mock_cli_service):
    task = mock_cli_service.add_task("Old Title")
    result = runner.invoke(app, ["update", str(task.id), "--title", "New Title"])
    assert result.exit_code == 0
    assert f"Task {task.id} updated" in result.stdout
    
    loaded = mock_cli_service.get_task(task.id)
    assert loaded.title == "New Title"

def test_cli_view(mock_cli_service):
    task = mock_cli_service.add_task("View Me", "Detailed Description")
    result = runner.invoke(app, ["view", str(task.id)])
    assert result.exit_code == 0
    assert "View Me" in result.stdout
    assert "Detailed Description" in result.stdout
    assert "Pending" in result.stdout

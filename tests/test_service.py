from src.models import TaskStatus

def test_add_task(service):
    task = service.add_task("Buy Milk", "2% fat")
    assert task.id == 1
    assert task.title == "Buy Milk"
    assert task.description == "2% fat"
    assert task.status == TaskStatus.PENDING
    
    # Verify persistence
    loaded = service.storage.load_tasks()
    assert len(loaded) == 1
    assert loaded[0].title == "Buy Milk"

def test_list_tasks(service):
    service.add_task("Task 1")
    service.add_task("Task 2")
    
    tasks = service.list_tasks()
    assert len(tasks) == 2
    assert tasks[0].title == "Task 1"
    assert tasks[1].title == "Task 2"

def test_complete_task(service):
    task = service.add_task("To be done")
    assert task.status == TaskStatus.PENDING
    
    updated = service.complete_task(task.id)
    assert updated.status == TaskStatus.DONE
    
    # Verify persistence
    tasks = service.storage.load_tasks()
    assert tasks[0].status == TaskStatus.DONE
    
    # Test non-existent
    assert service.complete_task(999) is None

def test_delete_task(service):
    task = service.add_task("To be deleted")
    assert service.delete_task(task.id) is True
    assert len(service.list_tasks()) == 0
    
    assert service.delete_task(999) is False

def test_get_task(service):
    task = service.add_task("Find me")
    found = service.get_task(task.id)
    assert found is not None
    assert found.title == "Find me"
    
    assert service.get_task(999) is None

def test_update_task(service):
    task = service.add_task("Original Title", "Original Desc")
    
    # Update title only
    updated = service.update_task(task.id, title="New Title")
    assert updated.title == "New Title"
    assert updated.description == "Original Desc"
    
    # Update description only
    updated = service.update_task(task.id, description="New Desc")
    assert updated.title == "New Title"
    assert updated.description == "New Desc"
    
    # Verify persistence
    loaded = service.get_task(task.id)
    assert loaded.title == "New Title"
    assert loaded.description == "New Desc"
    
    assert service.update_task(999, title="Fail") is None

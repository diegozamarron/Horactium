from horactium import TaskRegistry, TaskNotFoundError, TaskAlreadyRegisteredError
import pytest

def test_add_and_run_function():
    def add(a,b) -> int:
        return a+b

    task_registry = TaskRegistry()
    task_registry.register("test", add)
    assert task_registry.run("test", 3, 3) == 6
    assert task_registry.run("test", a=3, b=3) == 6

def test_unknown_name_error():
    task_registry = TaskRegistry()
    with pytest.raises(TaskNotFoundError):
        task_registry.run("test")

def test_task_already_registered():
    task_registry = TaskRegistry()

    def add(a,b) -> int:
        return a+b

    task_registry.register("test", add)

    with pytest.raises(TaskAlreadyRegisteredError):
        task_registry.register("test", add)

def test_tasks_return():
    task_registry = TaskRegistry()

    def add(a,b) -> int:
        return a+b

    task_registry.register("test", add)
    task_registry.register("test2", add)
    task_registry.register("test3", add)

    assert task_registry.tasks() == ["test", "test2", "test3"]

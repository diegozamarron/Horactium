from horactium import TaskRegistry

def test_function() -> str:
    return "Hello from test_function"

task_registry = TaskRegistry()
task_registry.register("test", test_function)
print(task_registry.run("test"))
print(task_registry.run("tet"))
class TaskNotFound(Exception):
    pass

class TaskRegistry:
    def __init__(self):
        self._tasks = {}

    def register(self, name, function):
        self._tasks[name] = function

    def run(self, name, *args, **kwargs):
        if name not in self._tasks:
            raise TaskNotFound(f"no task with name {name} found")
        return self._tasks[name](*args, **kwargs)
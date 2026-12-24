class TaskNotFoundError(Exception):
    pass

class TaskAlreadyRegisteredError(Exception):
    pass

class TaskRegistry:
    def __init__(self):
        self._tasks = {}

    def register(self, name, function):
        if name in self._tasks:
            raise TaskAlreadyRegisteredError(f"task with name {name} already registered")
        self._tasks[name] = function

    def run(self, name, *args, **kwargs):
        if name not in self._tasks:
            raise TaskNotFoundError(f"no task with name {name} found")
        return self._tasks[name](*args, **kwargs)

    def tasks(self):
        return list(self._tasks)
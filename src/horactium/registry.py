class TaskRegistry:
    def __init__(self):
        self._tasks = {}

    def register(self, name, function):
        self._tasks[name] = function

    def run(self, name, *args, **kwargs):
        return self._tasks[name](*args, **kwargs)
# Horactium
[![CI](https://github.com/diegozamarron/Horactium/actions/workflows/ci.yml/badge.svg)](https://github.com/diegozamarron/Horactium/actions/workflows/ci.yml)

Register Python functions by name and run them. In development.

``` python
from horactium import TaskRegistry

def add(a,b) -> int:
    return a + b

tasks = TaskRegistry()
tasks.register("add", add)
print(tasks.run("add",2,3)) #5

```

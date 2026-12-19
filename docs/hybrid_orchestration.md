# Hybrid execution

`parslet.hybrid.execute_hybrid` is an experimental Python helper. It runs
ordinary tasks locally and sends tasks marked `remote=True` to an optional
Parsl backend. This is separate from the ordinary `parslet run` command.

Install the Parsl extra with `python -m pip install 'parslet[parsl]'`.
The default configuration runs Parsl on local threads; it does not send work
to a remote machine without a suitable Parsl configuration.

```python
from parslet import parslet_task
from parslet.hybrid import execute_hybrid

@parslet_task
def prepare():
    return 2

@parslet_task(remote=True)
def calculate(value):
    return value * 3

if __name__ == "__main__":
    print(execute_hybrid([calculate(prepare())]))
```

This example returns `[6]` using the default configuration. Review your
Parsl configuration and data handling before running tasks on another
machine. See the [compatibility guide](source/compatibility.rst) for simpler
runtime adapters and source conversion.

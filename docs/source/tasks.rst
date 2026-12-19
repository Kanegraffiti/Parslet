What Are Parslet Tasks?
=======================

Tasks are the heart of Parslet. They are the individual steps or "building blocks" of your automated workflow.

A task is just a regular Python function that you give a special ``@parslet_task`` decorator.

When you call a task function, it doesn't run right away. Instead, it returns a ``ParsletFuture`` object (think of it as an IOU for the result). You create your workflow by passing these IOUs into other tasks, which tells Parslet the order of operations.

A Simple Example
----------------

Let's build a simple workflow with a few tasks.

.. code-block:: python

   from parslet import parslet_task, ParsletFuture

   # This task squares a number.
   @parslet_task
   def square(x: int) -> int:
       return x * x

   # This task adds two numbers.
   @parslet_task
   def add(a: int, b: int) -> int:
       return a + b

   # Our main function defines the workflow.
   def main() -> list[ParsletFuture]:
       # Create two IOUs by calling the square task.
       # Parslet can run these at the same time!
       first = square(4)
       second = square(2)

       # Create a final IOU that depends on the first two.
       # Parslet will wait for them to finish before running this.
       return [add(first, second)]

The ``ParsletFuture`` objects are like little promises. The ``DAGRunner`` (Parslet's engine) figures out the right order to resolve these promises and runs the tasks on a thread pool.

It's also smart about your device's resources. It looks at your CPU, memory, and even your battery level to decide how many tasks to run at once. To learn more, see :doc:`battery_mode`.

What Happens When Things Go Wrong? (Error Handling)
---------------------------------------------------

If a task runs into an error and crashes, Parslet is designed to handle it gracefully.

Any tasks that were waiting for the failed task's result will be automatically skipped. You won't get a messy crash for the whole workflow.

If you try to get the result of a skipped task, Parslet will raise a friendly ``UpstreamTaskFailedError`` to let you know what happened.


For a friendly, step-by-step example, check out ``examples/hello.py``. For a more real-world pipeline, see ``examples/text_cleaner.py``.

Task settings
-------------

``@parslet_task`` accepts options when a task needs more than the defaults:

.. list-table::
   :header-rows: 1
   :widths: 37 63

   * - Settings
     - Purpose
   * - ``name``, ``allow_redefine``
     - Choose a registry name and explicitly permit replacing that name.
       The old ``protected`` option is deprecated.
   * - ``retries``, ``retry_delay_s``
     - Give an eligible failed task additional attempts, with an optional
       delay in seconds. Use retries carefully for tasks with side effects.
   * - ``cache``, ``version``
     - Store and reuse results for matching task names, inputs and versions.
       Caching is off by default; bump the version when task logic changes.
   * - ``contexts``
     - Require named conditions before this task starts. A new run is needed
       after a deferred task's conditions change.
   * - ``battery_sensitive``, ``energy_cost``, ``qos``, ``degradable``
     - Control battery checks and opt-in power policy; see :doc:`battery_mode`.
   * - ``allow_shell``
     - Permit a trusted task to invoke shell helpers. See :doc:`security`.
   * - ``remote``, ``deadline_s``
     - Metadata for hybrid helpers and energy-aware ordering respectively.
       They do not make the ordinary CLI run distributed or enforce a timeout.

Build dependencies by passing futures into other tasks, not by supplying
a list of names with the placeholder ``dependencies`` option.

Caching, retries and interrupted runs
-------------------------------------

.. code-block:: python

   from parslet import parslet_task

   @parslet_task(cache=True, version="2", retries=1, retry_delay_s=0.5)
   def scale_reading(value):
       return value * 5

Cache entries live in ``~/.parslet/cache`` or ``PARSLET_CACHE_DIR``.
Use ``parslet cache list`` to inspect them, and ``parslet cache clear``
to delete cached entries. Use ``--no-cache`` or set ``PARSLET_NO_CACHE``
to a non-empty value to disable the cache. Cached results are pickled; use
a directory you control. Only cache tasks whose results are safe to reuse
and whose correctness does not depend on rerunning side effects. The runner
can reuse a cache hit before checking live task admission, so do not use
caching as a way to enforce a context requirement.

The ``DAGRunner(checkpoint_file=...)`` Python option records task statuses.
It is not a general-purpose resume mechanism: the runner does not restore
return values for skipped nodes. It is not exposed as a CLI flag. Design
long-running tasks to be rerunnable and explicitly save important outputs.

Context scenes
--------------

All entries in a task's ``contexts`` list must match. Parslet detects
``network.online``, ``network.offline``, ``security.vpn``,
``power.ac``, ``power.battery``, ``time.day``, ``time.night``,
``time.weekend`` and ``time.office_hours`` (device local time).
Use a battery test such as ``battery>=60``, or prefix a context with
``!`` to require that it be inactive. Battery comparisons cannot succeed
without a reading. Enable your own tags with repeated ``--context``
options, a comma-separated ``PARSLET_CONTEXTS`` variable, or
``ContextOracle.register_detector()`` in Python.

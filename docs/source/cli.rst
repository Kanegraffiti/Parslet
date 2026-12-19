Parslet command-line reference
==============================

This reference describes the ``parslet`` command in 0.6.3. Start with
:doc:`install` if you do not have Parslet yet. The version installed on your
device is the authority for its options: use ``parslet --help`` or
``parslet run --help`` to check.

Commands
--------

.. list-table::
   :header-rows: 1
   :widths: 42 58

   * - Command
     - What it does
   * - ``parslet run WORKFLOW``
     - Run a Python file or an importable ``module:function`` reference.
   * - ``parslet update``
     - Upgrade a supported pip or pipx installation. See :doc:`install`.
   * - ``parslet contexts``
     - Show the device's named detectors and battery percentage if available.
   * - ``parslet cache list``
     - List cached entries in the active cache directory.
   * - ``parslet cache clear``
     - Delete cached task results in that directory. Workflows are not deleted.
   * - ``parslet convert``
     - Translate simple Parsl, Dask and Parslet workflows (experimental).
   * - ``parslet diagnose``
     - Print a locally available port; this is not a full system report.
   * - ``parslet examples``
     - List Python files in ``use_cases/`` relative to the current directory.
       Run it from a source checkout.
   * - ``parslet test``
     - Invoke pytest on ``tests/`` in a source checkout with pytest installed.
       Use ``python -m pytest`` for a CI exit status.
   * - ``parslet rad [IMAGE] [--out-dir DIRECTORY] [--simulate]``
     - Run the repository's demonstration graph from a source checkout;
       its default output directory is ``rad_results``. From that checkout,
       use ``python -m parslet.main_cli rad --simulate`` to make the example
       modules importable. It is not a medical diagnostic tool.

Running a workflow
------------------

A Python file uses its ``main()`` function, or a single
``@parslet_workflow`` entry if there is no ``main()``. Pass
``module:function`` to choose a named callable on the Python import path.
An entry takes no arguments from the CLI and returns a list of terminal
``ParsletFuture`` objects. Independent tasks can run in parallel.

.. code-block:: bash

   parslet run examples/hello.py
   parslet run my_package.workflow:build --max-workers 2
   parslet run examples/hello.py --simulate

All ``run`` options
---------------------

.. list-table::
   :header-rows: 1
   :widths: 36 64

   * - Option
     - Behaviour
   * - ``--simulate``
     - Build and print the DAG and available RAM/battery readings without
       executing task bodies. Importing the file and calling its entry point
       still run Python code.
   * - ``--monitor``
     - Show an updating task status table. Use a separate run for stats or a
       Concierge runbook; monitor mode does not write either report.
   * - ``--max-workers N``
     - Set the worker ceiling instead of accepting the device-based default.
   * - ``--battery-mode``
     - Adapt parallelism and defer optional work as power falls.
   * - ``--battery-low PERCENT``
     - Start conservation at this battery percentage (default 40).
   * - ``--battery-critical PERCENT``
     - Start critical conservation at this percentage (default 15).
   * - ``--force-battery``
     - Bypass battery-sensitive task checks and battery-mode rationing for this
       run. It does not make a declared battery context true.
   * - ``--failsafe-mode``
     - Try serial execution on certain resource failures. Not a replacement
       for task retry settings or error handling.
   * - ``--offline``
     - Block new Python sockets during execution. Not an operating-system
       network sandbox; imports, entry-point code and preflight occur outside
       this execution guard.
   * - ``--no-cache``
     - Do not read or write opted-in task caches for this run.
   * - ``--json-logs``
     - Format runner logs as JSON. Task prints and other CLI messages can
       still be plain text.
   * - ``--context NAME``
     - Manually enable a context; repeat for multiple tags.
   * - ``--concierge``
     - Print a context briefing before the run and a task ledger after it
       (the ledger is omitted in monitor and simulation modes).
   * - ``--concierge-runbook PATH``
     - Write context outcomes and timings to JSON after a non-monitor,
       non-simulated run.
   * - ``--export-png PATH``
     - Render the graph with Graphviz. Can be combined with ``--simulate``.
   * - ``--export-stats PATH``
     - Write ``task_statuses`` and ``task_execution_times`` to JSON after a
       non-monitor, non-simulated run.

For the power policy and report examples, see :doc:`battery_mode` and
:doc:`exporting`. For contexts, retries and caching, see :doc:`tasks`.
The CLI does not print every task return value automatically; print or save
outputs explicitly, or retrieve them through the Python API.

Experimental conversions
------------------------

Use one input/output pair at a time. The paths after the ``--to-*`` flags
are the output filenames.

.. code-block:: bash

   parslet convert --from-parsl input.py --to-parslet converted.py
   parslet convert --from-dask input.py --to-parslet converted.py
   parslet convert --from-parslet workflow.py --to-parsl workflow_parsl.py
   parslet convert --from-parslet workflow.py --to-dask workflow_dask.py

These are source translations for simple Python workflows, not equivalent
transfers of scheduler settings, Bash tasks or file staging. Review the
generated code before running it. See :doc:`compatibility`.

Older guides
------------

In 0.6.3, ``--checkpoint-file``, ``--export-dot``, ``--log-level``,
``--verbose``, and ``parslet export --dag`` are not supported CLI
commands or options. Use ``--simulate`` for a terminal graph,
``--export-png`` for a diagram, and see :doc:`tasks` for the distinction
between caching and the Python checkpoint interface.

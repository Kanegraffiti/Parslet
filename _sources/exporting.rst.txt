Exporting graphs and execution reports
======================================

These examples start in a Parslet source checkout. Replace
``examples/hello.py`` with your workflow path if you installed only the
package.

Graph preview and PNG
---------------------

Preview a workflow graph in the terminal without running its tasks:

.. code-block:: bash

   parslet run examples/hello.py --simulate

Install Graphviz and make sure ``dot -V`` works before adding PNG output.
The required Python package, ``pydot``, is installed with Parslet.

.. code-block:: bash

   parslet run examples/hello.py --simulate --export-png hello_dag.png

Without ``--simulate``, the graph is exported and the tasks are run.
A preview still imports the workflow and calls its entry function.
The installed CLI does not export DOT or replay files in version 0.6.3.

Timing and context reports
--------------------------

.. code-block:: bash

   parslet run examples/hello.py --export-stats stats.json
   python examples/tools/plot_stats.py stats.json
   parslet run examples/hello.py --concierge --concierge-runbook runbook.json

Stats record task statuses and execution times; the plot script displays
a timing chart in the terminal. The Concierge runbook adds context and
workflow information. Review its contents before sharing it.

The reporting commands need a completed run without ``--monitor`` or
``--simulate``; those modes do not write stats or runbooks. See :doc:`cli`
for the full command reference.

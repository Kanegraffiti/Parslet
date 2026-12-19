Running workflows safely
========================

Only run workflows, plugins and dependencies you trust. Parslet imports
workflow code and calls its entry function even to build a preview. Its
guards are safeguards for trusted local workflows, not a sandbox or a
guarantee against data leaks.

* Parslet has lightweight checks for workflow code and integrity. These
  checks do not replace reviewing the code you intend to run.
* Task names are registered once by default. Use
  ``@parslet_task(allow_redefine=True)`` only when a replacement is intended.
* Common shell helpers are guarded during task execution unless a trusted
  task opts in with ``allow_shell=True``.
* ``parslet run workflow.py --offline`` guards new Python socket creation
  during the run. It does not apply to module imports or workflow entry
  code. Use operating-system controls if you need enforced network isolation.
* Cache results can contain task data and are serialized with pickle. Do not
  point Parslet at cache files from an untrusted source. Review runbooks
  and exported results before sharing them.

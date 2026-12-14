# Changelog

## v0.6.3 - 2026-12-14

- Add `parslet update` for standard pip and pipx installations.
- Preserve direct, editable, and externally managed installations.

## Unreleased

- Reworked ``--battery-mode`` into a live battery-aware execution policy with
  normal, low, and critical power bands.
- Added configurable ``--battery-low`` and ``--battery-critical`` thresholds.
- Added energy/QoS-aware deferral while preserving urgent and non-degradable
  tasks, unrestricted AC operation, and safe behaviour when telemetry is
  unavailable.

## v0.6.1 - 2025-10-07
- Added ContextOracle scenes and `contexts` task metadata with CLI integration.
- Introduced Concierge orchestrator with pre-flight briefings and JSON runbooks.
- Expanded documentation and tests around luxury workflows and contextual gating.

## v0.6.0 - 2025-07-30
- Interop overhaul: initial IR model and Parsl bridge helpers

## v0.1.0 - 2025-04-10

- Full flake8 cleanup
- Logging refactor
- Test coverage boost
- Packaged with setup.py

## v0.2.0 - 2025-06-11
- Added automatic changelog update script
- Added GitHub Actions workflow running flake8 and pytest on Python 3.11
- test: patch scheduler resource functions

## v0.3.0 - 2025-06-11
- Added DAG Protection Mode with `protected` option for `@parslet_task`
- CLI flag `--force-redefine` allows overriding protected tasks

## v0.4.0 - 2025-07-01
- Added DEFCON security layer and plugin system

## v0.5.0 - 2025-07-02
- CLI monitoring and battery features
- Examples for RAD Parslet, CSV cleaner, photo enhancer
- CHALLENGE docs and improved adapters

## v0.5.1 - 2025-07-15
- Documentation updates and compatibility guide
- Added CLI tests and docs build badge

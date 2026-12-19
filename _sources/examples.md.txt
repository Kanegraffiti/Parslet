# Parslet workflow examples

Start with a [source checkout](install.md), then run these commands from the
repository root. The PyPI wheel installs the engine and CLI, not the example
tree. Use small throwaway files when trying an example that writes output.

## Arithmetic: your first DAG

```bash
parslet run examples/hello.py
parslet run examples/hello.py --simulate
```

The workflow runs two additions and two squaring tasks before combining
their results. Its final task logs `100`. Simulation only shows the graph
and resource information.

## Photo processing: grayscale and blur

Place a small image you can use as `input.png` in the repository root.

```bash
parslet run examples/image_filter.py --offline
```

Look for `output_filtered.png`. See [exporting](exporting.rst) if you also
want to render its graph.

## Cleaning and classifying a CSV

Create `input.csv` with this sample data:

```text
Ada,Ibadan,3

Tomi,Ibadan
```

```bash
parslet run examples/csv_clean_classify/workflow.py --offline
```

The example omits blank rows, adds a `good` or `bad` label based on the
number of columns, and writes `csv_results/clean.csv`.

## Video frame extraction

Install the example's optional dependencies with
`python -m pip install opencv-python numpy` on a platform that supports
them. Place a short, non-sensitive `video.mp4` in the repository root.

```bash
python examples/video_frames.py
```

The script writes PNG frames beneath `frames/`. This example uses Python
directly because its entry function needs a filename; `parslet run` does not
forward video arguments to workflows.

## Sensor data and local reports

```bash
parslet run examples/edge_mcu_sensor_processing.py --offline
```

The example generates synthetic readings, smooths the series and flags
changes. Look in `Parslet_Results/` for `clean_data.csv` and
`anomalies.json`. The separate [use-case guide](use_cases.rst) covers the
telecom-monitoring and solar-scheduling examples.

## RAD demonstration (not for medical use)

```bash
python -m parslet.main_cli rad --simulate
```

This is a graph preview for a toy imaging pipeline in the source checkout.
Its placeholder models and outputs are for testing the orchestration only.
They should not be used to interpret scans or make clinical decisions.

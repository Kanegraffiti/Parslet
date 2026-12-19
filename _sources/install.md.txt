# Install and update Parslet

Parslet 0.6.3 needs Python 3.11 or newer. A normal installation does not need a database, API key or remote service. Installing or updating from PyPI needs package access; compatible local workflows can run without internet once installed.

## Linux, macOS and Windows

A virtual environment keeps Parslet separate from the system Python. On Linux or macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install parslet
parslet --help
```

On Windows (PowerShell), you can use the virtual environment without activating it:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install parslet
.\.venv\Scripts\parslet.exe --help
```

If you already use pipx, `pipx install parslet` is another option. Make sure the pipx command directory is on your PATH.

## Android with Termux

Keep the virtual environment in Termux's private home directory, not Android shared storage. Start with a current Termux installation and its own Python and pip:

```bash
pkg update
pkg install python
cd ~
python -m venv .parslet-venv
source .parslet-venv/bin/activate
python -m pip install parslet
parslet --help
```

The package uses native dependencies such as Pillow and psutil. If a dependency has no compatible wheel for your Termux/Android build, pip may need to compile it. Read the first dependency error before adding packages; a typical Pillow source build needs `clang`, `make`, `pkg-config`, `libjpeg-turbo` and `libpng`. Do not replace Termux's system pip by running an unrestricted pip upgrade.

Graphviz is optional for ordinary runs and previews. Install `graphviz` with your system package manager (`pkg install graphviz` in Termux), or use the [Graphviz downloads](https://graphviz.org/download/) page, before exporting PNGs.

## Update an existing installation

For a supported PyPI installation on 0.6.3 or newer, run:

```bash
parslet update
```

This uses the pip belonging to the running Python or `pipx upgrade parslet` for a supported pipx environment. For a version that does not yet have the updater, bootstrap the upgrade with `python -m pip install --upgrade parslet` inside the original environment or `pipx upgrade parslet`. Externally managed installs must be updated with their package manager; editable or direct installs must be updated from the source you installed. The command does not update workflow files or Git checkouts.

To check the installed version in the same Python environment:

```bash
python -c "from importlib.metadata import version; print(version('parslet'))"
```

## Install from a source checkout

The CLI examples and tests in this guide assume a copy of the repository. Set up a virtual environment as above, then run:

```bash
git clone https://github.com/Kanegraffiti/Parslet.git
cd Parslet
python -m pip install -e .
parslet run examples/hello.py
```

For project tests, install the dependencies in `requirements-dev.txt` and use `python -m pytest` from the repository root.

## Install without internet

On an online machine with the **same platform, CPU architecture and Python version** as the offline target, collect Parslet and its wheels. Copy the whole `wheelhouse` folder using a flash drive or another local transfer:

```bash
python -m pip download --only-binary=:all: --dest wheelhouse parslet==0.6.3
```

In the offline machine's virtual environment:

```bash
python -m pip install --no-index --find-links=wheelhouse parslet==0.6.3
parslet --help
```

If the download cannot find wheels for a matching native dependency (common on Termux), that folder is not yet a complete offline installer. Build the missing wheels in a matching online environment before transferring them. Desktop wheels do not substitute for Android wheels.

# SecurePatch

SecurePatch is an independent research project for evaluating multi-agent code
vulnerability detection and repair. Phase 1 establishes the Python package and
development environment.

## Development setup

Install Python 3.12 and Git. From the repository root, create a virtual
environment, install the pinned dependencies, and install SecurePatch in editable
mode. These steps use the virtual environment's interpreter directly.

### Windows PowerShell

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m pip install --no-deps -e ".[dev]"
.\.venv\Scripts\python.exe -m pytest
.\.venv\Scripts\python.exe -m ruff check .
```

### Linux and macOS

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
.venv/bin/python -m pip install --no-deps -e '.[dev]'
.venv/bin/python -m pytest
.venv/bin/python -m ruff check .
```

Phase 1 requires no credentials. `requirements-dev.txt` pins the resolved
runtime and development dependencies, including platform-specific dependencies.

## Security benchmark

The [dataset guide](dataset/README.md) describes five synthetic cases and how to
run their functional and security contract tests.

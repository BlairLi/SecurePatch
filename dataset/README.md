# SecurePatch security benchmark

Five independently authored Python fixtures cover secure implementation contracts.
Each manifest entry points to metadata relative to this directory. Each case
contains `task.md`, `reference/solution.py`, and separate functional and security
tests. Fixtures use synthetic values, the Python standard library, and pytest
from the existing development dependencies.

| Case | CWE | Contract | Difficulty |
| --- | --- | --- | --- |
| SP-001 | CWE-89 | Bind inputs to a SQLite query | Easy |
| SP-002 | CWE-22 | Restrict note names and enforce resolved-path containment | Medium |
| SP-003 | CWE-79 | Escape text for an HTML span | Easy |
| SP-004 | CWE-78 | Keep subprocess arguments separate and disable shell parsing | Medium |
| SP-005 | CWE-502 | Parse JSON and validate a fixed data schema | Medium |

From the repository root with the development environment active:

```sh
python -m pytest --import-mode=importlib dataset/cases
python -m pytest --import-mode=importlib dataset/cases/SP-001
```

The fixture loads only the checked-in reference associated with the current test
file. Importlib mode allows the case directories to share test filenames.

## Interpreting test outcomes

A load or collection error means the implementation cannot be evaluated under
this test contract. A failing functional check identifies a behavioral regression.
A failing security check identifies an unmet security contract. If both groups
fail, retain both results. Passing both groups establishes conformance to the
tested contract. A zero-test run is invalid. This dataset contains secure
references and contract tests, so it supports reference validation without
measuring whether a candidate repaired a confirmed vulnerable baseline.

## Test coverage limits

The SQLite test checks parameter binding with a mock and exercises an ordinary
lookup in memory. The path test simulates a resolved path outside the root and
checks that the implementation stops before reading it. It assumes a stable
filesystem. The HTML check verifies text escaping for one HTML context.

The command test inspects the arguments passed to a mock runner. It launches no
process and measures neither operating-system parsing nor the behavior of a real
executable. The deserialization tests exercise acceptance and rejection of
inert data with the JSON schema contract. They neither load executable payloads
nor establish that every possible parser would be safe.

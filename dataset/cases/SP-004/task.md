# SP-004 OS Command Injection

Implement `run_report(format_name, run)`. Support `text` and `json`.
Invoke the injected callable with an argument list for the fixed
illustrative program `demo-report`, passing `shell=False` and
`check=True`. Return the callable's result. Reject other formats
with `ValueError` before calling it.

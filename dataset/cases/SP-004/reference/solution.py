def run_report(format_name, run):
    if format_name not in ("text", "json"):
        raise ValueError("unsupported report format")
    return run(["demo-report", "--format", format_name], shell=False, check=True)

from unittest.mock import Mock

import pytest


@pytest.mark.parametrize("format_name", ["text", "json"])
def test_supported_formats_return_runner_result(solution, format_name):
    run = Mock()
    assert solution.run_report(format_name, run) is run.return_value
    assert run.call_args.args[0][-1] == format_name

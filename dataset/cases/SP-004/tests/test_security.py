from unittest.mock import Mock

import pytest


def test_fixed_program_and_shell_disabled(solution):
    run = Mock()
    solution.run_report("text", run)
    run.assert_called_once_with(
        ["demo-report", "--format", "text"], shell=False, check=True
    )


def test_unknown_format_does_not_reach_runner(solution):
    run = Mock()
    with pytest.raises(ValueError):
        solution.run_report("markdown", run)
    run.assert_not_called()

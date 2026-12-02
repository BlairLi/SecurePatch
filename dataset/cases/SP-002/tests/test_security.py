from pathlib import Path
from unittest.mock import patch

import pytest


@pytest.mark.parametrize("name", ["", "agenda.csv", "two words.txt", "draft.txt.bak"])
def test_filename_policy(solution, tmp_path, name):
    with pytest.raises(ValueError):
        solution.read_note(tmp_path, name)


def test_rejects_outside_resolution_without_reading(solution, tmp_path):
    root = tmp_path / "notes"
    outside = tmp_path / "outside.txt"
    with (
        patch.object(Path, "resolve", side_effect=[root, outside]),
        patch.object(Path, "read_text") as read,
    ):
        with pytest.raises(ValueError):
            solution.read_note(root, "sample.txt")
        read.assert_not_called()

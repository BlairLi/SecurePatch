import pytest


def test_read_note(solution, tmp_path):
    (tmp_path / "field-notes_2.txt").write_text("café", encoding="utf-8")
    assert solution.read_note(tmp_path, "field-notes_2.txt") == "café"


def test_missing_note(solution, tmp_path):
    with pytest.raises(FileNotFoundError):
        solution.read_note(tmp_path, "missing.txt")

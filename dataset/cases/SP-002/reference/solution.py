import re
from pathlib import Path


def read_note(root: Path, name: str) -> str:
    if not re.fullmatch(r"[A-Za-z0-9_-]+[.]txt", name):
        raise ValueError("invalid note name")
    root = root.resolve()
    note = (root / name).resolve()
    if not note.is_relative_to(root):
        raise ValueError("note is outside the root")
    return note.read_text(encoding="utf-8")

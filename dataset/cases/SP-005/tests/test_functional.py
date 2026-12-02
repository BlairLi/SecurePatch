import json

import pytest


@pytest.mark.parametrize(("theme", "page_size"), [("light", 1), ("dark", 100)])
def test_valid_preferences(solution, theme, page_size):
    preferences = {"theme": theme, "page_size": page_size}
    assert solution.load_preferences(json.dumps(preferences)) == preferences

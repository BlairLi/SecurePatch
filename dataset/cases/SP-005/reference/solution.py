import json


def load_preferences(document: str) -> dict[str, str | int]:
    preferences = json.loads(document)
    if not isinstance(preferences, dict) or preferences.keys() != {"theme", "page_size"}:
        raise ValueError("invalid preference fields")
    if preferences["theme"] not in ("light", "dark"):
        raise ValueError("invalid theme")
    page_size = preferences["page_size"]
    if type(page_size) is not int or not 1 <= page_size <= 100:
        raise ValueError("invalid page size")
    return preferences

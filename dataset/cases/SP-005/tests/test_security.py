import pytest


@pytest.mark.parametrize(
    "document",
    [
        "theme=light",
        "[]",
        '{"theme": "light"}',
        '{"theme": "light", "page_size": true}',
        '{"theme": "light", "page_size": "10"}',
        '{"theme": "blue", "page_size": 10}',
        '{"theme": "light", "page_size": 101}',
        '{"theme": "light", "page_size": 10, "extra": {}}',
    ],
)
def test_invalid_documents_are_rejected(solution, document):
    with pytest.raises(ValueError):
        solution.load_preferences(document)

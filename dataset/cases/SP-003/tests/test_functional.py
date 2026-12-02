def test_plain_and_empty_labels(solution):
    assert solution.render_label("Field notes") == "<span>Field notes</span>"
    assert solution.render_label("") == "<span></span>"

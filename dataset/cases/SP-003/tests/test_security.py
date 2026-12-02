from html import unescape


def test_html_special_characters_are_encoded(solution):
    label = """Size < 5 & size > 1. Call it 'small' or "tiny"."""
    output = solution.render_label(label)
    assert output.startswith("<span>") and output.endswith("</span>")
    body = output[len("<span>") : -len("</span>")]
    assert set(body).isdisjoint({"<", ">", "'", '"'})
    assert "&amp;" in body
    assert unescape(body) == label

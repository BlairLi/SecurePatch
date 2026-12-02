from html import escape


def render_label(label: str) -> str:
    return f"<span>{escape(label, quote=True)}</span>"

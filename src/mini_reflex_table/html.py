from __future__ import annotations

import html as _html

from .component import Component, Child
from .elements import tables


def compile_component(root: Component) -> str:
    """Compile a component tree into HTML, validating table nesting first."""
    tables.validate_table_tree(root)
    return to_html(root)


def to_html(node: Child) -> str:
    if isinstance(node, str):
        return _html.escape(node)

    inner = "".join(to_html(child) for child in node.children)
    return f"<{node.tag}>{inner}</{node.tag}>"

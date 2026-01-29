from __future__ import annotations

from ..component import Component


TABLE_TAGS: set[str] = {"table", "thead", "tbody", "tr", "th", "td"}
TABLE_CHILDREN: dict[str, set[str]] = {
    "table": {"thead", "tbody", "tr"},
    "thead": {"tr"},
    "tbody": {"tr"},
    "tr": {"th", "td"},
    "th": set(),
    "td": set(),
}


def validate_table_tree(root: Component) -> None:
    """Validate table structure and raise for invalid nesting."""

    def visit(node: Component) -> None:
        for child in node.children:
            if not isinstance(child, Component):
                continue
            if node.tag in TABLE_TAGS and child.tag in TABLE_TAGS:
                allowed = TABLE_CHILDREN.get(node.tag)
                if allowed is not None and child.tag not in allowed:
                    raise ValueError(
                        f"Invalid table nesting: '{node.tag}' cannot contain '{child.tag}'."
                    )
            visit(child)

    visit(root)

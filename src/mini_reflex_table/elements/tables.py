from __future__ import annotations

from ..component import Component


TABLE_TAGS: set[str] = {"table", "thead", "tbody", "tr", "th", "td"}


_ALLOWED_TABLE_CHILDREN: dict[str, frozenset[str]] = {
    # Minimal HTML table structure supported by this project.
    "table": frozenset({"thead", "tbody", "tr"}),
    "thead": frozenset({"tr"}),
    "tbody": frozenset({"tr"}),
    "tr": frozenset({"th", "td"}),
    "th": frozenset(),
    "td": frozenset(),
}


def validate_table_tree(root: Component) -> None:
    _validate_table_tree_node(root)


def _validate_table_tree_node(node: Component) -> None:
    parent_tag = node.tag
    parent_is_table = parent_tag in TABLE_TAGS

    for child in node.children:
        if not isinstance(child, Component):
            continue

        child_tag = child.tag
        if parent_is_table and child_tag in TABLE_TAGS:
            allowed = _ALLOWED_TABLE_CHILDREN.get(parent_tag, frozenset())
            if child_tag not in allowed:
                raise ValueError(
                    f"Invalid table nesting: '{parent_tag}' cannot contain '{child_tag}'."
                )

        _validate_table_tree_node(child)

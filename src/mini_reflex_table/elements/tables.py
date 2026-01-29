from __future__ import annotations

from ..component import Component


TABLE_TAGS: set[str] = {"table", "thead", "tbody", "tr", "th", "td"}

# Allowed child tags for each table-related parent tag. If a child is a Component
# with a tag in TABLE_TAGS and is not present in the allowed set for its parent,
# a ValueError will be raised during compilation. String children are always
# allowed (they are escaped later during HTML rendering).
_ALLOWED_CHILDREN: dict[str, set[str]] = {
    "table": {"thead", "tbody", "tr"},
    "thead": {"tr"},
    "tbody": {"tr"},
    # Only table cells/headers are valid under table rows.
    "tr": {"th", "td"},
    # th/td may contain text or other non-table tags; no TABLE_TAGS children
    # are permitted directly under them in this simplified model.
    "th": set(),
    "td": set(),
}


def validate_table_tree(root: Component) -> None:
    """
    Validate table component nesting prior to HTML compilation.

    The validator walks the component tree and enforces a minimal set of HTML
    table nesting rules for the known ``TABLE_TAGS``. Any misuse such as placing
    a ``tbody`` directly under a ``thead`` will raise a ``ValueError`` that
    includes the offending parent tag in the message.
    """

    def _walk(node: Component) -> None:
        # Validate only components; strings/non-components are ignored.
        if node.tag in TABLE_TAGS:
            allowed_children = _ALLOWED_CHILDREN.get(node.tag, set())
            for child in node.children:
                if isinstance(child, Component) and child.tag in TABLE_TAGS:
                    if child.tag not in allowed_children:
                        raise ValueError(
                            f"Invalid table structure: <{child.tag}> cannot be a child of <{node.tag}>"
                        )
        # Recurse into children that are Components.
        for child in node.children:
            if isinstance(child, Component):
                _walk(child)

    _walk(root)

from __future__ import annotations

from ..component import Component, Child


TABLE_TAGS: set[str] = {"table", "thead", "tbody", "tr", "th", "td"}

# Allowed child tags for each table-related tag. `None` means any component tag is allowed
# (strings are still allowed everywhere; see further validation below).
_ALLOWED_CHILDREN: dict[str, set[str] | None] = {
    "table": {"thead", "tbody", "tr"},
    "thead": {"tr"},
    "tbody": {"tr"},
    "tr": {"th", "td"},
    # Cells can contain arbitrary content, including nested tables.
    "th": None,
    "td": None,
}


def validate_table_tree(root: Component) -> None:
    """
    Validate table component nesting.

    Rules enforced (minimal subset aligned with HTML semantics):
    - <table> may only directly contain <thead>, <tbody>, or <tr> components.
    - <thead> may only directly contain <tr> components.
    - <tbody> may only directly contain <tr> components.
    - <tr> may only directly contain <th> or <td> components.
    - <th>/<td> may contain any components or text (including nested tables).

    Strings/text nodes are rejected when they appear directly inside sectioning
    elements that require row containers (<thead>, <tbody>, <tr>).

    Raises:
        ValueError: when an invalid parent/child combination is found. The message
        includes the parent tag identifier (e.g., "thead") to aid debugging.
    """

    def _walk(node: Child) -> None:
        if not isinstance(node, Component):
            # Text nodes are only disallowed in specific parents; handled at parent level.
            return

        allowed_children = _ALLOWED_CHILDREN.get(node.tag)

        for child in node.children:
            if isinstance(child, Component):
                # Only enforce for table-related parent tags we know about.
                if allowed_children is not None:
                    if child.tag not in allowed_children:
                        raise ValueError(
                            f"Invalid child <{child.tag}> inside <{node.tag}>"
                        )
                # Recurse into child to validate deeper table structure.
                _walk(child)
            else:
                # Text node
                if allowed_children is not None and node.tag in {"thead", "tbody", "tr"}:
                    raise ValueError(
                        f"Text nodes are not allowed directly inside <{node.tag}>"
                    )
                # Text inside cells (th/td) or non-table nodes is fine.
                continue

    _walk(root)

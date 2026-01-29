from __future__ import annotations

from ..component import Component


TABLE_TAGS: set[str] = {"table", "thead", "tbody", "tr", "th", "td"}


def validate_table_tree(root: Component) -> None:
    # Baseline behavior: no strict validation.
    _ = root
    return

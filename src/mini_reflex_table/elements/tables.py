from __future__ import annotations

from ..component import Component


TABLE_TAGS: set[str] = {"table", "thead", "tbody", "tr", "th", "td"}

# Define valid parent-child relationships for table elements
# Maps parent tag to set of allowed child tags
ALLOWED_CHILDREN: dict[str, set[str]] = {
    "thead": {"tr"},  # thead can only contain tr elements
    "tbody": {"tr"},  # tbody can only contain tr elements
    "tr": {"th", "td"},  # tr can contain th or td elements
}


def validate_table_tree(root: Component) -> None:
    """
    Validate that the table component tree follows proper HTML table nesting rules.
    
    Raises:
        ValueError: If improper table element nesting is detected. The error message
                    includes the parent component identifier.
    """
    _validate_node(root, parent_tag=None)


def _validate_node(node: Component, parent_tag: str | None) -> None:
    """
    Recursively validate a component node and its children.
    
    Args:
        node: The component to validate
        parent_tag: The tag name of the parent component, or None if this is the root
        
    Raises:
        ValueError: If the node is not allowed as a child of its parent
    """
    current_tag = node.tag
    
    # If parent has restrictions on allowed children, check them
    if parent_tag is not None and parent_tag in ALLOWED_CHILDREN:
        allowed = ALLOWED_CHILDREN[parent_tag]
        if current_tag not in allowed and current_tag in TABLE_TAGS:
            raise ValueError(
                f"Invalid table nesting: '{current_tag}' is not allowed as a child of '{parent_tag}'. "
                f"Expected one of: {', '.join(sorted(allowed))}"
            )
    
    # Recursively validate all children
    for child in node.children:
        if isinstance(child, Component):
            _validate_node(child, parent_tag=current_tag)

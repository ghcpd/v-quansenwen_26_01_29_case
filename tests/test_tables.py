import pytest

from mini_reflex_table import pc


def test_table_renders_valid_nesting() -> None:
    tree = pc.table(
        pc.thead(pc.tr(pc.th("header"))),
        pc.tbody(pc.tr(pc.td("body"))),
    )
    html = pc.compile(tree)
    assert "<thead><tr><th>header</th></tr></thead>" in html
    assert "<tbody><tr><td>body</td></tr></tbody>" in html


def test_table_rejects_improper_nesting() -> None:
    tree = pc.table(
        pc.thead(
            pc.tr(pc.th("header")),
            pc.tbody(pc.tr(pc.td("bod"))),
        )
    )

    with pytest.raises(ValueError, match=r"thead"):
        pc.compile(tree)


def test_table_rejects_other_section_misuse_consistently() -> None:
    cases = [
        (pc.thead, pc.tbody(pc.tr(pc.td("x"))), "thead"),
        (pc.tbody, pc.thead(pc.tr(pc.th("x"))), "tbody"),
        # A table row may only contain th/td in this simplified model.
        (pc.tr, pc.tr(pc.td("x")), "tr"),
        (pc.tr, pc.tbody(pc.tr(pc.td("x"))), "tr"),
        # Table should not directly contain th/td without a row wrapper.
        (pc.table, pc.th("x"), "table"),
    ]

    for parent_fn, child_component, parent_tag in cases:
        tree = pc.table(parent_fn(child_component)) if parent_fn is not pc.table else pc.table(child_component)
        with pytest.raises(ValueError, match=parent_tag):
            pc.compile(tree)

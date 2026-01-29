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


def _wrap_in_table(component: pc.Component) -> pc.Component:
    # Helper for parametric invalid trees
    return pc.table(component)


@pytest.mark.parametrize(
    "tree, expected_parent",
    [
        (_wrap_in_table(pc.thead(pc.tbody(pc.tr(pc.td("x"))))), "thead"),
        (_wrap_in_table(pc.thead(pc.td("x"))), "thead"),
        (_wrap_in_table(pc.tbody(pc.thead(pc.tr(pc.td("x"))))), "tbody"),
        (_wrap_in_table(pc.tbody(pc.tr(pc.tr(pc.td("x"))))), "tr"),
        (_wrap_in_table(pc.tbody(pc.tr("loose text"))), "tr"),
    ],
)
def test_table_rejects_other_invalid_nesting(tree: pc.Component, expected_parent: str) -> None:
    with pytest.raises(ValueError, match=expected_parent):
        pc.compile(tree)

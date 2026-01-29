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

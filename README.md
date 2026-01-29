# mini-reflex-table

A tiny Python library that builds a small component tree for HTML tables and renders it to a string.
It mirrors a minimal subset of a `pc.*` API (e.g. `pc.table`, `pc.thead`, `pc.tr`) so you can compose table markup with Python.

## Setup

```bash
python -m pip install -e .[test]
```

## Run

```bash
python -m mini_reflex_table
```

## Validation

`pc.compile(...)` validates table structure before rendering to HTML.
If an invalid table nesting is detected (for example, a `tbody` placed directly under a `thead`), compilation raises a `ValueError` whose message includes the parent tag.

Example:

```python
from mini_reflex_table import pc

tree = pc.table(
	pc.thead(
		pc.tr(pc.th("header")),
		pc.tbody(pc.tr(pc.td("body"))),
	)
)

pc.compile(tree)  # raises ValueError mentioning "thead"
```

## Tests

```bash
pytest
```

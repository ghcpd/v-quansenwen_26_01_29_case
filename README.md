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

## Tests

```bash
pytest
```

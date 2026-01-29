from __future__ import annotations

from .component import Component, Child
from .html import compile_component


def compile(root: Component) -> str:
    return compile_component(root)


def _el(tag: str, *children: Child) -> Component:
    return Component(tag, Component.normalize_children(children))


def table(*children: Child) -> Component:
    return _el("table", *children)


def thead(*children: Child) -> Component:
    return _el("thead", *children)


def tbody(*children: Child) -> Component:
    return _el("tbody", *children)


def tr(*children: Child) -> Component:
    return _el("tr", *children)


def th(*children: Child) -> Component:
    return _el("th", *children)


def td(*children: Child) -> Component:
    return _el("td", *children)

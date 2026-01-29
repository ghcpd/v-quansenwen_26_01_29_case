from __future__ import annotations

from dataclasses import dataclass, field
from typing import Iterable, Union


Child = Union["Component", str]


@dataclass(frozen=True, slots=True)
class Component:
    tag: str
    children: tuple[Child, ...] = field(default_factory=tuple)

    def with_children(self, *children: Child) -> "Component":
        return Component(self.tag, self.children + tuple(children))

    @staticmethod
    def normalize_children(children: Iterable[Child]) -> tuple[Child, ...]:
        normalized: list[Child] = []
        for child in children:
            if child is None:
                continue
            normalized.append(child)
        return tuple(normalized)

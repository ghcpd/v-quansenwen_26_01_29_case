from __future__ import annotations

import sys

from . import pc


def main(argv: list[str] | None = None) -> int:
    _ = argv
    tree = pc.table(
        pc.thead(pc.tr(pc.th("header"))),
        pc.tbody(pc.tr(pc.td("cell"))),
    )
    html = pc.compile(tree)
    sys.stdout.write(html + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

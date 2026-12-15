"""Refresh notes.md of the 297 package after 332 (machine fixture: root typed c.Lmx@).

    python patch_notes_297d.py <package-root> <new fixture sha256>
"""
import io
import sys
from pathlib import Path


def main():
    path = Path(sys.argv[1]) / "notes.md"
    new = sys.argv[2]
    text = io.open(path, "r", encoding="utf-8", newline="").read()

    def rep(old, replacement):
        nonlocal text
        if text.count(old) != 1:
            raise SystemExit("expected once, found %d: %r" % (text.count(old), old[:70]))
        text = text.replace(old, replacement)

    rep("`…-RUNTIME02-WALK-PROTOTYPES-…-327`, `…-MACHINE-SIZEOF-…-328`.",
        "`…-RUNTIME02-WALK-PROTOTYPES-…-327`, `…-MACHINE-SIZEOF-…-328`, `…-CODE-GATE-AND-MACHINE-…-332`.")
    rep("| `selfbuild/tests/dyn/graph_typed_terminal.lm2` | `e078d3ce30c1d6691221663266a2e1c07fd45ab96d09e81477f287e352fb1074` |",
        "| `selfbuild/tests/dyn/graph_typed_terminal.lm2` | `%s` |" % new)
    rep("аргументы вызывающего (`@: root`, `@: name char`).",
        "аргументы вызывающего (`@: name char`). Правка 332 (только fixture): `root` в `gt_check` — `c.Lmx@: root 0`, параметр\n"
        "`root` функции `gt_named` — `c.Lmx@`: третий аргумент `lm_graph_build_file` имеет тип `Lmx **` (Machine02, C:\n"
        "`-Werror=incompatible-pointer-types`, `void **`).")
    io.open(path, "w", encoding="utf-8", newline="").write(text)
    print("notes refreshed (332)")


if __name__ == "__main__":
    main()

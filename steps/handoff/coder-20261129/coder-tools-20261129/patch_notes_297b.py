"""Refresh notes.md of the 297 package after 327 (walk prototypes in decl_walk)."""
import io
import sys
from pathlib import Path


def main():
    path = Path(sys.argv[1]) / "notes.md"
    text = io.open(path, "r", encoding="utf-8", newline="").read()

    def rep(old, new):
        nonlocal text
        if text.count(old) != 1:
            raise SystemExit("expected once, found %d: %r" % (text.count(old), old[:70]))
        text = text.replace(old, new)

    rep("`…-MACHINE-FIXTURE-REVIEW-…-324`, `…-TYPED-ENTRY-SUCCESS-…-325`, `…-RUNTIME01-TYPED-ARENA-…-326`.",
        "`…-MACHINE-FIXTURE-REVIEW-…-324`, `…-TYPED-ENTRY-SUCCESS-…-325`, `…-RUNTIME01-TYPED-ARENA-…-326`,\n"
        "`…-RUNTIME02-WALK-PROTOTYPES-…-327`.")
    rep("| `selfbuild/tools/build.lm2` | `94bb2b92dfeb001d8d4b25a233dd153997ca632b744367699eff8a436d237c4b` |",
        "| `selfbuild/tools/build.lm2` | `5b0a2b8c2f5e16b46bea55d6f15d81bbb2ea32e18f035e8cf1a109fdc638f9fc` |")
    rep("`files.tsv` — `e49c75174e49b95ad27c2bcc18f7e3a6f7e61684bdf9065f8f792b9581489a99`; `rows.tsv` —",
        "`files.tsv` — `aa4d53593dda6c0fe44cd31caf0e08049a3e74d38fdd92f24a091a0fddd52b34`; `rows.tsv` —")
    rep("- Экспорт: `graph_names` 112 → 114 в `selfbuild/tools/build.lm2` (:2372, :2507–2508, :3450).",
        "- Экспорт: `graph_names` 112 → 114 в `selfbuild/tools/build.lm2` (:2372, :2507–2508, :3450).\n"
        "- Прототипы (327): `lmx_graph` импортирует `lmx_walk.h` и строится раньше `lmx_walk_values`, поэтому три\n"
        "  вызываемых им функции объявлены в ручных декларациях `decl_walk` того же файла (:1936):\n"
        "  `lmx_walk_value_lit (@: LmxWalkValue out; LmxScalarMagnitude: magnitude; int: usuf; int: negative) int`,\n"
        "  `lmx_walk_value_receive (@: LmxWalkValue value; int: ty; @: LmxWalkValue out) int`,\n"
        "  `lmx_walk_value_integer_parts (@: LmxWalkValue value; @: LmxScalarMagnitude magnitude; @: int negative) void`.\n"
        "  Нового forward predef на генерируемый `lmx_walk_values.h` нет.")
    io.open(path, "w", encoding="utf-8", newline="").write(text)
    print("notes refreshed")


if __name__ == "__main__":
    main()

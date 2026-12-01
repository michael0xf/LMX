"""Refresh notes.md of the 297 package after 328 (machine fixture: bare sizeof, U literal, gt_named arguments)
and record the lead's reports 328/330. Run once after assemble_297.py; then regenerate the sums.

    python patch_notes_297c.py <package-root>
"""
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

    rep("`…-RUNTIME02-WALK-PROTOTYPES-…-327`.",
        "`…-RUNTIME02-WALK-PROTOTYPES-…-327`, `…-MACHINE-SIZEOF-…-328`.")
    rep("| `selfbuild/tests/dyn/graph_typed_terminal.lm2` | `46854aa4b402e6d8862d67c04a2f7109e8269f25df85579551f1d7c1139fcd52` |",
        "| `selfbuild/tests/dyn/graph_typed_terminal.lm2` | `e078d3ce30c1d6691221663266a2e1c07fd45ab96d09e81477f287e352fb1074` |")
    rep("`files.tsv` — `aa4d53593dda6c0fe44cd31caf0e08049a3e74d38fdd92f24a091a0fddd52b34`; `rows.tsv` —",
        "`files.tsv` — `1299e92aeb2c2507d0b46a2f8939008d3fb5cdff27a7306bed53c6a632d16b14`; `rows.tsv` —")
    rep("ширина `sizeof(size_t)`, величины 0 и 3000000000. Ответ 7 — успех.\n",
        "ширина `sizeof(size_t)`, величины 0 и 3000000000. Ответ 7 — успех.\n"
        "Правка 328 (только fixture): ширина — `sizeof(size_t)` без `c.` (стандартный тип L2; `c.sizeof(size_t)` остановил\n"
        "L2 на :40:92, «unknown field path root»); литерал величины с суффиксом `U`; параметры `gt_named` того же вида, что\n"
        "аргументы вызывающего (`@: root`, `@: name char`). Остальные прямые C-типы строки сверены с компилирующимися\n"
        "образцами (`graph_scalar_working`, `graph_mutation`, `l2_driver`, `lmx_walk_values`): `c.LmxArena@`, `c.LmxGraph@`,\n"
        "`c.FILE@`, `(cast: (@) (@ arena))`, `c.sizeof(c.LmxArena)`, `ullong@`, `const: (@: abi c.LmxScalarABI)`.\n")
    rep("- Ничто не исполнялось. Ожидаемые дампы трёх строк выведены по правилам дампа; расхождение оформления исправляется по\n"
        "  блокам BEFORE/AFTER логов ведущего, как в ревизии 4 пакета 265.\n",
        "- Исполнитель ничего не собирал и не запускал. По сообщениям ведущего (328, 330): Tool02 54/54, RT03 154/154,\n"
        "  Graph01 54/54; typed297-graph01 — 9 строк, 27 проходов PASS (точный возврат `3000000000U`, широкий копирующий\n"
        "  проход, char и unsigned, оба отказа по диапазону, контроли литерала и умолчания); typed297-regression 24/72 PASS.\n"
        "  Ожидаемые дампы трёх строк подтвердились без правки. Machine-строка ждёт повтора после правки 328; hosted FE\n"
        "  (FEH01) строится. Приёмка — за ведущим.\n")
    rep("- `char`: если у строки нет целочисленной ABI, вход ответит 2, объявление останется Frame и строка char покажет 4;\n"
        "  тогда char выходит из охвата без правки остальных строк.\n",
        "- `char`: по сообщению ведущего (328) строка char PASS; риск «у строки нет целочисленной ABI» не реализовался.\n")
    io.open(path, "w", encoding="utf-8", newline="").write(text)
    print("notes refreshed (328)")


if __name__ == "__main__":
    main()

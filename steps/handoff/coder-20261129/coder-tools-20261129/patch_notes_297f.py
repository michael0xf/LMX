"""Refresh notes.md of the 297 package after 339 (FEH02 stopped on P0 error 13; revision 2 of the hosted file).

    python patch_notes_297f.py <package-root> <files.tsv sha256>
"""
import io
import sys
from pathlib import Path

OLD = "179e0937e319e123ff23742eb12c3b5fc527f0deb478fb38874367ea6967034e"
NEW = "7f9db6754bdd5681ef40b99ff555ef9c546ade1d1b458cec56b2099bc3dfb816"


def main():
    path = Path(sys.argv[1]) / "notes.md"
    manifest = sys.argv[2]
    text = io.open(path, "r", encoding="utf-8", newline="").read()

    def rep(old, new):
        nonlocal text
        if text.count(old) != 1:
            raise SystemExit("expected once, found %d: %r" % (text.count(old), old[:70]))
        text = text.replace(old, new)

    rep("`…-GENERATION-GATE-…-336`.", "`…-GENERATION-GATE-…-336`, `…-FEH02-PARSE-…-339`.")
    rep("| `selfbuild/src/l2src/l2_frontend_graph.lm2` | `%s` |" % OLD,
        "| `selfbuild/src/l2src/l2_frontend_graph.lm2` | `%s` |" % NEW)
    rep("  Правка hosted FE ждёт FEH02. Приёмка не заявлена.\n",
        "  FEH02 остановился на P0 файла ревизии 1 (`179e0937…`): ошибка 13 в 1042:13, спуск на два шага от внутреннего\n"
        "  `return:` к внешнему `else:` без tail cutter. Ревизия 2 (`7f9db675…`) закрывает внутренний `if:` своим `---`;\n"
        "  отклонённые байты — `history/l2_frontend_graph.179e0937.rejected.lm2`. Ждёт повтора FEH02. Приёмка не заявлена.\n")
    rep("  - FEH02 (hosted FE с `l2_frontend_graph.lm2` `179e0937…`) — [не заполнено];",
        "  - FEH02 (hosted FE с `l2_frontend_graph.lm2` `7f9db675…`) — [не заполнено];")
    rep("  - pin `ready_locals.lm2` (`char: value 65`, `unsigned: value 4000000000U`) → L1 sha\n"
        "    `12fa48194e9875565ed893d219db62735f473ab487e5ce836f1fb6452895a9ed` (FEH04) — [не заполнено];\n",
        "  - pin `ready_locals.lm2` (`char: value 65`, `unsigned: value 4000000000U`) → L1 sha\n"
        "    `12fa48194e9875565ed893d219db62735f473ab487e5ce836f1fb6452895a9ed` (FEH04) — [не заполнено];\n"
        "  - pin `--graph lmx_process_deadline` (два места: `size_t: wait 0U`, `size_t: max_wait 0U`; по слову ведущего —\n"
        "    сверка с RT03, sha `d8a8fb90…`) и `lmx_schedule` (`89fdc1c2…`) — [не заполнено];\n")
    rep("`files.tsv` — `660988a1229065816cfd03f743637e92d0c67017368a9d0bcf7fda714ea81a1c`; `rows.tsv` —",
        "`files.tsv` — `%s`; `rows.tsv` —" % manifest)
    io.open(path, "w", encoding="utf-8", newline="").write(text)
    print("notes refreshed (339)")


if __name__ == "__main__":
    main()

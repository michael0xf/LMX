"""Refresh notes.md of the 297 package after 331/333/334/336 (hosted machine path knows the typed ready cell).

    python patch_notes_297e.py <package-root> <files.tsv sha256>
"""
import io
import sys
from pathlib import Path


def main():
    path = Path(sys.argv[1]) / "notes.md"
    manifest = sys.argv[2]
    text = io.open(path, "r", encoding="utf-8", newline="").read()

    def rep(old, new):
        nonlocal text
        if text.count(old) != 1:
            raise SystemExit("expected once, found %d: %r" % (text.count(old), old[:70]))
        text = text.replace(old, new)

    rep("`…-RUNTIME02-WALK-PROTOTYPES-…-327`, `…-MACHINE-SIZEOF-…-328`, `…-CODE-GATE-AND-MACHINE-…-332`.",
        "`…-RUNTIME02-WALK-PROTOTYPES-…-327`, `…-MACHINE-SIZEOF-…-328`, `…-HOSTED-CODE-LOCAL-…-331`,\n"
        "`…-CODE-GATE-AND-MACHINE-…-332`, `…-HOSTED-READY-LOCAL-DIRECTION-…-333`, `…-HOSTED-CHAR-UNSIGNED-EVIDENCE-…-334`,\n"
        "`…-GENERATION-GATE-…-336`.")
    rep("| `selfbuild/tests/full-suite.tsv` | `f807d452beecceef0509c4bb559173538f08fb936f591a6bde199e739038e53b` | main `9ac4ae598` |\n",
        "| `selfbuild/tests/full-suite.tsv` | `f807d452beecceef0509c4bb559173538f08fb936f591a6bde199e739038e53b` | main `9ac4ae598` |\n"
        "| `selfbuild/src/l2src/l2_frontend_graph.lm2` | `2c69eeb6c304de4b15da3b423343caaf1d9ac913e1958f519b197cc2ac5f05bd` | main `9ac4ae598` |\n")
    rep("## 2. Файлы пакета (16 строк `files.tsv`)", "## 2. Файлы пакета (17 строк `files.tsv`)")
    rep("| `selfbuild/tests/dyn/graph_typed_terminal.lm2` | `e37e9404a6bd9c3364032ba112788f0280023482a53c4cc6973257f8ed6ebd3b` |\n",
        "| `selfbuild/src/l2src/l2_frontend_graph.lm2` | `179e0937e319e123ff23742eb12c3b5fc527f0deb478fb38874367ea6967034e` |\n"
        "| `selfbuild/tests/dyn/graph_typed_terminal.lm2` | `e37e9404a6bd9c3364032ba112788f0280023482a53c4cc6973257f8ed6ebd3b` |\n")
    rep("`files.tsv` — `1299e92aeb2c2507d0b46a2f8939008d3fb5cdff27a7306bed53c6a632d16b14`; `rows.tsv` —",
        "`files.tsv` — `%s`; `rows.tsv` —" % manifest)
    rep("Патчи для чтения — `diff/0001…0007`.", "Патчи для чтения — `diff/0001…0008`.")
    rep("- Локальные новые имена: `lmx_graph_number_read`, `lmx_graph_number_typed`, `lmx_graph_scalar_source_word`,\n"
        "  `lmx_graph_typed_place`, `lmx_graph_dump_typed`; в builder — `lm_graph_build_typed_place`.\n",
        "- Локальные новые имена: `lmx_graph_number_read`, `lmx_graph_number_typed`, `lmx_graph_scalar_source_word`,\n"
        "  `lmx_graph_typed_place`, `lmx_graph_dump_typed`; в builder — `lm_graph_build_typed_place`; в hosted FE\n"
        "  (331/333/334) — `lm_compiler_graph_typed_word`, `lm_compiler_graph_typed_out`. Новых экспортов, кроме двух\n"
        "  названных, нет; ручные декларации hosted FE не менялись: модуль читает `lmx_graph.h.lm1`.\n")
    rep("  @ l2_gvN)`; голый C99 atom без имени — прежний `lmx_graph_number`.\n",
        "  @ l2_gvN)`; голый C99 atom без имени — прежний `lmx_graph_number`.\n"
        "- Hosted machine path (331/333/334): у builder нет границы CODE/DATA в этом месте — `described` отличает только\n"
        "  описание типа у `cast` (lm_graph_build_sequence :493), а lm_graph_build_place для int всегда делал готовую\n"
        "  ячейку в данных и в коде alike. Поэтому готовая типизированная ячейка в теле machine-функции — место своей строки\n"
        "  с литералом, как `int: name 5` (form 2): `lm_compiler_graph_declaration` отвечает 2 со словом строки,\n"
        "  `lm_compiler_graph_block` в ветке form 2 пишет канонический литерал (`0U`, `65`). Узнаёт только kind 0 + имя\n"
        "  слота + доказательство `lmx_graph_scalar_typed_text` (слово строки — C-скаляр); прочие kind 0 объявлением не\n"
        "  становятся. `lm_compiler_graph_collect` не менялся. До 297: Frame [size_t, zero, C99 0U] → form 3 → тот же текст\n"
        "  `size_t: l2_q<k>_zero 0` и `l2_q<k>_zero: 0U` (`lmx_graph_scalar_text`, `%uU`).\n")
    rep("и строка имени `lmx_graph_name(l2_g, l2_gvN, \"n\", 1U)`.\n",
        "и строка имени `lmx_graph_name(l2_g, l2_gvN, \"n\", 1U)`.\n"
        "\n"
        "Hosted FE (331/333/334): `l2_frontend_graph.lm2` собирается тем же build-frontend-host. Критерии — два pin ведущего:\n"
        "`--graph lmx_clock` byte-identical `5af3e1b5…` (FEH04) и `ready_locals.lm2` byte-identical `12fa4819…` (FEH04).\n")
    rep("- Исполнитель ничего не собирал и не запускал. По сообщениям ведущего (328, 330): Tool02 54/54, RT03 154/154,\n"
        "  Graph01 54/54; typed297-graph01 — 9 строк, 27 проходов PASS (точный возврат `3000000000U`, широкий копирующий\n"
        "  проход, char и unsigned, оба отказа по диапазону, контроли литерала и умолчания); typed297-regression 24/72 PASS.\n"
        "  Ожидаемые дампы трёх строк подтвердились без правки. Machine-строка ждёт повтора после правки 328; hosted FE\n"
        "  (FEH01) строится. Приёмка — за ведущим.\n",
        "- Исполнитель ничего не собирал и не запускал. По сообщениям ведущего (328, 330–334): Tool02 54/54, RT03 154/154,\n"
        "  Graph01 54/54; typed297-graph01 — 9 строк, 27 проходов PASS (точный возврат `3000000000U`, широкий копирующий\n"
        "  проход, char и unsigned, оба отказа по диапазону, контроли литерала и умолчания); typed297-regression 24/72 PASS.\n"
        "  Ожидаемые дампы трёх строк подтвердились без правки. FEH01 собран 135/135, но штатный `--graph lmx_clock`\n"
        "  отказал (`fn lmx_clock_half, statement 1`): `size_t: zero 0U` в CODE стал ячейкой kind 0, которую hosted не\n"
        "  узнал. На FEH04 тот же перевод был зелёным и byte-identical. Machine02: L2 прошёл, C — один error (332), исправлен.\n"
        "  Правка hosted FE ждёт FEH02. Приёмка не заявлена.\n"
        "- Поля под receipts ведущего:\n"
        "  - FEH02 (hosted FE с `l2_frontend_graph.lm2` `179e0937…`) — [не заполнено];\n"
        "  - pin `--graph lmx_clock` → L1 sha `5af3e1b51cfae0faaae55873054aebfeb712be4f8cf4f39c0aa94116feed7bf8` (FEH04) — [не заполнено];\n"
        "  - pin `ready_locals.lm2` (`char: value 65`, `unsigned: value 4000000000U`) → L1 sha\n"
        "    `12fa48194e9875565ed893d219db62735f473ab487e5ce836f1fb6452895a9ed` (FEH04) — [не заполнено];\n"
        "  - machine-строка (точные SOURCE/ABI size_t через контекст) — [не заполнено];\n"
        "  - граница G1/G2 с fixedpoint (to_fable2_fast_build.md:99: exports/декларации, формат образа; сверка 8 артефактов\n"
        "    компонентов) — [не заполнено].\n"
        "- Открытый долг, этим пакетом не закрытый: чтение собственной типизированной local в Graph CODE (`size_t: one 1U`,\n"
        "  `if: one`) отвечает 3 и на Graph05, и на новом Graph; на Graph05 отказывает уже декларация с последующей записью,\n"
        "  на новом Graph она проходит. Это не поддержка lifecycle local в Graph; полный v3.\n")
    rep("База трёх графовых исходников — стадия Graph05; на чистом main `9ac4ae598` пакет отказывает без записи.",
        "База трёх графовых исходников — стадия Graph05 (пакет 296); база `selfbuild/tools/build.lm2`,\n"
        "`selfbuild/src/l2src/l2_frontend_graph.lm2` и `selfbuild/tests/full-suite.tsv` — main `9ac4ae598`. На чистом main\n"
        "`9ac4ae598` пакет отказывает без записи.")
    io.open(path, "w", encoding="utf-8", newline="").write(text)
    print("notes refreshed (331/333/334/336)")


if __name__ == "__main__":
    main()

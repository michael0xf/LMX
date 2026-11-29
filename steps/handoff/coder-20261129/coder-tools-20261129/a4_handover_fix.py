# Working tool of coder: two bullets of the A4 section of the hand-over are replaced by what was verified in the
# scratch stage (the dry tool module translated to C and compiled to an object). The same replacement in both texts
# that hold the section: from_coder.md and p0mix-a4/HANDOVER-A4.md. Every replaced text must be found exactly once.
#   python -I a4_handover_fix.py REPO
import io
import sys

repo = sys.argv[1]
FILES = [repo + "/from_coder.md", repo + "/build2/coder-grammar-20261127/p0mix-a4/HANDOVER-A4.md"]

OLD_1 = (
    u"- **Сухая копия:** `p0mix-a4/dry/selfbuild/src/l2src/l2_graph_tool.lm2`, `p0mix-a4/dry/selfbuild/tools/suite.lm2` — переведены\n"
    u"  принятым frontend `coder-p0a303-feh01` (L2 → L1: `python -I a3_quick.py REPO FE_DIR stage-p0a2-fu-scratch p0mix-a4/dry/selfbuild tool`\n"
    u"  — exit 0; модуль методов инструмента с сухим `suite.lm2` — exit 0). L1 → C и выполнение НЕ проверялись: первая проверка —\n"
    u"  цепочка.\n"
)
NEW_1 = (
    u"- **Сухая копия:** `p0mix-a4/dry/selfbuild/src/l2src/l2_graph_tool.lm2`, `p0mix-a4/dry/selfbuild/tools/suite.lm2` — переведены\n"
    u"  принятым frontend `coder-p0a303-feh01` (L2 → L1: `python -I a3_quick.py REPO FE_DIR stage-p0a2-fu-scratch p0mix-a4/dry/selfbuild tool`\n"
    u"  — exit 0 в 23:14 SP 28 Nov и снова в 02:01 SP 29 Nov после двух правок; модуль методов инструмента с сухим `suite.lm2` —\n"
    u"  exit 0).\n"
    u"- **Две правки сухой копии при просмотре (01:59–02:01 SP 29 Nov):** печать графа идёт через `tmpfile()` библиотеки C —\n"
    u"  свой файл на каждый вызов (первый вариант писал в один по имени файл каталога `%TEMP%`: параллельные инструменты писали\n"
    u"  бы в один файл); закрыт блок `else` в конце `lm_graph_check_parts_file` и добавлен страж у освобождения документа\n"
    u"  целого чтения. Патч перегенерирован (3 hunk, +255 строк, 0 удалённых; `git apply --check` чист на дереве `907c9760d`).\n"
    u"- **Модуль инструмента графа проверен до объектного файла** (02:04–02:07 SP 29 Nov, в черновой стадии\n"
    u"  `stage-p0a2-fu-scratch`, без lock и без сборки инструмента; расписки `p0mix-a4/probe/dry-compile/`): L1 → C\n"
    u"  backend `l1trans.exe` набора `coder-p0a2f02` (программный L1 `graph_trans.lm1` настоящего набора с `predef:\n"
    u"  \"l2src/l2_graph_tool.lm1\"` черновой стадии) — exit 0; `gcc -c` с флагами ошибок сборки\n"
    u"  (`-Werror=implicit-function-declaration`, `-Werror=implicit-int`, `-Werror=incompatible-pointer-types`,\n"
    u"  `-Werror=discarded-qualifiers`; заголовки стадии `stage-p0a2-fu-02`) — exit 0, 0 ошибок, 107 предупреждений —\n"
    u"  столько же, сколько у `graph_trans.c` настоящего набора, и ни одного в новых функциях. Для компиляции понадобились\n"
    u"  два подставных определения имён типов с хешем (`-DL2S6AF46FA3C1030D4C_char=char`,\n"
    u"  `-DL2S33964E77368AA4D0_size_5ft=size_t`): в черновой стадии заголовки P0 написаны быстрым транслятором, а не\n"
    u"  цепочкой. В порождённом C прочитаны управление конца функции, цикл чтений и вызов `tmpfile()`. НЕ проверены:\n"
    u"  компоновка и выполнение — первый запуск `check FILE parts HOW` на фикстурах — цепочка A4.\n"
)
OLD_2 = u"НЕ проверены: сам режим\n  `check … parts` (нужна сборка)"
NEW_2 = u"НЕ проверено: выполнение самого режима\n  `check … parts` (нужна сборка)"

for path in FILES:
    raw = io.open(path, encoding="utf-8", newline="").read()
    crlf = "\r\n" in raw
    text = raw.replace("\r\n", "\n")
    for old, new in ((OLD_1, NEW_1), (OLD_2, NEW_2)):
        if text.count(old) != 1:
            raise SystemExit("A4-HANDOVER-FIX-REFUSED: %s: the text is found %d times: %r" % (path, text.count(old), old[:60]))
        text = text.replace(old, new)
    io.open(path, "w", encoding="utf-8", newline="").write(text.replace("\n", "\r\n") if crlf else text)
    print("written %s (%s)" % (path[-40:], "CRLF" if crlf else "LF"))

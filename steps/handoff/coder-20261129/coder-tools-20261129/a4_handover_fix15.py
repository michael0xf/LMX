# Working tool of coder: the hand-over carries the regenerated patch of A4 with the numbers read from the files (git numstat
# of both patches, the hunks counted, the hashes of the dry copies and of the patch) and the account of the finding of
# 02:41 SP. The same replacement in from_coder.md and p0mix-a4/HANDOVER-A4.md (the lesson: from_coder.md only); every
# text must be found exactly once.
#   python -I a4_handover_fix15.py REPO
import hashlib
import io
import subprocess
import sys

repo = sys.argv[1]
A = repo + "/build2/coder-grammar-20261127/p0mix-a4/"
TWO = [repo + "/from_coder.md", A + "HANDOVER-A4.md"]
ONLY = repo + "/from_coder.md"


def numstat(path):
    out = subprocess.run(["git", "-C", repo, "apply", "--numstat", path], stdout=subprocess.PIPE, check=True).stdout
    rows = {}
    for line in out.decode("utf-8").split("\n"):
        if line.strip():
            added, removed, rel = line.split("\t")
            rows[rel] = (int(added), int(removed))
    return rows


def hunks(path):
    return len([line for line in io.open(path, encoding="utf-8", newline="").read().split("\n") if line.startswith("@@")])


def sha(path):
    with open(path, "rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()[:8]


new = numstat(A + "patch/a4-dry.patch")
old = numstat(A + "patch/a4-dry.stale-0159.patch")
TOOL = "selfbuild/src/l2src/l2_graph_tool.lm2"
SUITE = "selfbuild/tools/suite.lm2"
tool, suite = new[TOOL][0], new[SUITE][0]
total = tool + suite
assert new[TOOL][1] == 0 and new[SUITE][1] == 0 and len(new) == 2
stale = sum(row[0] for row in old.values())
assert sum(row[1] for row in old.values()) == 0
H = hunks(A + "patch/a4-dry.patch")
assert H == 3 and hunks(A + "patch/a4-dry.stale-0159.patch") == 3
hash_tool, hash_suite, hash_patch = sha(A + "dry/" + TOOL), sha(A + "dry/" + SUITE), sha(A + "patch/a4-dry.patch")
print("new patch: hunks %d, added %d (tool %d, suite %d) | stale patch: added %d | hashes tool %s suite %s patch %s" % (
    H, total, tool, suite, stale, hash_tool, hash_suite, hash_patch))

PAIRS = [
    (
        u"  `git apply --check p0mix-a4/patch/a4-dry.patch` чист на этом дереве (проверено в 23:20 SP 28 Nov).\n",
        u"  `git apply --check p0mix-a4/patch/a4-dry.patch` чист на этом дереве (проверено в 23:20 SP 28 Nov и снова в 02:43 SP 29 Nov\n"
        u"  для перегенерированного патча).\n",
    ),
    (
        u"- **Патч:** `build2/coder-grammar-20261127/p0mix-a4/patch/a4-dry.patch` (3 hunk, +255 строк, 0 удалённых;\n"
        u"  `git apply --check` чист на дереве с дополнением A2). Содержание: режим",
        u"- **Патч:** `build2/coder-grammar-20261127/p0mix-a4/patch/a4-dry.patch` (%d hunk, +%d строки, 0 удалённых — %d в модуле\n"
        u"  инструмента графа и %d в `suite.lm2`, числа `git apply --numstat`; sha256 `%s…`; `git apply --check` чист на дереве\n"
        u"  `907c9760d`). Содержание: режим" % (H, total, tool, suite, hash_patch),
    ),
    (
        u"- **Сухая копия:** `p0mix-a4/dry/selfbuild/src/l2src/l2_graph_tool.lm2`, `p0mix-a4/dry/selfbuild/tools/suite.lm2` — переведены\n",
        u"- **Сухая копия** (sha256: модуль инструмента `%s…`, `suite.lm2` `%s…`): `p0mix-a4/dry/selfbuild/src/l2src/l2_graph_tool.lm2`,\n"
        u"  `p0mix-a4/dry/selfbuild/tools/suite.lm2` — переведены\n" % (hash_tool, hash_suite),
    ),
    (
        u"  целого чтения. Патч перегенерирован (3 hunk, +255 строк, 0 удалённых; `git apply --check` чист на дереве `907c9760d`).\n",
        u"  целого чтения.\n"
        u"- **Патч перегенерирован в 02:43 SP 29 Nov — найденное сверкой:** патч, записанный в 01:59:33, не держал двух исправлений,\n"
        u"  сохранённых в сухой копии в 02:00:23 (закрывающий `---` последнего блока `lm_graph_check_parts_file` и страж перед\n"
        u"  освобождением документа целого чтения): применённый файл не был равен сухой копии (%d строк против %d; в передаче до\n"
        u"  02:43 стояло «+255 строк» — неверный подсчёт). Новый патч сделан из самих файлов (`a4_patch_make.sh REPO`: база — файлы\n"
        u"  HEAD, они равны `patch/base/`) и проверен до установки: на копии двух файлов HEAD даёт обе сухие копии байт в байт\n"
        u"  (расписка `p0mix-a4/probe/patch-check/make/`). Прежний патч сохранён рядом как `a4-dry.stale-0159.patch` — не применять.\n"
        u"  Объектная проверка (ниже) шла по исправленной копии: копия модуля в черновой стадии равна сухой копии, в порождённом C\n"
        u"  страж на месте.\n" % (stale, total),
    ),
    (
        u"  `a4_apply.py`, `a4_apply_check.py`, `a4_checks.sh`, `a4_graph.py`,",
        u"  `a4_apply.py`, `a4_apply_check.py`, `a4_patch_make.sh`, `a4_checks.sh`, `a4_graph.py`,",
    ),
]
LESSON = (
    u"   - широкие проверки и цепочка не пересекаются под lock; окно широких проверок — без полных выжимок.\n",
    u"   - патч сухой копии сверяется применением на копии файлов базы и сравнением с сухой копией байт в байт, числа патча\n"
    u"     читаются из `git apply --numstat`: патч A4, записанный в 01:59, не держал двух исправлений сухой копии от 02:00 —\n"
    u"     найдено в 02:41 при сверке, перегенерировано в 02:43;\n"
    u"   - широкие проверки и цепочка не пересекаются под lock; окно широких проверок — без полных выжимок.\n",
)
for path in TWO:
    text = io.open(path, encoding="utf-8", newline="").read()
    for old_text, new_text in PAIRS:
        if text.count(old_text) != 1:
            raise SystemExit("A4-HANDOVER-FIX15-REFUSED: %s: the text is found %d times: %r" % (path, text.count(old_text), old_text[:60]))
        text = text.replace(old_text, new_text)
    io.open(path, "w", encoding="utf-8", newline="").write(text)
    print("written %s" % path[-40:])
text = io.open(ONLY, encoding="utf-8", newline="").read()
old_text, new_text = LESSON
if text.count(old_text) != 1:
    raise SystemExit("A4-HANDOVER-FIX15-REFUSED: the lesson is found %d times" % text.count(old_text))
io.open(ONLY, "w", encoding="utf-8", newline="").write(text.replace(old_text, new_text))
print("written from_coder.md (the lesson)")

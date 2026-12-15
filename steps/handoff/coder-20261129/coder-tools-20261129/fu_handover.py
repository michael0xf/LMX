# Working tool of coder: the hand-over file from_coder.md at the pause (2026-11-29 03:00 SP). The block of the state is
# read from its template (every token filled from what is on disk and in git: the head, the wide checks recorded in the
# witness of the follow-up), the old block of 23:27 is replaced, the section about A4 is put right after it.
# The tool refuses when the wide checks are not recorded, when the head is not pushed, or when my changes are uncommitted.
#   python -I fu_handover.py REPO
import io
import subprocess
import sys

repo = sys.argv[1]
B = repo + "/build2/coder-grammar-20261127/"
F = repo + "/from_coder.md"
TEMPLATE = B + "p0mix-a2/handover-block.md"
A4 = B + "p0mix-a4/HANDOVER-A4.md"
WITNESS = repo + "/steps/witnesses/p0-prefix-step-20261128/notes.md"


def refuse(message):
    raise SystemExit("HANDOVER-REFUSED: " + message)


def git(*words):
    return subprocess.run(["git", "-C", repo] + list(words), stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout.decode("utf-8", "replace").strip()


def text_of(path):
    try:
        return io.open(path, encoding="utf-8").read()
    except IOError:
        refuse("missing " + path)


head = git("rev-parse", "HEAD")
origin = git("rev-parse", "origin/main")
if len(head) != 40 or head != origin:
    refuse("HEAD %r is not origin/main %r: commit and push first" % (head[:12], origin[:12]))
if git("status", "--porcelain", "--untracked-files=no"):
    refuse("tracked files are modified:\n" + git("status", "--porcelain", "--untracked-files=no"))
if "Record the wide checks" not in git("log", "-1", "--format=%s"):
    refuse("the head is not the commit of the record of the wide checks: %r" % git("log", "-1", "--format=%s"))
log = text_of(B + "p0mix-a2/fu-02/seq05.out")
if "WIDE-EXIT 0" not in log:
    refuse("the wide checks of the follow-up did not end with 0")
import re
starts = re.findall(r"SP (\d\d:\d\d:\d\d) full list start", log)
ends = re.findall(r"SP (\d\d:\d\d:\d\d) sequence end", log)
if len(starts) != 1 or len(ends) != 1:
    refuse("the times of the sequence")
witness = text_of(WITNESS)
if witness.count("## Широкие проверки набора") != 1:
    refuse("the witness of the follow-up does not hold the section of the wide checks once")
rows = []
for prefix in ("| Полный список", "| Самопроверки ядра", "| Набор графа", "| Самосборка", "| Фиксированная точка"):
    found = [line for line in witness.split("\n") if line.startswith(prefix)]
    if len(found) != 1:
        refuse("the row %r of the wide checks" % prefix)
    cells = [cell.strip() for cell in found[0].strip().strip("|").split("|")]
    rows.append("- %s: %s" % (cells[0].strip("`"), cells[1]))
result = ";\n   ".join(rows[:-1]) + ";\n   " + rows[-1] + "."
recorded = git("log", "-1", "--format=%cd", "--date=format:%H:%M")
values = {
    "@@STATE_TIME@@": recorded,
    "@@WIDE_COMMIT@@": head,
    "@@WIDE_TIMES@@": "%s–%s SP 29 Nov" % (starts[0][:5], ends[0][:5]),
    "@@WIDE_RESULT@@": result,
    "@@WIDE_RECORD_TIME@@": recorded + " SP 29 Nov",
}
block = text_of(TEMPLATE)
for token, value in values.items():
    block = block.replace(token, value)
block = block.replace("@{WIDE_RECORD_TIME}", values["@@WIDE_RECORD_TIME@@"])
if re.search(r"@@[A-Z_]+@@|@\{[A-Z_]+\}", block):
    refuse("tokens are left in the block")

text = text_of(F)
lines = text.split("\n")
first = [i for i, line in enumerate(lines) if line.startswith("## Состояние на 23:27")]
last = [i for i, line in enumerate(lines) if line.startswith("## Состояние на 20:53")]
if len(first) != 1 or len(last) != 1 or not first[0] < last[0]:
    refuse("the block of the state is not found once: %r %r" % (first, last))
if not lines[0].startswith("# Передача от coder"):
    refuse("the title line")
lines[0] = "# Передача от coder — 2026-11-29, %s (Сан-Паулу; часы машины = Сан-Паулу, UTC−3). ПАУЗА с 03:00 SP 29 ноября по приказу автора (через Sol, `SOL-CODER-PAUSE-0300-20261129`); работа шла по приказу Sol `SOL-CODER-V3-RESUME-20261129` до 03:00" % recorded
new = lines[:first[0]] + block.rstrip("\n").split("\n") + [""] + text_of(A4).rstrip("\n").split("\n") + [""] + lines[last[0]:]
io.open(F, "w", encoding="utf-8", newline="\n").write("\n".join(new))
print("written %s: the block of %d lines replaced by %d lines; the section A4 of %d lines after it" % (
    F, last[0] - first[0], len(block.rstrip("\n").split("\n")), len(text_of(A4).rstrip("\n").split("\n"))))
for row in rows:
    print("  " + row[:200])
print("  head %s | wide %s-%s" % (head[:9], starts[0][:5], ends[0][:5]))

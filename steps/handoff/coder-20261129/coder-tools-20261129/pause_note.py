# Working tool of coder: item 0 of the hand-over names the uncommitted edits of another session seen in the shared
# checkout at the moment of the pause (under tools/lmx_dev/native/ — the application of Sol; not mine). The list of the
# modified paths is read from git and must lie under that directory only. The text must be found exactly once.
#   python -I pause_note.py REPO
import io
import subprocess
import sys

repo, clock = sys.argv[1:3]
out = subprocess.run(["git", "-C", repo, "status", "--short"], stdout=subprocess.PIPE, check=True).stdout.decode("utf-8")
modified = [line[3:].strip() for line in out.split("\n") if line[:2].strip() == "M"]
if not modified or any(not name.startswith("tools/lmx_dev/native/") for name in modified):
    raise SystemExit("PAUSE-NOTE-REFUSED: the modified paths are not only under tools/lmx_dev/native/: %r" % modified)
names = ", ".join("`" + name.rsplit("/", 1)[-1] + "`" for name in modified)
print("modified by another session: %s" % names)
path = repo + "/from_coder.md"
text = io.open(path, encoding="utf-8", newline="").read()
OLD = u"   по заказу автора, его ведёт Sol (`SOL-CODER-A4-HANDOVER-ACK-20261129`); не трогать. Коммит Sol не тронул двух файлов\n"
NEW = (u"   по заказу автора, его ведёт Sol (`SOL-CODER-A4-HANDOVER-ACK-20261129`); не трогать. В %s SP в дереве стояли\n"
       u"   незакоммиченные правки Sol под этим каталогом (%s) — не мои, не трогать и не ставить в индекс. Коммит Sol не тронул двух файлов\n" % (clock, names))
if text.count(OLD) != 1:
    raise SystemExit("PAUSE-NOTE-REFUSED: the text is found %d times" % text.count(OLD))
io.open(path, "w", encoding="utf-8", newline="").write(text.replace(OLD, NEW))
print("written from_coder.md (item 0: the edits of another session)")

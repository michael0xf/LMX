# Working tool of coder, run AFTER `pause_mark.py REPO done ...`: item 0 of the state block of the hand-over is written
# anew from git: the head (a commit of Sol stood on origin/main at 02:50 SP 29 Nov), my last commit, the files of
# foreign sessions, and the sentence that the commit of Sol does not touch the base of the A4 patch (asserted from git
# before anything is written). The sentence about the base of A4 is added to the twin too.
#   python -I pause_item0.py REPO
import io
import subprocess
import sys

repo = sys.argv[1]
A = repo + "/build2/coder-grammar-20261127/p0mix-a4/"
MINE = "907c9760dc19432995ec8f72b51797037f891dda"
BASE = ["selfbuild/src/l2src/l2_graph_tool.lm2", "selfbuild/tools/suite.lm2", "selfbuild/inputs.sha256",
        "tests/parser/current/expectations.json"]


def git(*words):
    return subprocess.run(["git", "-C", repo] + list(words), stdout=subprocess.PIPE, check=True).stdout.decode("utf-8").strip()


head = git("rev-parse", "HEAD")
origin = git("rev-parse", "origin/main")
if head != origin:
    raise SystemExit("PAUSE-ITEM0-REFUSED: HEAD %s is not origin/main %s" % (head[:9], origin[:9]))
author = git("log", "-1", "--format=%an", head)
subject = git("log", "-1", "--format=%s", head)
when = git("log", "-1", "--format=%ad", "--date=format:%H:%M", head)
if git("rev-list", "--count", MINE + ".." + head) != "1" or author != "codex":
    raise SystemExit("PAUSE-ITEM0-REFUSED: the commits after mine are not exactly one of codex")
changed = [line for line in git("diff", "--name-only", MINE, head).split("\n") if line]
if not changed or any(not line.startswith("tools/lmx_dev/native/") for line in changed):
    raise SystemExit("PAUSE-ITEM0-REFUSED: the commit of Sol touches other paths: %r" % changed)
if git("diff", "--name-only", MINE, head, "--", *BASE):
    raise SystemExit("PAUSE-ITEM0-REFUSED: the base of A4 changed")
subprocess.run(["git", "-C", repo, "apply", "--check", A + "patch/a4-dry.patch"], check=True)
print("HEAD %s (%s, %s SP, %s; %d files under tools/lmx_dev/native/); the A4 patch is clean on it" % (
    head[:9], author, when, subject, len(changed)))

path = repo + "/from_coder.md"
text = io.open(path, encoding="utf-8", newline="").read()
START = u"0. **HEAD = origin/main = `" + MINE + u"`** (мой): запись широких проверок дополнения A2."
END = u"удалены, список cron пуст.\n"
if text.count(START) != 1 or text.count(END) != 1 or text.index(START) > text.index(END):
    raise SystemExit("PAUSE-ITEM0-REFUSED: the item is found start %d, end %d" % (text.count(START), text.count(END)))
first, last = text.index(START), text.index(END) + len(END)
ITEM = (
    u"0. **HEAD = origin/main = `%s`** — коммит Sol (%s SP 29 Nov, `%s`: %d новых файлов только под `tools/lmx_dev/native/`).\n"
    u"   Мой последний коммит — `%s` (01:55 SP): запись широких проверок\n"
    u"   дополнения A2. Код дополнения A2 — `bb5a088b669eeade42fbbdc86ceb5877d27edf5a` (00:43). В рабочем дереве НЕТ моих\n"
    u"   незакоммиченных правок отслеживаемых файлов. `from_coder.md` — файл передачи, в репозиторий не входит. Чужие\n"
    u"   неотслеживаемые файлы не трогать: `docs/tasks/ffgg.txt`, `steps/handoff/m11-step5b-inventory-appendix-20261111.md`,\n"
    u"   `steps/witnesses/used-scope-20261020/reference-producer117.patch`. `tools/lmx_dev/native/` — отдельное приложение L2\n"
    u"   по заказу автора, его ведёт Sol (`SOL-CODER-A4-HANDOVER-ACK-20261129`); не трогать. Коммит Sol не тронул двух файлов\n"
    u"   базы A4, манифеста и ожиданий: патч A4 чист и на новом дереве (проверено в 02:50 SP). Машинный lock свободен, тяжёлых\n"
    u"   процессов моих нет, окно lmx-dev закрыто; все четыре cron сеанса (`994e87e6`, `14f13d66`, `9a5f3d05`, `d079321f`)\n"
    u"   удалены, список cron пуст.\n" % (head, when, subject, len(changed), MINE)
)
io.open(path, "w", encoding="utf-8", newline="").write(text[:first] + ITEM + text[last:])
print("written from_coder.md (item 0)")

OLD = (u"  `git apply --check p0mix-a4/patch/a4-dry.patch` чист на этом дереве (проверено в 23:20 SP 28 Nov и снова в 02:43 SP 29 Nov\n"
       u"  для перегенерированного патча).\n")
NEW = OLD + (u"  Коммит Sol `%s` (%s SP 29 Nov, только `tools/lmx_dev/native/`) не тронул этих двух файлов, манифеста и ожиданий:\n"
             u"  патч чист и на дереве `%s` (проверено в 02:50 SP).\n" % (head[:9], when, head[:9]))
for name in [path, A + "HANDOVER-A4.md"]:
    body = io.open(name, encoding="utf-8", newline="").read()
    if body.count(OLD) != 1:
        raise SystemExit("PAUSE-ITEM0-REFUSED: %s: the sentence of the base is found %d times" % (name, body.count(OLD)))
    io.open(name, "w", encoding="utf-8", newline="").write(body.replace(OLD, NEW))
    print("written %s (the base of the patch)" % name[-40:])

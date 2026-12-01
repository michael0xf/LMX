# Working tool of coder: item 0 of the state block of the hand-over is written anew from git (two commits of Sol stood on
# main after mine by 03:19 SP 29 Nov) and the sentence about the base of the A4 patch in the A4 section and in the twin
# names both. Everything is asserted from git before anything is written.
#   python -I pause_item0b.py REPO
import io
import subprocess
import sys

repo = sys.argv[1]
A = repo + "/build2/coder-grammar-20261127/p0mix-a4/"
MINE = "907c9760dc19432995ec8f72b51797037f891dda"
BASE = ["selfbuild/src/l2src/l2_graph_tool.lm2", "selfbuild/tools/suite.lm2", "selfbuild/inputs.sha256",
        "tests/parser/current/expectations.json"]
NOW = sys.argv[2]


def git(*words):
    return subprocess.run(["git", "-C", repo] + list(words), stdout=subprocess.PIPE, check=True).stdout.decode("utf-8").strip()


head = git("rev-parse", "HEAD")
if head != git("rev-parse", "origin/main"):
    raise SystemExit("PAUSE-ITEM0B-REFUSED: HEAD is not origin/main")
commits = git("log", "--format=%h|%an|%ad|%s", "--date=format:%H:%M", MINE + ".." + head).split("\n")
rows = [line.split("|", 3) for line in commits]
if not rows or any(row[1] != "codex" for row in rows):
    raise SystemExit("PAUSE-ITEM0B-REFUSED: the commits after mine are not all of codex: %r" % rows)
changed = [line for line in git("diff", "--name-only", MINE, head).split("\n") if line]
if not changed or any(not line.startswith("tools/lmx_dev/native/") for line in changed):
    raise SystemExit("PAUSE-ITEM0B-REFUSED: the commits of Sol touch other paths: %r" % changed)
if git("diff", "--name-only", MINE, head, "--", *BASE):
    raise SystemExit("PAUSE-ITEM0B-REFUSED: the base of A4 changed")
subprocess.run(["git", "-C", repo, "apply", "--check", A + "patch/a4-dry.patch"], check=True)
last = rows[0]
others = [row[0] for row in rows[1:]]
print("HEAD %s (%s, %s SP, %s); %d commits of codex after mine; the A4 patch is clean on it" % (
    head[:9], last[1], last[2], last[3], len(rows)))

path = repo + "/from_coder.md"
text = io.open(path, encoding="utf-8", newline="").read()
START = u"0. **HEAD = origin/main = `dde74faa5d26babfa9fd98bd16dfcbbeeec15088`** — коммит Sol ("
END = u"удалены, список cron пуст.\n"
if text.count(START) != 1 or text.count(END) != 1 or text.index(START) > text.index(END):
    raise SystemExit("PAUSE-ITEM0B-REFUSED: the item is found start %d, end %d" % (text.count(START), text.count(END)))
first, last_index = text.index(START), text.index(END) + len(END)
ITEM = (
    u"0. **HEAD = origin/main = `%s`** — коммит Sol (%s SP 29 Nov, `%s`: всего %d файлов под `tools/lmx_dev/native/` за оба\n"
    u"   коммита Sol — этот и `%s`). Мой последний коммит кода — `%s` (01:55 SP): запись широких\n"
    u"   проверок дополнения A2; затем по указанию автора закоммичены пакет передачи `steps/handoff/coder-20261129/` и этот файл\n"
    u"   (коммит следует за `%s`, его хеш — в `git log`). Код дополнения A2 — `bb5a088b669eeade42fbbdc86ceb5877d27edf5a` (00:43).\n"
    u"   В рабочем дереве НЕТ моих незакоммиченных правок отслеживаемых файлов. `from_coder.md` — файл передачи в корне\n"
    u"   репозитория. Чужие неотслеживаемые файлы не трогать: `docs/tasks/ffgg.txt`,\n"
    u"   `steps/handoff/m11-step5b-inventory-appendix-20261111.md`, `steps/witnesses/used-scope-20261020/reference-producer117.patch`.\n"
    u"   `tools/lmx_dev/native/` — отдельное приложение L2 по заказу автора, его ведёт Sol\n"
    u"   (`SOL-CODER-A4-HANDOVER-ACK-20261129`); не трогать. Оба коммита Sol не тронули двух файлов базы A4, манифеста и\n"
    u"   ожиданий: патч A4 чист и на новом дереве (проверено в %s SP). Машинный lock свободен, тяжёлых процессов моих нет, окно\n"
    u"   lmx-dev закрыто; все четыре cron сеанса (`994e87e6`, `14f13d66`, `9a5f3d05`, `d079321f`) удалены, список cron пуст.\n"
    % (head, last[2], last[3], len(changed), "`, `".join(others), MINE, head[:9], NOW)
)
io.open(path, "w", encoding="utf-8", newline="").write(text[:first] + ITEM + text[last_index:])
print("written from_coder.md (item 0)")

OLD = (u"  Коммит Sol `dde74faa5` (02:44 SP 29 Nov, только `tools/lmx_dev/native/`) не тронул этих двух файлов, манифеста и ожиданий:\n"
       u"  патч чист и на дереве `dde74faa5` (проверено в 02:50 SP).\n")
NEW = (u"  Коммиты Sol `dde74faa5` (02:44 SP) и `%s` (%s SP) 29 Nov (только `tools/lmx_dev/native/`) не тронули этих двух файлов,\n"
       u"  манифеста и ожиданий: патч чист и на дереве `%s` (проверено в %s SP).\n" % (head[:9], last[2], head[:9], NOW))
for name in [path, A + "HANDOVER-A4.md"]:
    body = io.open(name, encoding="utf-8", newline="").read()
    if body.count(OLD) != 1:
        raise SystemExit("PAUSE-ITEM0B-REFUSED: %s: the sentence of the base is found %d times" % (name, body.count(OLD)))
    io.open(name, "w", encoding="utf-8", newline="").write(body.replace(OLD, NEW))
    print("written %s (the base of the patch)" % name[-40:])

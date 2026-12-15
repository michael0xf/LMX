# Working tool of coder: the witness of the follow-up of the slice P0/MIX A2, every hash and every number read from the
# file it names. The generator refuses to write when a receipt is not the one expected before the run of the candidate.
#   python -I fu_witness.py REPO TEXT OUT
import hashlib
import io
import os
import re
import sys

repo, text_path, out_path = sys.argv[1:4]
B = repo + "/build2/coder-grammar-20261127/"
S = B + "stage-p0a2-fu-02/"
T = repo + "/selfbuild/"
A = B + "p0mix-a2/fu-02/"
V = B + "p0mix-a2/visits-fu02/"
C = B + "p0mix-a2/corpus-fu02/"
P = repo + "/tests/parser/"
TAG = "coder-p0a2f02"


def sha(path):
    with open(path, "rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def stop(message):
    raise SystemExit("FU-WITNESS-REFUSED: " + message)


def lines_of(path):
    if not os.path.exists(path):
        stop("missing " + path)
    return io.open(path, encoding="utf-8", errors="replace").read().split("\n")


def one(path, prefix):
    found = [item for item in lines_of(path) if item.startswith(prefix)]
    if len(found) != 1:
        stop("%s: %d lines start with %r" % (path, len(found), prefix))
    return found[0]


values = {
    "@@TOOL@@": sha(S + TAG + "-tool01/lmxtool-tool.exe"),
    "@@FE@@": sha(S + TAG + "-feh01/l2trans.exe"),
    "@@RT@@": sha(S + TAG + "-rt02/driver.o"),
    "@@RTO@@": sha(S + TAG + "-rt02/driver-observe.o"),
    "@@GRAPH@@": sha(S + TAG + "-graph02/graph_trans-prod.exe"),
    "@@MANIFEST@@": sha(T + "inputs.sha256"),
    "@@P0@@": sha(T + "src/l2src/p0_parser.lm2"),
    "@@TOOLMOD@@": sha(T + "src/l2src/l2_graph_tool.lm2"),
    "@@BUILD@@": sha(T + "tools/build.lm2"),
    "@@SUITE@@": sha(T + "tools/suite.lm2"),
    "@@EXPECT@@": sha(P + "current/expectations.json"),
}
if values["@@MANIFEST@@"] != sha(S + "inputs.sha256"):
    stop("the manifest of the tree and of the stage differ")

# ---- the chain ------------------------------------------------------------------------------------------------
chain_path = A + "chain.out"
chain = lines_of(chain_path)
if not [item for item in chain if item.startswith("CHAIN-DONE ")]:
    stop("the chain did not end")
if not one(chain_path, "manifest: ").startswith("manifest: 1936 files, sha " + values["@@MANIFEST@@"][:8]):
    stop("the manifest line of the chain")
if not [item for item in chain if item == "rt02 driver.o = rt01 (" + values["@@RT@@"][:8] + ")"]:
    stop("rt02 is not rt01")
if values["@@RT@@"] != sha(S + TAG + "-rt01/driver.o"):
    stop("the hash of rt02 differs from rt01")
for prefix, key in (("graph02: ", "@@GRAPH@@"), ("feh01: ", "@@FE@@"), ("tool: ", "@@TOOL@@")):
    if not [item for item in chain if item.startswith(prefix + values[key][:8])]:
        stop("the line " + prefix.strip() + " of the chain")
values["@@CHAIN_TIMES@@"] = "%s–%s; rt02 равен rt01 байт в байт" % (
    one(chain_path, "start ").split()[1][:5], one(chain_path, "CHAIN-DONE ").split()[1][:5])

# ---- the checks: every line as expected before the run --------------------------------------------------------
checks = lines_of(A + "checks.out")
if not [item for item in checks if item == "FU-CHECKS-DONE"]:
    stop("the checks did not end")


def line(prefix):
    found = [item for item in checks if item.startswith(prefix)]
    if len(found) != 1:
        stop("%r: %d lines" % (prefix, len(found)))
    return found[0][len(prefix):].strip()


def squash(text):
    return " ".join(text.split())


if line("parser-suite candidate:") != "exit 0 | PARSER-SUITE 697 cases, 0 failed":
    stop("the suite of the candidate: %r" % line("parser-suite candidate:"))
values["@@SUITE_CAND@@"] = "PARSER-SUITE 697 cases, 0 failed"
if line("parser-suite base:") != "exit 0 | PARSER-SUITE 664 cases, 0 failed":
    stop("the suite of the base: %r" % line("parser-suite base:"))
values["@@SUITE_BASE@@"] = "PARSER-SUITE 664 cases, 0 failed"
bounds = "PARSER-BOUNDS cases 507 rows 545 nested 100 empty 83 multiline 46 mix 79 failed 0"
for prefix in ("parser-bounds candidate:", "parser-bounds base:"):
    if squash(line(prefix)) != "exit 0 | " + bounds:
        stop("the bounds: " + prefix)
values["@@BOUNDS@@"] = "`%s` с обеих сторон" % bounds
# 632 sources of the published A3 expectations stand in the corpus, each read in three ways (a3_counts.py).
if line("corpus by its sources:") != "SAME 1896, DIFFERENT 0 | different lines: 0 | python exit 0":
    stop("the corpus by its sources: %r" % line("corpus by its sources:"))
values["@@CASES@@"] = "`SAME 1896, DIFFERENT 0`"
shape = re.compile(r"A3-TREE files (\d+) \| SAME (\d+) \(accepted by both (\d+), refused by both (\d+)\) \| shifts of the slice (\d+)"
                   r" \| problems (\d+) \| started again (\d+) \| python exit (\d+)$")
whole = {}
for name, prefix in (("own", "own sources and the parser corpus: "), ("docs", "docs sources: ")):
    m = shape.match(line(prefix))
    if not m or m.group(1) != m.group(2) or m.group(5) != "0" or m.group(6) != "0" or m.group(8) != "0":
        stop("the sources read whole (%s): %r" % (name, line(prefix)))
    whole[name] = m
values["@@OWN@@"] = "файлов %s, равны %s (приняты обоими %s, отвергнуты обоими %s); сдвигов 0, проблем 0" % whole["own"].group(1, 2, 3, 4)
values["@@DOCS@@"] = "файлов %s, равны %s (приняты обоими %s, отвергнуты обоими %s); сдвигов 0, проблем 0" % whole["docs"].group(1, 2, 3, 4)
values["@@AGAIN@@"] = str(int(whole["own"].group(7)) + int(whole["docs"].group(7)))
values["@@PAIRS@@"] = "равен ожидаемому выводу A3 (со свёрнутыми CR)"
if line("paired control:") != "EQUAL to the expected output of A3 with CR folded (26 pairs, 6 alone forms)":
    stop("the paired control: %r" % line("paired control:"))
parts = re.findall(r"A2-CORPUS (lines|offsets|each):\s+files ok (\d+) differing (\d+) \| readings (\d+) equal (\d+)", line("corpus in parts:"))
if [item[0] for item in parts] != ["lines", "offsets", "each"] or any(int(item[2]) != 0 or item[3] != item[4] for item in parts) \
        or not line("corpus in parts:").endswith("| python exit 0"):
    stop("the corpus in parts: %r" % line("corpus in parts:")[:300])
values["@@PARTS@@"] = "; ".join("%s: файлов без различий %s, с различиями 0, чтений %s, равных %s" % (
    {"lines": "по строкам", "offsets": "по смещениям", "each": "каждым разрезом отдельно"}[item[0]], item[1], item[3], item[4]) for item in parts)
if line("probes:") != "probes 26 | SAME 26 | DIFFERENT 0 | python exit 0":
    stop("the probes: %r" % line("probes:"))
values["@@PROBES@@"] = "`SAME 26, DIFFERENT 0`"
ledgers = "BOUNDSDIFF cases 598 | rows read 505 | sum of the summaries 505 (cases with rows not read 0) | rows with the label PRE_SCAN -> RETURNED 0 in 0 cases | cases with every row equal 598 | bad 0 | python exit 0"
if line("ledgers:") != ledgers:
    stop("the ledgers: %r" % line("ledgers:"))
values["@@LEDGERS@@"] = "cases 598, cases with every row equal 598, bad 0"
if line("hosted sweep:") != "201 sources with a string literal, SAME 201, DIFFERENT 0 | python exit 0":
    stop("the hosted sweep: %r" % line("hosted sweep:"))
values["@@HOSTED@@"] = "`201 sources with a string literal, SAME 201, DIFFERENT 0`"
starts = [item for item in checks if item.endswith("FU checks start")]
ends = [item for item in checks if item.endswith("FU checks end")]
if len(starts) != 1 or len(ends) != 1:
    stop("the times of the checks")
values["@@TIMES@@"] = starts[0][:5] + "–" + ends[0][:5]

# ---- the deep look: every case with the word `deep` passed in the suite ---------------------------------------
suite_log = "\n".join(lines_of(A + "light/ps-candidate.out"))
deep = 0
with io.open(P + "current/expectations.json", encoding="utf-8") as handle:
    import json
    entries = json.load(handle)
deep = len([e for e in entries if "deep" in str(e.get("parts", ""))])
waits = len([e for e in entries if "waits" in str(e.get("parts", ""))])
if len(entries) != 697 or deep == 0:
    stop("the expectations: %d entries, %d with the word deep" % (len(entries), deep))
if "FAIL" in suite_log:
    stop("the suite of the candidate holds a FAIL")
values["@@DEEP_CASES@@"] = "%d" % deep
values["@@WAIT_CASES@@"] = "%d" % waits

# ---- the paired control against its expected output ----------------------------------------------------------
if io.open(A + "pairs.out", encoding="utf-8", errors="replace").read() != io.open(B + "p0mix-a3/pairs-expected.out", encoding="utf-8", errors="replace").read():
    stop("the paired control differs from its expected output")

# ---- the counters under gdb -------------------------------------------------------------------------------------
VB = B + "p0mix-a2/visits-base-all/"


def visits(path):
    """calls and bytes of the three counted functions in one gdb log (the missing ones answer 0)."""
    if "VISITS-END" not in "\n".join(lines_of(path)):
        stop("the gdb run did not end: " + path)
    found = []
    for name in ("lm_p0_prefix_scan_step", "lm_p0_scan_layout_prefix", "lm_p0_layout_scan_run"):
        m = re.match(r"VISITS %s calls (\d+) bytes (\d+)$" % re.escape(name), one(path, "VISITS %s " % name))
        if not m:
            stop("the shape of a VISITS line in " + path)
        found.append((m.group(1), m.group(2)))
    return found


gdb_rows = []
for name in sorted(os.listdir(V)) if os.path.isdir(V) else []:
    folder = V + name
    if not os.path.isdir(folder):
        continue
    cells = [name]
    for how in ("whole", "lines", "bytes"):
        cells.append((how, visits(folder + "/visits-%s.log" % how), visits(VB + name + "/visits-%s.log" % how)))
    gdb_rows.append(cells)
if not gdb_rows:
    stop("no gdb receipts under " + V)
HOW = {"whole": u"целиком", "lines": u"по строкам", "bytes": u"побайтово"}
GDB = [u"Производственный инструмент не имеет отладочной информации: точки останова стоят на первой инструкции каждой",
       u"функции; смещения полей записи `LmP0LayoutScan` (`a2_offsets.c` для базы, `fu_offsets.c` для кандидата дополнения —",
       u"каждая собрана против заголовка своего набора) — в `offsets.txt` каждого набора. Фиксура читается тремя способами:",
       u"целиком, у начала каждой строки, побайтово. Считаются число вызовов и число байт, на которые продвинулась запись",
       u"(следующий непрочитанный байт на выходе против входа; для одноразового скана — ответ против начала). База",
       u"`coder-p0a303` измерена тем же сценарием на тех же фиксурах (`p0mix-a2/visits-base-all/`); шага префикса в ней нет.",
       u"Кандидат дополнения — `p0mix-a2/visits-fu02/`.", u"",
       u"| Фикстура | Чтение | шаг префикса: вызовов / байт | обёртка целого входа: вызовов / байт | скан раскладки: вызовов / байт | база, одноразовый скан: вызовов / байт | база, скан раскладки: вызовов / байт |",
       u"| --- | --- | --- | --- | --- | --- | --- |"]
for cells in gdb_rows:
    for how, cand, base in cells[1:]:
        GDB.append(u"| `%s` | %s | %s / %s | %s / %s | %s / %s | %s / %s | %s / %s |" % (
            cells[0].replace(".lmx", ""), HOW[how], cand[0][0], cand[0][1], cand[1][0], cand[1][1], cand[2][0], cand[2][1],
            base[1][0], base[1][1], base[2][0], base[2][1]))
values["@@GDB_TEXT@@"] = "\n".join(GDB)

# ---- the corpus in parts ------------------------------------------------------------------------------------------
CORPUS = []
for root in ("tools", "src", "parser", "tests", "docs"):
    path = C + root + ".out"
    text = "\n".join(lines_of(path))
    if "CORPUS-EXIT 0" not in text:
        stop("the corpus in parts did not end cleanly: " + path)
    files = re.findall(r"^A2-CORPUS files (\d+)$", text, re.M)
    rows = re.findall(r"^A2-CORPUS (lines|offsets|each):\s+files ok (\d+) differing (\d+) \| readings (\d+) equal (\d+)$", text, re.M)
    capped = re.findall(r"^A2-CORPUS by lines with every line start \d+ files; with 2000 line starts spread over the file (\d+) files$", text, re.M)
    if len(files) != 1 or len(capped) != 1 or [r[0] for r in rows] != ["lines", "offsets", "each"] or any(int(r[2]) != 0 or r[3] != r[4] for r in rows):
        stop("the corpus in parts: " + path)
    CORPUS.append((root, int(files[0]), rows, int(capped[0])))
total_files = sum(item[1] for item in CORPUS)
total_readings = sum(int(r[3]) for item in CORPUS for r in item[2])
total_capped = sum(item[3] for item in CORPUS)
times = lines_of(C + "times.out")
t_start = [item for item in times if re.match(r"^\d\d:\d\d:\d\d start$", item)]
t_end = [item for item in times if item.endswith(" all roots end")]
if len(t_start) != 1 or len(t_end) != 1:
    stop("the times of the corpus in parts: %r" % times[-4:])
values["@@CORPUS_TEXT@@"] = (
    u"Каждый источник под пятью корнями прочитан инструментом кандидата целиком и частями (по строкам — у %d файлов длиннее\n"
    u"2000 строк в 2000 стартов строк, — по смещениям, каждым разрезом классов обзора отдельно), и каждое чтение частями\n"
    u"сравнено инструментом с чтением целиком: %d файлов, %d чтений, 0 различий (%s–%s). Полная выжимка шла после окна\n"
    u"широких проверок A3, не рядом с ним.\n\n| Корневой каталог | файлов | по строкам: файлов / чтений | по смещениям: файлов / чтений | каждым разрезом: файлов / чтений |\n| --- | --- | --- | --- | --- |\n%s"
) % (total_capped, total_files, total_readings, t_start[0][:5], t_end[0][:5], "\n".join(
    u"| `%s` | %d | %s / %s | %s / %s | %s / %s |" % (
        {"tools": "selfbuild/tools", "src": "selfbuild/src", "parser": "tests/parser", "tests": "selfbuild/tests", "docs": "docs"}[item[0]], item[1],
        item[2][0][1], item[2][0][3], item[2][1][1], item[2][1][3], item[2][2][1], item[2][2][3]) for item in CORPUS))

text = io.open(text_path, encoding="utf-8").read()
for token, value in values.items():
    text = text.replace(token, value)
left = sorted(set(re.findall(r"@@[A-Z_]+@@", text)))
if left:
    stop("tokens are left: %s" % left)
os.makedirs(os.path.dirname(out_path), exist_ok=True)
io.open(out_path, "w", encoding="utf-8", newline="\n").write(text)
print("written %s" % out_path)
for token in ("@@TOOL@@", "@@FE@@", "@@RT@@", "@@RTO@@", "@@GRAPH@@", "@@MANIFEST@@", "@@P0@@", "@@TOOLMOD@@", "@@BUILD@@", "@@SUITE@@", "@@EXPECT@@"):
    print("  %s %s" % (token.strip("@"), values[token]))
print("  chain %s | checks %s | deep cases %s | wait cases %s | again %s" % (values["@@CHAIN_TIMES@@"], values["@@TIMES@@"], values["@@DEEP_CASES@@"], values["@@WAIT_CASES@@"], values["@@AGAIN@@"]))
print("  corpus in parts: files %d readings %d | gdb fixtures %d" % (total_files, total_readings, len(gdb_rows)))

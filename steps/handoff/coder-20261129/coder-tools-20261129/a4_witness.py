# DRAFT (coder, 2026-11-29 02:25 SP, before the pause): the witness generator of the slice P0/MIX A4, written after the
# follow-up's (fu_witness.py, which ran) and NEVER RUN: no candidate of A4 exists. It refuses on any line that is not the
# one expected here; when it refuses, read the receipt and correct the expectation from the rule, never from the run.
# Every hash and every number is read from the file it names.
#   python -I a4_witness.py REPO TEXT OUT
import hashlib
import io
import json
import os
import re
import sys

repo, text_path, out_path = sys.argv[1:4]
B = repo + "/build2/coder-grammar-20261127/"
S = B + "stage-p0a4-01/"
T = repo + "/selfbuild/"
A = B + "p0mix-a4/a4-01/"
P = repo + "/tests/parser/"
TAG = "coder-p0a401"


def sha(path):
    with open(path, "rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def stop(message):
    raise SystemExit("A4-WITNESS-REFUSED: " + message)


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
    "@@TOOLMOD@@": sha(T + "src/l2src/l2_graph_tool.lm2"),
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


# ---- the light checks: every line as expected before the run ----------------------------------------------------
def squash(text):
    return " ".join(text.split())


checks = lines_of(A + "checks.out")
if not [item for item in checks if item == "A4-CHECKS-DONE"]:
    stop("the checks did not end")


def line(prefix):
    found = [item for item in checks if item.startswith(prefix)]
    if len(found) != 1:
        stop("%r: %d lines" % (prefix, len(found)))
    return found[0][len(prefix):].strip()


def expect(prefix, wanted):
    found = squash(line(prefix))
    if found != squash(wanted):
        stop("%r is %r, expected %r" % (prefix, found, wanted))
    return found


expect("parser-suite candidate:", "exit 0 | PARSER-SUITE 715 cases, 0 failed")
values["@@SUITE_CAND@@"] = "PARSER-SUITE 715 cases, 0 failed"
expect("parser-suite base:", "exit 0 | PARSER-SUITE 697 cases, 0 failed")
values["@@SUITE_BASE@@"] = "PARSER-SUITE 697 cases, 0 failed"
bounds = "PARSER-BOUNDS cases 507 rows 545 nested 100 empty 83 multiline 46 mix 79 failed 0"
for prefix in ("parser-bounds candidate:", "parser-bounds base:"):
    expect(prefix, "exit 0 | " + bounds)
values["@@BOUNDS@@"] = "`%s` с обеих сторон" % bounds
# 642 sources of the published follow-up stand in the corpus, each read in three ways (a3_counts.py).
expect("corpus by its sources:", "SAME 1926, DIFFERENT 0 | different lines: 0 | python exit 0")
values["@@CASES@@"] = "`SAME 1926, DIFFERENT 0`"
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
expect("paired control:", "EQUAL to the expected output of A3 with CR folded (26 pairs, 6 alone forms)")
values["@@PAIRS@@"] = "равен ожидаемому выводу A3 (со свёрнутыми CR)"
parts = re.findall(r"A2-CORPUS (lines|offsets|each):\s+files ok (\d+) differing (\d+) \| readings (\d+) equal (\d+)", line("corpus in parts:"))
if [item[0] for item in parts] != ["lines", "offsets", "each"] or any(int(item[2]) != 0 or item[3] != item[4] for item in parts) \
        or not line("corpus in parts:").endswith("| python exit 0"):
    stop("the corpus in parts: %r" % line("corpus in parts:")[:300])
values["@@PARTS@@"] = "; ".join("%s: файлов без различий %s, с различиями 0, чтений %s, равных %s" % (
    {"lines": "по строкам", "offsets": "по смещениям", "each": "каждым разрезом отдельно"}[item[0]], item[1], item[3], item[4]) for item in parts)
expect("probes:", "probes 26 | SAME 26 | DIFFERENT 0 | python exit 0")
values["@@PROBES@@"] = "`SAME 26, DIFFERENT 0`"
expect("ledgers:", "BOUNDSDIFF cases 598 | rows read 505 | sum of the summaries 505 (cases with rows not read 0) | rows with the label PRE_SCAN -> RETURNED 0 in 0 cases | cases with every row equal 598 | bad 0 | python exit 0")
values["@@LEDGERS@@"] = "cases 598, cases with every row equal 598, bad 0"
expect("hosted sweep:", "201 sources with a string literal, SAME 201, DIFFERENT 0 | python exit 0")
values["@@HOSTED@@"] = "`201 sources with a string literal, SAME 201, DIFFERENT 0`"
starts = [item for item in checks if item.endswith("A4 checks start")]
ends = [item for item in checks if item.endswith("A4 checks end")]
if len(starts) != 1 or len(ends) != 1:
    stop("the times of the checks")
values["@@TIMES@@"] = starts[0][:5] + "–" + ends[0][:5]
if "FAIL" in "\n".join(lines_of(A + "light/ps-candidate.out")):
    stop("the suite of the candidate holds a FAIL")
with io.open(P + "current/expectations.json", encoding="utf-8") as handle:
    entries = json.load(handle)
graph_cases = len([e for e in entries if "graph" in e])
mark_cases = len([e for e in entries if "boundaries" in str(e.get("parts", ""))])
if len(entries) != 715 or graph_cases != 13 or mark_cases != 5:
    stop("the expectations: %d entries, %d with the property graph, %d with boundaries" % (len(entries), graph_cases, mark_cases))
values["@@GRAPH_CASES@@"] = "%d" % graph_cases
values["@@MARK_CASES@@"] = "%d" % mark_cases

# ---- the sweep of the graph (2.3) ---------------------------------------------------------------------------------
g = "\n".join(lines_of(A + "graph.out"))
if "A4-GRAPH-END" not in g:
    stop("the sweep of the graph did not end")
gm = re.search(r"^A4-GRAPH files (\d+) \| accepted by the builder whole (\d+) \| refused (\d+)$", g, re.M)
gl = re.search(r"^A4-GRAPH by lines: readings (\d+) equal (\d+) differing (\d+)$", g, re.M)
gc = re.search(r"^A4-GRAPH as one chunk: readings (\d+) equal (\d+) differing (\d+)$", g, re.M)
if not (gm and gl and gc) or int(gm.group(2)) + int(gm.group(3)) != int(gm.group(1)) or gl.group(3) != "0" or gc.group(3) != "0" \
        or gl.group(1) != gl.group(2) or gc.group(1) != gc.group(2):
    stop("the sweep of the graph: %r" % g[-500:])
values["@@GRAPH_FILES@@"], values["@@GRAPH_ACC@@"] = gm.group(1), gm.group(2)
values["@@GRAPH_LINES@@"] = "%s из %s" % (gl.group(2), gl.group(1))
values["@@GRAPH_CHUNK@@"] = "%s из %s" % (gc.group(2), gc.group(1))

# ---- the receipt of the marks of MIX (2.2) --------------------------------------------------------------------------
m = "\n".join(lines_of(A + "mix.out"))
if "A4-MIX-END" not in m:
    stop("the receipt of MIX did not end")
mm = re.search(r"^A4-MIX files read whole (\d+) \| sources with a mark (\d+) \| marks (\d+)$", m, re.M)
ml = re.search(r"^A4-MIX by lines: readings (\d+) equal (\d+) differing (\d+)$", m, re.M)
me = re.search(r"^A4-MIX each cut of the classes: readings (\d+) equal (\d+) differing (\d+)$", m, re.M)
if not (mm and ml and me) or ml.group(3) != "0" or me.group(3) != "0" or ml.group(1) != ml.group(2) or me.group(1) != me.group(2):
    stop("the receipt of MIX: %r" % m[-500:])
values["@@MIX_FILES@@"], values["@@MIX_SOURCES@@"], values["@@MIX_MARKS@@"] = mm.group(1), mm.group(2), mm.group(3)
values["@@MIX_LINES@@"] = "%s из %s" % (ml.group(2), ml.group(1))
values["@@MIX_EACH@@"] = "%s из %s" % (me.group(2), me.group(1))

# ---- the outcomes of the heads `py.` (2.5) --------------------------------------------------------------------------
py = "\n".join(lines_of(A + "py/py-outcomes.out"))
pm = re.search(r"^The py form against the c form with the prefix replaced \(pairs where both sides have the answer\): "
               r"tree (\d+) of (\d+) \| lowered tree (\d+) of (\d+) \| graph (\d+) of (\d+)$", py, re.M)
if not pm:
    stop("the outcomes of the heads py.: the line of the comparison is not found")
values["@@PY_TREE@@"] = "%s из %s" % (pm.group(1), pm.group(2))
values["@@PY_LOWERED@@"] = "%s из %s" % (pm.group(3), pm.group(4))
values["@@PY_GRAPH@@"] = "%s из %s" % (pm.group(5), pm.group(6))
py_rows = [item for item in lines_of(A + "py/py-outcomes.out") if re.match(r"^[a-z0-9_]+\s+\S", item) and " | exit " in item]
hosted_rows = [item for item in lines_of(A + "py/py-outcomes.out") if item.startswith(("p1_", "p2_", "p3_", "p4_", "p5_", "               cand:"))]
values["@@PY_ROWS@@"] = "\n".join(item.rstrip() for item in py_rows)
values["@@PY_HOSTED@@"] = "\n".join(item.rstrip() for item in hosted_rows)

# ---- the counters of the executor under gdb (2.4) -------------------------------------------------------------------
EXECUTOR = ["lmx_graph_call", "lmx_graph_run", "lmx_graph_call_data", "lmx_graph_launch", "lmx_graph_launch_value",
            "lmx_graph_eval", "lmx_graph_eval_value", "lmx_graph_eval_tree", "lmx_graph_invoke"]
BUILDER = ["lm_graph_build_root", "lm_graph_build_field", "lm_graph_build_node"]
EXE = []
fixtures = sorted(name for name in os.listdir(A + "exec") if os.path.isdir(A + "exec/" + name)) if os.path.isdir(A + "exec") else []
if not fixtures:
    stop("no gdb receipts under " + A + "exec")
EXE.append(u"| Фикстура | построитель при `check`: вызовов (`build_root` / `build_field` / `build_node`) | исполнителя при `check`: всего | исполнителя при `run`: всего (`lmx_graph_call` / `lmx_graph_run` / `lmx_graph_eval`) |")
EXE.append(u"| --- | --- | --- | --- |")
for name in fixtures:
    cells = []
    for how in ("check", "run"):
        path = A + "exec/" + name + "/exec-%s.log" % how
        if "EXEC-END" not in "\n".join(lines_of(path)):
            stop("the gdb run did not end: " + path)
        calls = {}
        for fn in EXECUTOR + BUILDER:
            mm2 = re.match(r"EXEC %s calls (\d+)$" % re.escape(fn), one(path, "EXEC %s " % fn))
            if not mm2:
                stop("the shape of an EXEC line in " + path)
            calls[fn] = int(mm2.group(1))
        cells.append(calls)
    check, run = cells
    if any(check[fn] for fn in EXECUTOR) or run["lmx_graph_call"] < 1 or run["lmx_graph_run"] < 1:
        stop("the counters of %s: an entry of the executor is met in check, or run does not enter the executor" % name)
    EXE.append(u"| `%s` | %d / %d / %d | %d | %d (%d / %d / %d) |" % (
        name, check["lm_graph_build_root"], check["lm_graph_build_field"], check["lm_graph_build_node"],
        sum(check[fn] for fn in EXECUTOR), sum(run[fn] for fn in EXECUTOR),
        run["lmx_graph_call"], run["lmx_graph_run"], run["lmx_graph_eval"]))
values["@@EXEC_TEXT@@"] = "\n".join(EXE)

text = io.open(text_path, encoding="utf-8").read()
for token, value in values.items():
    text = text.replace(token, value)
left = sorted(set(re.findall(r"@@[A-Z_]+@@", text)))
if left:
    stop("tokens are left: %s" % left)
os.makedirs(os.path.dirname(out_path), exist_ok=True)
io.open(out_path, "w", encoding="utf-8", newline="\n").write(text)
print("written %s" % out_path)
for token in ("@@TOOL@@", "@@FE@@", "@@RT@@", "@@RTO@@", "@@GRAPH@@", "@@MANIFEST@@", "@@TOOLMOD@@", "@@SUITE@@", "@@EXPECT@@"):
    print("  %s %s" % (token.strip("@"), values[token]))
print("  chain %s | checks %s | graph files %s | mix marks %s | gdb fixtures %d" % (
    values["@@CHAIN_TIMES@@"], values["@@TIMES@@"], values["@@GRAPH_FILES@@"], values["@@MIX_MARKS@@"], len(fixtures)))

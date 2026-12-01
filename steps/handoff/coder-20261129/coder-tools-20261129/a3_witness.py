# Working tool of coder: the witness of the slice P0/MIX A3, every hash and every number read from the file it names.
# The generator refuses to write when a receipt is not the one expected before the run of the candidate.
#   python -I a3_witness.py REPO TEXT OUT
import hashlib
import io
import os
import re
import sys

repo, text_path, out_path = sys.argv[1:4]
B = repo + "/build2/coder-grammar-20261127/"
S = B + "stage-p0a3-03/"
T = repo + "/selfbuild/"
A = B + "p0mix-a3/a3-03/"
P = repo + "/tests/parser/"


def sha(path):
    with open(path, "rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def stop(message):
    raise SystemExit("A3-WITNESS-REFUSED: " + message)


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
    "@@TOOL@@": sha(S + "coder-p0a303-tool01/lmxtool-tool.exe"),
    "@@FE@@": sha(S + "coder-p0a303-feh01/l2trans.exe"),
    "@@RT@@": sha(S + "coder-p0a303-rt02/driver.o"),
    "@@RTO@@": sha(S + "coder-p0a303-rt02/driver-observe.o"),
    "@@GRAPH@@": sha(S + "coder-p0a303-graph02/graph_trans-prod.exe"),
    "@@MANIFEST@@": sha(T + "inputs.sha256"),
    "@@P0@@": sha(T + "src/l2src/p0_parser.lm2"),
    "@@SCAN@@": sha(T + "src/l2src/p0_scan.lm2"),
    "@@BUILD@@": sha(T + "tools/build.lm2"),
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
if values["@@RT@@"] != sha(S + "coder-p0a303-rt01/driver.o"):
    stop("the hash of rt02 differs from rt01")
for prefix, key in (("graph02: ", "@@GRAPH@@"), ("feh01: ", "@@FE@@"), ("tool: ", "@@TOOL@@")):
    if not [item for item in chain if item.startswith(prefix + values[key][:8])]:
        stop("the line " + prefix.strip() + " of the chain")
values["@@CHAIN_TIMES@@"] = "%s–%s; rt02 равен rt01 байт в байт" % (
    one(chain_path, "start ").split()[1][:5], one(chain_path, "CHAIN-DONE ").split()[1][:5])

# ---- the checks: every line as expected before the run --------------------------------------------------------
checks = lines_of(A + "checks.out")
if not [item for item in checks if item == "A3-CHECKS-DONE"]:
    stop("the checks did not end")


def check(prefix, expected):
    found = [item for item in checks if item.startswith(prefix)]
    if len(found) != 1:
        stop("%r: %d lines" % (prefix, len(found)))
    tail = found[0][len(prefix):].strip()
    if tail != expected:
        stop("%r is %r, expected %r" % (prefix, tail, expected))
    return expected


values["@@SUITE_CAND@@"] = check("parser-suite candidate:", "exit 0 | PARSER-SUITE 664 cases, 0 failed").split("| ")[1]
values["@@SUITE_BASE@@"] = check("parser-suite base:", "exit 0 | PARSER-SUITE 630 cases, 0 failed").split("| ")[1]
bounds = "exit 0 | PARSER-BOUNDS cases 507 rows 545 nested 100 empty 83 multiline 46 mix 79 failed 0"
values["@@BOUNDS_CAND@@"] = check("parser-bounds candidate:", bounds).split("| ")[1]
values["@@BOUNDS_BASE@@"] = check("parser-bounds base:", bounds).split("| ")[1]
# 611 sources of the corpus stand in the expectations before the slice (a3_counts.py), each read in three ways.
values["@@CASES@@"] = check("corpus by its cases:", "SAME 1833, DIFFERENT 0 | different lines: 0 | python exit 0").split(" | ")[0]
own_line = [item for item in checks if item.startswith("own sources and the parser corpus: ")]
docs_line = [item for item in checks if item.startswith("docs sources: ")]
if len(own_line) != 1 or len(docs_line) != 1:
    stop("the lines of the sources read whole")
own_tail = own_line[0][len("own sources and the parser corpus: "):]
docs_tail = docs_line[0][len("docs sources: "):]
shape = re.compile(r"A3-TREE files (\d+) \| SAME (\d+) \(accepted by both (\d+), refused by both (\d+)\) \| shifts of the slice (\d+)"
                   r" \| problems (\d+) \| started again (\d+) \| python exit (\d+)$")
own_m = shape.match(own_tail)
docs_m = shape.match(docs_tail)
if not own_m or not docs_m:
    stop("the shape of the lines of the sources read whole: %r %r" % (own_tail, docs_tail))
if int(own_m.group(6)) != 0 or int(own_m.group(8)) != 0 or int(own_m.group(5)) != 16:
    stop("the own sources: %r" % own_tail)
if int(docs_m.group(6)) != 0 or int(docs_m.group(8)) != 0 or int(docs_m.group(5)) > 4 or int(docs_m.group(2)) + int(docs_m.group(5)) != int(docs_m.group(1)):
    stop("the docs sources: %r" % docs_tail)
values["@@OWN_FILES@@"] = own_m.group(1)
values["@@OWN_SAME@@"] = own_m.group(2)
values["@@OWN_ACC@@"] = own_m.group(3)
values["@@OWN_REF@@"] = own_m.group(4)
values["@@OWN_SHIFTS@@"] = own_m.group(5)
values["@@OWN_AGAIN@@"] = own_m.group(7)
values["@@DOCS_FILES@@"] = docs_m.group(1)
values["@@DOCS_SAME@@"] = docs_m.group(2)
values["@@DOCS_ACC@@"] = docs_m.group(3)
values["@@DOCS_REF@@"] = docs_m.group(4)
values["@@DOCS_SHIFTS@@"] = docs_m.group(5)
values["@@DOCS_AGAIN@@"] = docs_m.group(7)
values["@@PAIRS@@"] = check("paired control:", "EQUAL to the expected output with CR folded (26 pairs, 6 alone forms)").replace(" with CR folded", "")
parts_line = [item for item in checks if item.startswith("corpus in parts: ")]
if len(parts_line) != 1 or not parts_line[0].endswith("| python exit 0"):
    stop("the line of the corpus in parts")
parts = re.findall(r"A2-CORPUS (lines|offsets|each):\s+files ok (\d+) differing (\d+) \| readings (\d+) equal (\d+)", parts_line[0])
if [item[0] for item in parts] != ["lines", "offsets", "each"] or any(int(item[2]) != 0 or item[3] != item[4] for item in parts):
    stop("the corpus in parts: %r" % parts_line[0][:300])
values["@@CORPUS_PARTS@@"] = "; ".join("%s: файлов без различий %s, с различиями 0, чтений %s, равных %s" % (
    {"lines": "по строкам", "offsets": "по смещениям", "each": "каждым разрезом отдельно"}[item[0]], item[1], item[3], item[4]) for item in parts)
values["@@PROBES@@"] = check("probes:", "probes 26 | SAME 26 | DIFFERENT 0 | python exit 0").split(" | ")[1] + ", DIFFERENT 0"
ledgers = check("ledgers:", "BOUNDSDIFF cases 598 | rows read 505 | sum of the summaries 505 (cases with rows not read 0) | rows with the label PRE_SCAN -> RETURNED 0 in 0 cases | cases with every row equal 598 | bad 0 | python exit 0")
values["@@LEDGERS@@"] = "cases %s, cases with every row equal %s, bad %s" % tuple(
    piece.split(" ")[-1] for piece in ledgers.split(" | ") if piece.startswith(("BOUNDSDIFF cases", "cases with every", "bad ")))
values["@@HOSTED@@"] = check("hosted sweep:", "201 sources with a string literal, SAME 201, DIFFERENT 0 | python exit 0").split(" | ")[0]
values["@@HOSTED_COUNT@@"] = check("hosted probe:", "5 programs translated by both frontends | A3-HOSTED-PROBE-END | python exit 0").split(" ")[0]
starts = [item for item in checks if item.endswith("A3 checks start")]
ends = [item for item in checks if item.endswith("A3 checks end")]
if len(starts) != 1 or len(ends) != 1:
    stop("the times of the checks")
values["@@TIMES@@"] = starts[0][:5] + "–" + ends[0][:5]

# ---- the paired control against its expected output ----------------------------------------------------------
if not os.path.exists(A + "pairs.out"):
    stop("missing " + A + "pairs.out")
if io.open(A + "pairs.out", encoding="utf-8", errors="replace").read() != io.open(B + "p0mix-a3/pairs-expected.out", encoding="utf-8", errors="replace").read():
    stop("the paired control differs from its expected output")

# ---- the hosted probe ------------------------------------------------------------------------------------------
probe = [item for item in lines_of(A + "hosted-probe.out") if not item.startswith("A3-HOSTED-PROBE-END")]
if not [item for item in lines_of(A + "hosted-probe.out") if item == "A3-HOSTED-PROBE-END"]:
    stop("the hosted probe did not end")
values["@@HOSTED_PROBE@@"] = "\n".join(item.rstrip() for item in probe if item.strip())

text = io.open(text_path, encoding="utf-8").read()
for token, value in values.items():
    text = text.replace(token, value)
left = sorted(set(re.findall(r"@@[A-Z_]+@@", text)))
if left:
    stop("tokens are left: %s" % left)
io.open(out_path, "w", encoding="utf-8", newline="\n").write(text)
print("written %s" % out_path)
for token in ("@@TOOL@@", "@@FE@@", "@@RT@@", "@@RTO@@", "@@GRAPH@@", "@@MANIFEST@@", "@@P0@@", "@@SCAN@@", "@@BUILD@@", "@@EXPECT@@"):
    print("  %s %s" % (token.strip("@"), values[token]))
print("  chain %s | checks %s" % (values["@@CHAIN_TIMES@@"], values["@@TIMES@@"]))
print("  own %s | docs %s" % (own_tail, docs_tail))

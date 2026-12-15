# Working tool of coder: the witness of the slice P0/MIX A2, every hash and every number read from the file it names
# (a hash or a number typed by hand may be wrong). The generator refuses to write when a receipt is not the one
# expected before the run of the candidate.
#   python -I a2_witness.py REPO TEXT OUT
import hashlib
import io
import os
import re
import subprocess
import sys

repo, text_path, out_path = sys.argv[1:4]
B = repo + "/build2/coder-grammar-20261127/"
S = B + "stage-p0a2-05/"
T = repo + "/selfbuild/"
A = B + "p0mix-a2/a2-05/"
C = B + "p0mix-a2/corpus-05/"
V = B + "p0mix-a2/visits-05/"
P = repo + "/tests/parser/"


def sha(path):
    with open(path, "rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def stop(message):
    raise SystemExit("A2-WITNESS-REFUSED: " + message)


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
    "@@TOOL@@": sha(S + "coder-p0a205-tool01/lmxtool-tool.exe"),
    "@@FE@@": sha(S + "coder-p0a205-feh01/l2trans.exe"),
    "@@RT@@": sha(S + "coder-p0a205-rt02/driver.o"),
    "@@RTO@@": sha(S + "coder-p0a205-rt02/driver-observe.o"),
    "@@GRAPH@@": sha(S + "coder-p0a205-graph02/graph_trans-prod.exe"),
    "@@MANIFEST@@": sha(T + "inputs.sha256"),
    "@@P0@@": sha(T + "src/l2src/p0_parser.lm2"),
    "@@P0OWN@@": sha(T + "src/l2src/p0_own.lm2"),
    "@@GRAPHTOOL@@": sha(T + "src/l2src/l2_graph_tool.lm2"),
    "@@BUILD@@": sha(T + "tools/build.lm2"),
    "@@SUITE@@": sha(T + "tools/suite.lm2"),
    "@@EXPECT@@": sha(P + "current/expectations.json"),
    "@@README_RU@@": sha(P + "README.ru.md"),
    "@@README_EN@@": sha(P + "README.en.md"),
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
if values["@@RT@@"] != sha(S + "coder-p0a205-rt01/driver.o"):
    stop("the hash of rt02 differs from rt01")
if not [item for item in chain if item.startswith("graph02: " + values["@@GRAPH@@"][:8])]:
    stop("the graph line of the chain")
if not [item for item in chain if item.startswith("feh01: " + values["@@FE@@"][:8])]:
    stop("the frontend line of the chain")
if not [item for item in chain if item.startswith("tool: " + values["@@TOOL@@"][:8])]:
    stop("the tool line of the chain")
values["@@CHAIN_TIMES@@"] = "%s–%s; rt02 равен rt01 байт в байт" % (
    one(chain_path, "start ").split()[1][:5], one(chain_path, "CHAIN-DONE ").split()[1][:5])

# ---- the light checks: every line as expected before the run ---------------------------------------------------
checks = lines_of(A + "checks.out")
if not [item for item in checks if item == "A2-CHECKS-DONE"]:
    stop("the checks did not end")


def check(prefix, expected):
    found = [item for item in checks if item.startswith(prefix)]
    if len(found) != 1:
        stop("%r: %d lines" % (prefix, len(found)))
    tail = found[0][len(prefix):].strip()
    if tail != expected:
        stop("%r is %r, expected %r" % (prefix, tail, expected))
    return expected


values["@@SUITE_CAND@@"] = check("parser-suite candidate:", "exit 0 | PARSER-SUITE 630 cases, 0 failed").split("| ")[1]
values["@@SUITE_BASE@@"] = check("parser-suite base:", "exit 0 | PARSER-SUITE 603 cases, 0 failed").split("| ")[1]
bounds = "exit 0 | PARSER-BOUNDS cases 507 rows 545 nested 100 empty 83 multiline 46 mix 79 failed 0"
values["@@BOUNDS_CAND@@"] = check("parser-bounds candidate:", bounds).split("| ")[1]
values["@@BOUNDS_BASE@@"] = check("parser-bounds base:", bounds).split("| ")[1]
values["@@CORPUS_WHOLE@@"] = check("corpus:", "SAME 1794, DIFFERENT 0 | different lines: 0").split(" | ")[0]
own = check("own sources:", "P0-TREE files 2036 | SAME 2036 (accepted by both 1894, refused by both 142) | DIFFERENT 0 | different lines: 0")
docs = check("docs sources:", "P0-TREE files 2702 | SAME 2702 (accepted by both 2636, refused by both 66) | DIFFERENT 0 | different lines: 0")
values["@@OWN@@"] = own.split(" | different lines")[0].replace(") | DIFFERENT", "), DIFFERENT").replace("P0-TREE files", "files").replace(" | SAME", ", SAME")
values["@@DOCS@@"] = docs.split(" | different lines")[0].replace(") | DIFFERENT", "), DIFFERENT").replace("P0-TREE files", "files").replace(" | SAME", ", SAME")
values["@@PROBES@@"] = check("probes:", "probes 26 | SAME 26 | DIFFERENT 0").split("| ")[1].strip() + ", DIFFERENT 0"
if " | " in values["@@OWN@@"] or " | " in values["@@DOCS@@"]:
    stop("a table cell holds a bar")
ledgers = check("ledgers:", "BOUNDSDIFF cases 598 | rows read 505 | sum of the summaries 505 (cases with rows not read 0) | rows with the label PRE_SCAN -> RETURNED 0 in 0 cases | cases with every row equal 598 | bad 0")
values["@@LEDGERS@@"] = "cases %s, cases with every row equal %s, bad %s" % tuple(
    piece.split(" ")[-1] for piece in ledgers.split(" | ") if piece.startswith(("BOUNDSDIFF cases", "cases with every", "bad")))
values["@@HOSTED@@"] = check("hosted sweep:", "201 sources with a string literal, SAME 201, DIFFERENT 0")
starts = [item for item in checks if item.endswith("A2 checks start")]
ends = [item for item in checks if item.endswith("A2 checks end")]
if len(starts) != 1 or len(ends) != 1:
    stop("the times of the checks")
values["@@CHECK_TIMES@@"] = starts[0][:5] + "–" + ends[0][:5]

# ---- the corpus in parts: every root without a difference -----------------------------------------------------
ROOTS = [("parser", "`tests/parser`"), ("src", "`selfbuild/src`"), ("tools", "`selfbuild/tools`"),
         ("selftests", "`selfbuild/tests`"), ("docs", "`docs`")]
rows = []
shape = re.compile(r"A2-CORPUS (\w+):\s+files ok (\d+) differing (\d+) \| readings (\d+) equal (\d+)")
for name, label in ROOTS:
    path = C + name + ".out"
    found = shape.findall("\n".join(lines_of(path)))
    if [item[0] for item in found] != ["lines", "offsets", "each"]:
        stop("%s: the lines of the corpus are %r" % (name, found))
    files = int(one(path, "A2-CORPUS files ").split(" ")[-1])
    if any(int(item[2]) != 0 for item in found):
        stop("%s: a file differs" % name)
    if sum(int(item[3]) for item in found) != sum(int(item[4]) for item in found):
        stop("%s: a reading is not equal" % name)
    rows.append("| %s | %d | %s / 0 | %s / 0 | %s / 0 | %d, равных %d |" % (
        label, files, found[0][1], found[1][1], found[2][1],
        sum(int(item[3]) for item in found), sum(int(item[4]) for item in found)))
values["@@CORPUS_ROWS@@"] = "\n".join(rows)
indent = [item for item in lines_of(C + "parser.tsv")
          if item.replace("\\", "/").endswith("/invalid_paren_bounded_level_return.lmx")]
if [item.split("\t")[0] for item in indent] not in (["lines", "offsets"], ["lines", "offsets", "each"]) \
        or any(item.split("\t")[1] != "0" or item.split("\t")[2] != item.split("\t")[3] for item in indent):
    stop("the indent file in the corpus in parts: %r" % indent)
indent_tool = subprocess.run([S + "coder-p0a205-graph02/graph_trans-prod.exe", "0", "entry", "0", "--", "p0", repo +
                              "/tests/parser/imported/01-old-worked/tests/invalid_paren_bounded_level_return.lmx"],
                             stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=B).stderr
if b"P0 parse error 5 at 2:7: unclosed parenthesized form" not in indent_tool:
    stop("the indent file read whole does not answer 5 at 2:7")


def number(value):
    """A time for the Russian text: the decimal separator is a comma, no trailing zero."""
    if value == int(value):
        return "%d" % value
    return ("%.2f" % value).rstrip("0").rstrip(".").replace(".", ",")


for name in ("src", "docs"):
    found = re.findall(r"A2-CORPUS by lines with every line start \d+ files; with 2000 line starts spread over the file (\d+) files",
                       "\n".join(lines_of(C + name + ".out")))
    if len(found) != 1:
        stop(name + ": the line of the cuts by lines is missing")
    values["@@CAPPED_" + name.upper() + "@@"] = found[0]
slow = lines_of(C + "slow/times.out")


def slow_line(name):
    found = [item for item in slow if item.startswith(name + " lines exit 0 : ")]
    if len(found) != 1 or "readings 1 equal 1" not in found[0]:
        stop("%s was not read by every line start or differs" % name)
    return int(found[0].split(" : ")[1].split(" s ")[0])


values["@@SLOW_A@@"] = str(slow_line("l2_frontend_lower"))
values["@@SLOW_B@@"] = str(slow_line("l2_frontend_emit"))
cut = "\n".join(lines_of(C + "slow/cutcost.out"))
whole = re.findall(r"^whole\s+\| exit 0 \|\s+([0-9.]+) s", cut, re.M)
times = dict(((m.group(1), int(m.group(2))), float(m.group(3)))
             for m in re.finditer(r"^(first|last)\s+(\d+) cuts \| exit 0 \|\s+([0-9.]+) s", cut, re.M))
more = re.findall(r"^\s+(\d+) cuts more: [0-9.]+ s, ([0-9.]+) ms a cut", cut, re.M)
if len(whole) != 1 or ("first", 0) not in times or ("first", 400) not in times or ("last", 400) not in times or not more:
    stop("the receipt of the cost of a cut is not complete")
if float(more[-1][1]) < 30.0:
    stop("the last cuts are cheaper than the first run said: %r" % more)
values["@@CUT_WHOLE@@"] = number(float(whole[0]))
values["@@CUT_EMPTY@@"] = number(times[("first", 0)])
values["@@CUT_N@@"] = "400"
values["@@CUT_FIRST@@"] = number(times[("first", 400)])
values["@@CUT_LAST_MS@@"] = str(int(float(more[-1][1])))

# ---- the counters under gdb -----------------------------------------------------------------------------------
counters = re.compile(r"VISITS (\S+) calls (\d+) bytes (\d+)")
parts_line = re.compile(r"PARTS parts (\d+) need-more (\d+) readings (\d+) equal (\d+) moves (\d+)")
SCAN, PREFIX, FIELDS, NESTED = ("lm_p0_layout_scan_run", "lm_p0_scan_layout_prefix",
                                "lm_p0_parse_fields_until_with_layout", "lm_p0_parse_nested")
SOURCES = [("parts_constructs", 207), ("parts_mix_pending", 17), ("parts_disabled_long", 431),
           ("invalid_paren_bounded_level_return", 38)]


def visits(name, way):
    path = "%s%s/visits-%s.log" % (V, name, way)
    text = "\n".join(lines_of(path))
    if "VISITS-END" not in text:
        stop("%s has no end" % path)
    found = dict((item[0], (int(item[1]), int(item[2]))) for item in counters.findall(text))
    if [item for item in (SCAN, PREFIX, FIELDS, NESTED) if item not in found]:
        stop("%s: a counter is missing" % path)
    parts = parts_line.search(text)
    if way != "whole" and (parts is None or parts.group(3) != parts.group(4)):
        stop("%s: the reading in parts is not equal" % path)
    return found, parts


def pair(value, base):
    return "%d [%d], %d [%d]" % (value[0], value[0] - base[0], value[1], value[1] - base[1])


def parts_word(count):
    """The Russian form after a number: 4 части, 5 частей, 431 часть."""
    if count % 100 in (11, 12, 13, 14):
        return "частей"
    return {1: "часть", 2: "части", 3: "части", 4: "части"}.get(count % 10, "частей")


rows = []
ratios = {}
for name, size in SOURCES:
    ratios[name] = None
    label = "`%s.lmx` (%d байт)" % (name, size)
    whole, _ = visits(name, "whole")
    rows.append("| %s | целиком | %d, %d | %d, %d | %d | %d |" % (
        label, whole[SCAN][0], whole[SCAN][1], whole[PREFIX][0], whole[PREFIX][1], whole[FIELDS][0], whole[NESTED][0]))
    for way, word in (("lines", "построчно частями"), ("bytes", "побайтно частями")):
        both, parts = visits(name, way)
        rows.append("|  | %s (%d %s) | %s | %s | %d [%d] | %d [%d] |" % (
            word, int(parts.group(1)), parts_word(int(parts.group(1))), pair(both[SCAN], whole[SCAN]), pair(both[PREFIX], whole[PREFIX]),
            both[FIELDS][0], both[FIELDS][0] - whole[FIELDS][0], both[NESTED][0], both[NESTED][0] - whole[NESTED][0]))
        if both[SCAN][1] - whole[SCAN][1] != whole[SCAN][1]:
            stop("%s %s: the scan of the layout measured %d bytes in parts, the whole reading %d" % (
                name, way, both[SCAN][1] - whole[SCAN][1], whole[SCAN][1]))
        for function in (FIELDS, NESTED):
            if both[function][0] != 2 * whole[function][0]:
                stop("%s %s: %s is called %d times, the whole reading %d" % (name, way, function, both[function][0], whole[function][0]))
        moved = both[PREFIX][1] - whole[PREFIX][1]
        if way == "lines":
            if moved != whole[PREFIX][1]:
                stop("%s lines: the prefix of the indent measured %d bytes in parts, the whole reading %d" % (name, moved, whole[PREFIX][1]))
        else:
            if int(parts.group(1)) != size:
                stop("%s bytes: %s parts, the file has %d bytes" % (name, parts.group(1), size))
            ratios[name] = moved / float(whole[PREFIX][1])
three = [ratios[name] for name in ("parts_mix_pending", "parts_disabled_long", "invalid_paren_bounded_level_return")]
if min(three) < 3.499 or max(three) > 3.501:
    stop("the files of lines of indent 4 do not show w(w+1)/2 + w = 14 visits for 4: %r" % three)
if ratios["parts_constructs"] is None or ratios["parts_constructs"] >= 3.499:
    stop("parts_constructs byte by byte: %r" % ratios["parts_constructs"])


def ratio(value):
    return ("%.1f" % value).replace(".", ",")


values["@@PREFIX_RATIO@@"] = ratio(three[0])
values["@@PREFIX_RATIO_CONSTRUCTS@@"] = ratio(ratios["parts_constructs"])
values["@@VISITS_ROWS@@"] = "\n".join(rows)

# ---- the state at the returned boundary -------------------------------------------------------------------------
states = [item for item in lines_of(V + "state/tokens-offsets.log") if item.startswith("STATE ")]
text = "\n".join(lines_of(V + "state/tokens-offsets.log"))
need_more = parts_line.search(text)
if need_more is None or len(states) != 2 * int(need_more.group(2)):
    stop("the states are %d, the answers 3 are %s" % (len(states), need_more.group(2) if need_more else "?"))
for k in range(0, len(states), 2):
    if states[k] != states[k + 1]:
        stop("the repeated continue changed the state: %s" % states[k])
quoted = [item for item in states if " token 3 " in item]
python = [item for item in states if " token 1 " in item]
if not quoted or not python:
    stop("the states inside the tokens are missing")
values["@@STATE_A@@"] = quoted[0]
values["@@STATE_B@@"] = python[0]

text = io.open(text_path, encoding="utf-8").read()
for token, value in values.items():
    text = text.replace(token, value)
left = sorted(set(re.findall(r"@@[A-Z_]+@@", text)))
if left:
    stop("tokens are left: %s" % left)
io.open(out_path, "w", encoding="utf-8", newline="\n").write(text)
print("written %s" % out_path)
for token in ("@@TOOL@@", "@@FE@@", "@@RT@@", "@@RTO@@", "@@GRAPH@@", "@@MANIFEST@@"):
    print("  %s %s" % (token.strip("@"), values[token]))
print("  chain %s | checks %s" % (values["@@CHAIN_TIMES@@"], values["@@CHECK_TIMES@@"]))
print("\n".join(rows))
print("  indent byte by byte: %s times" % values["@@PREFIX_RATIO@@"])

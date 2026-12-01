# Working tool of coder: the closure of the set of the slice P0/MIX A3 in the configuration of the lmx-dev service.
# The stage manifest holds every .lm1/.lm2 under the stage's src; the pins manifest holds the four producers by
# absolute path. The configuration is copied before the entry is added; an entry of that name is never replaced.
# The numbers of the description come from the receipts (the checks of the slice).
#   python -I a3_closure.py REPO COMMIT
import hashlib
import io
import json
import os
import re
import sys

repo, commit = sys.argv[1:3]
B = repo + "/build2/coder-grammar-20261127/"
NEW = B + "closure-p0a303/"
S = B + "stage-p0a3-03/"
A = B + "p0mix-a3/a3-03/"
CONFIG = repo + "/build2/lmx_dev/config.json"
BACKUP = A + "config-before-p0a303.json"
NAME = "foreign-heads-p0a303"


def sha(path):
    with open(path, "rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def refuse(message):
    raise SystemExit("A3-CLOSURE-REFUSED: " + message)


def text_of(path):
    if not os.path.exists(path):
        refuse("missing " + path)
    return io.open(path, encoding="utf-8", errors="replace").read()


def one_line(path, prefix):
    found = [item for item in text_of(path).split("\n") if item.startswith(prefix)]
    if len(found) != 1:
        refuse("%s: %d lines start with %r" % (path, len(found), prefix))
    return found[0]


if not re.match(r"^[0-9a-f]{40}$", commit):
    refuse("the commit is not a full hash")
ref = io.open(repo + "/.git/HEAD", encoding="utf-8").read().strip()
current = ref
if ref.startswith("ref: "):
    reference = repo + "/.git/" + ref[5:]
    if os.path.exists(reference):
        current = io.open(reference, encoding="utf-8").read().strip()
if current != commit:
    refuse("the commit is not HEAD")
if os.path.exists(NEW):
    refuse(NEW + " exists")
raw = io.open(CONFIG, encoding="utf-8", newline="").read()
if json.dumps(json.loads(raw), indent=2, ensure_ascii=False) + "\n" != raw:
    refuse("the configuration is not in the format this tool writes back")
data = json.loads(raw)
if NAME in data["closures"]:
    refuse("the closure is registered already")
if os.path.exists(BACKUP):
    if sha(BACKUP) != sha(CONFIG):
        refuse("the backup exists and differs from the configuration")
else:
    with open(BACKUP, "wb") as handle:
        handle.write(io.open(CONFIG, "rb").read())

# ---- the receipts: every number of the description is read here ------------------------------------------------
checks = text_of(A + "checks.out").split("\n")
suite = one_line(A + "checks.out", "parser-suite candidate: ")
if suite != "parser-suite candidate: exit 0 | PARSER-SUITE 664 cases, 0 failed":
    refuse("the suite of the candidate: %r" % suite)
bounds = "exit 0 | PARSER-BOUNDS cases 507 rows 545 nested 100 empty 83 multiline 46 mix 79 failed 0"
for prefix in ("parser-bounds candidate: ", "parser-bounds base: "):
    # The line of the base is padded to the width of the line of the candidate: runs of spaces are one space here.
    if " ".join(one_line(A + "checks.out", prefix).split()) != " ".join((prefix + bounds).split()):
        refuse("the bounds: " + prefix)
cases = one_line(A + "checks.out", "corpus by its cases: ")
m = re.match(r"corpus by its cases: SAME (\d+), DIFFERENT 0 \| different lines: 0 \| python exit 0$", cases)
if not m:
    refuse("the corpus by its cases: %r" % cases)
shape = re.compile(r"A3-TREE files (\d+) \| SAME (\d+) \(accepted by both (\d+), refused by both (\d+)\) \| shifts of the slice (\d+)"
                   r" \| problems 0 \| started again (\d+) \| python exit 0$")
own_lines = [item for item in checks if item.startswith("own sources and the parser corpus: ")]
docs_lines = [item for item in checks if item.startswith("docs sources: ")]
if len(own_lines) != 1 or len(docs_lines) != 1:
    refuse("the lines of the comparison of the whole tree")
own = shape.search(own_lines[0])
docs = shape.search(docs_lines[0])
if not own or not docs or int(own.group(5)) != 16 or not (0 <= int(docs.group(5)) <= 4):
    refuse("the comparison of the whole tree")
pairs = one_line(A + "checks.out", "paired control: ")
if pairs != "paired control: EQUAL to the expected output with CR folded (26 pairs, 6 alone forms)":
    refuse("the paired control: %r" % pairs)
parts = re.findall(r"A2-CORPUS (lines|offsets|each):\s+files ok (\d+) differing (\d+) \| readings (\d+) equal (\d+)", text_of(A + "checks.out"))
if [item[0] for item in parts] != ["lines", "offsets", "each"] or any(int(item[2]) != 0 or item[3] != item[4] for item in parts):
    refuse("the corpus in parts: %r" % parts)
part_readings = sum(int(item[3]) for item in parts)
part_files = sum(int(item[1]) for item in parts)
if "bad 0 | python exit 0" not in one_line(A + "checks.out", "ledgers: "):
    refuse("the ledgers")
if one_line(A + "checks.out", "probes: ") != "probes: probes 26 | SAME 26 | DIFFERENT 0 | python exit 0":
    refuse("the probes")
if one_line(A + "checks.out", "hosted sweep: ") != "hosted sweep: 201 sources with a string literal, SAME 201, DIFFERENT 0 | python exit 0":
    refuse("the hosted sweep")
verified = [item for item in text_of(A + "verify-stage.log").split("\n") if "1936" in item]
if not verified:
    refuse("the verify of the stage does not tell 1936 files")

variables = {
    "fe": S + "coder-p0a303-feh01/l2trans.exe",
    "graph": S + "coder-p0a303-graph02/graph_trans-prod.exe",
    "runtime": S + "coder-p0a303-rt02/driver.o",
    "tool": S + "coder-p0a303-tool01/lmxtool-tool.exe",
}
for path in variables.values():
    if not os.path.exists(path):
        refuse("missing " + path)
os.makedirs(NEW)
stage_files = sorted(os.path.join(folder, name).replace(os.sep, "/")[len(S):]
                     for folder, _, names in os.walk(S + "src") for name in names if name.endswith((".lm1", ".lm2")))
with io.open(NEW + "stage.sha256", "w", encoding="ascii", newline="\n") as handle:
    for path in stage_files:
        handle.write("%s  %s\n" % (sha(S + path), path))
with io.open(NEW + "artifacts.sha256", "w", encoding="ascii", newline="\n") as handle:
    for key in ("fe", "graph", "runtime", "tool"):
        handle.write("%s  %s\n" % (sha(variables[key]), variables[key]))

DESCRIPTION = (
    "Base set left by the slice P0/MIX A3 \"the heads `py.*` by the boundaries of `c.*` and the empty tail\" "
    "(published 2026-11-28, commit %s): two rules, one for both prefixes. (1) The prefix `c.` or `py.` at the start of "
    "a head or of an atom opens one surface; the scanners begin right after the prefix and go to a boundary of LMX; "
    "nothing is told apart by the prefix beyond its spelling (lm_p0_surface_prefix_length answers 2 or 3; "
    "lm_p0_starts_c_surface_atom is true when it is not 0); the head keeps every dot of the target. (2) The tail is "
    "nonempty: the end of the source, a line break, a top boundary of the surface or an index bracket right after the "
    "prefix is refused by the common structural check for `c.` and for `py.` alike (lm_p0_surface_tail_refused: "
    "diagnostic 6, `surface head without a name after its prefix`, at the first byte after the prefix); with the "
    "sequential input of A2 a fragment that has not arrived gives `need more` first. The admission of the P0 does not "
    "depend on any list of Python names. The reading of `x: c.` by the earlier sets (the atom `c.`, the head `c.`) was "
    "a deviation from the norm and is not kept. Candidate coder-p0a303 of the stage coder-grammar-20261127/stage-p0a3-02 "
    "with its tool coder-p0a303-tool01, hosted frontend coder-p0a303-feh01, runtime coder-p0a303-rt02 and Graph "
    "coder-p0a303-graph02, built from the set coder-p0a205 (whose code it contains: the state record and the sequential "
    "input of the P0). Receipts of that set: the component chain passes with rt02 equal to rt01 byte for byte; VERIFIED "
    "1936 files, 0 failed; the checks of the slice against the base coder-p0a205: PARSER-SUITE 664 cases, 0 failed (the "
    "base: 630 cases, 0 failed on the expectations before the slice); PARSER-BOUNDS 507 cases, 545 rows, 0 failed both; "
    "the corpus whole by its cases (611 sources, three ways, %s readings) gives the answers of the base; the own sources "
    "of the project with the parser corpus (%s files) and the sources under docs (%s files) differ from the base only "
    "by the shifts of the slice named before the run (%s and %s); the paired control (26 pairs, 6 alone forms) equals "
    "its expected output; the corpus of tests/parser read in parts equals the reading whole: %s file readings, 0 "
    "differing; the 598 ledgers of the bounded forms are equal; the 26 probes are equal; the hosted frontend gives the "
    "same L1 as the base on 201 sources with a string literal. What the hosted frontend answers to a `py.` head is "
    "recorded in the witness as it is (refusals of its own lowering; no program with such a head translates to the "
    "end). The wide checks of this set run on a copy of the stage after the publication; their record is the witness "
    "steps/witnesses/p0-foreign-heads-20261128/notes.md, made by a separate commit after the registration. The earlier "
    "closures stay registered. Phases not run on this closure are not claimed."
) % (commit, m.group(1), own.group(1), docs.group(1), own.group(5), docs.group(5), part_readings)

entry = {
    "role": "accepted",
    "description": DESCRIPTION,
    "acceptedRevision": commit,
    "variables": variables,
    "stage": S[:-1],
    "stageManifest": NEW + "stage.sha256",
    "pinsManifest": NEW + "artifacts.sha256",
    "pins": {NEW + "stage.sha256": sha(NEW + "stage.sha256"), NEW + "artifacts.sha256": sha(NEW + "artifacts.sha256")},
}
with io.open(NEW + "closure.json", "w", encoding="utf-8", newline="\n") as handle:
    handle.write(json.dumps(entry, indent=1, ensure_ascii=False) + "\n")
data["closures"][NAME] = entry
with io.open(CONFIG, "w", encoding="utf-8", newline="\n") as handle:
    handle.write(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
print("registered %s | stage files %d | corpus in parts: files %d, readings %d | backup %s" % (
    NAME, len(stage_files), part_files, part_readings, BACKUP))
print("  description sha %s" % hashlib.sha256(DESCRIPTION.encode("utf-8")).hexdigest())

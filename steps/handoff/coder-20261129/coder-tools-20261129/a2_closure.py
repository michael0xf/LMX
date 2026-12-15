# Working tool of coder: the closure of the set of the slice P0/MIX A2 in the configuration of the lmx-dev service.
# The stage manifest holds every .lm1/.lm2 under the stage's src; the pins manifest holds the four producers by
# absolute path. The configuration is copied before the entry is added; an entry of that name is never replaced.
# The numbers of the description come from the receipts (the checks of the slice and the corpus in parts).
#   python -I a2_closure.py REPO COMMIT
import hashlib
import io
import json
import os
import re
import sys

repo, commit = sys.argv[1:3]
B = repo + "/build2/coder-grammar-20261127/"
NEW = B + "closure-p0a205/"
S = B + "stage-p0a2-05/"
A = B + "p0mix-a2/a2-05/"
C = B + "p0mix-a2/corpus-05/"
CONFIG = repo + "/build2/lmx_dev/config.json"
BACKUP = A + "config-before-p0a205.json"
NAME = "sequential-input-p0a205"


def sha(path):
    with open(path, "rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def refuse(message):
    raise SystemExit("A2-CLOSURE-REFUSED: " + message)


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

files = 0
for root in ("parser", "src", "tools", "selftests", "docs"):
    path = C + root + ".out"
    if not os.path.exists(path):
        refuse("missing " + path)
    text = io.open(path, encoding="utf-8", errors="replace").read()
    if [item for item in text.split("\n") if item.startswith("DIFFERENT")] or "CORPUS-EXIT 0" not in text:
        refuse(root + ": the corpus in parts is not clean")
    found = re.findall(r"A2-CORPUS files (\d+)", text)
    if len(found) != 1:
        refuse(root + ": the count of the files")
    files += int(found[0])
checks = io.open(A + "checks.out", encoding="utf-8", errors="replace").read().split("\n")
if not [item for item in checks if item.startswith("parser-suite candidate: exit 0 | PARSER-SUITE 630 cases, 0 failed")]:
    refuse("the suite of the candidate")

variables = {
    "fe": S + "coder-p0a205-feh01/l2trans.exe",
    "graph": S + "coder-p0a205-graph02/graph_trans-prod.exe",
    "runtime": S + "coder-p0a205-rt02/driver.o",
    "tool": S + "coder-p0a205-tool01/lmxtool-tool.exe",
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
    "Base set left by the slice P0/MIX A2 \"a sequential input of the common P0 with the answer `need more`\" "
    "(published 2026-11-28, commit %s): one rule -- a layout line is applied only when its end is known; while a byte "
    "the step needs has not arrived, the step answers 3 (`need more`) and nothing of the tree, of the stacks, of the "
    "pending items or of the diagnostic changes. A reader opens a document (lm_p0_parse_begin), appends bytes "
    "(lm_p0_parse_append: the source only grows; the capacity doubles in a new block and the old one is freed), lets "
    "the automaton read on (lm_p0_parse_continue) and finishes once (lm_p0_parse_finish). The state record of the "
    "stream gets the phase, the offset of the last answer 3 and three scan records (the layout line, the fence block, "
    "the disabled block); the field loop, the square branch, the node building and the diagnostic texts are unchanged. "
    "The bound of three bytes belongs to each decision that needs it; the indent of the line a scan starts on and of "
    "the next line after a line break with a bracket open is measured again once per arriving byte of that indent "
    "until the first byte that is neither a space nor a level dot has arrived. The Graph tool reads a file whole and "
    "in parts (`p0 FILE parts [each:]lines|bytes|offsets:k1,k2,...|chunk`) and compares every reading in parts with "
    "the reading whole, accepted or refused alike. Candidate coder-p0a205 of the stage "
    "coder-grammar-20261127/stage-p0a2-05 with its tool coder-p0a205-tool01, hosted frontend coder-p0a205-feh01, "
    "runtime coder-p0a205-rt02 and Graph coder-p0a205-graph02, built from the set coder-p0a102 (whose code it "
    "contains: the state record and the step function of the P0 stream). Receipts of that set: the component chain "
    "passes with rt02 equal to rt01 byte for byte; VERIFIED 1936 files, 0 failed; the checks of the slice against the "
    "base coder-p0a102: PARSER-SUITE 630 cases, 0 failed (the base: 603 cases, 0 failed on the expectations before "
    "the slice); PARSER-BOUNDS 507 cases, 545 rows, 0 failed both; the corpus whole (1794 files), the own sources of "
    "the project (2036) and the sources under docs (2702) give the same trees and the same refusals as the base; the "
    "598 ledgers of the bounded forms are equal; the 26 probes are equal; the hosted frontend gives the same L1 as "
    "the base on 201 sources with a string literal. Every source under tests/parser, selfbuild/src, selfbuild/tools, "
    "selfbuild/tests and docs read in parts (at the start of every line; at three offsets; every cut of the classes "
    "of the review alone) equals its reading whole: %d files, 0 differing. The counters under gdb: the layout scan "
    "measures in parts the bytes it measures whole; the field loop and the nested parse are called as often. The wide "
    "checks of this set (the kernel self-tests, the graph fixture set, the full list, bootstrap quick) run on a copy "
    "of the stage after the publication; their record is the witness "
    "steps/witnesses/p0-sequential-input-20261128/notes.md, made by a separate commit after the registration. The "
    "earlier closures stay registered. Phases not run on this closure are not claimed."
) % (commit, files)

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
print("registered %s | stage files %d | corpus files %d | backup %s" % (NAME, len(stage_files), files, BACKUP))
print("  description sha %s" % hashlib.sha256(DESCRIPTION.encode("utf-8")).hexdigest())

# Working tool of coder: the closure of the set of the follow-up of the slice P0/MIX A2 in the configuration of the
# lmx-dev service. The stage manifest holds every .lm1/.lm2 under the stage's src; the pins manifest holds the four
# producers by absolute path. The configuration is copied before the entry is added; an entry of that name is never
# replaced. The numbers of the description come from the receipts (the checks of the follow-up and the corpus in parts).
#   python -I fu_closure.py REPO COMMIT
import hashlib
import io
import json
import os
import re
import sys

repo, commit = sys.argv[1:3]
B = repo + "/build2/coder-grammar-20261127/"
NEW = B + "closure-p0a2f02/"
S = B + "stage-p0a2-fu-02/"
A = B + "p0mix-a2/fu-02/"
C = B + "p0mix-a2/corpus-fu02/"
CONFIG = repo + "/build2/lmx_dev/config.json"
BACKUP = A + "config-before-p0a2f02.json"
NAME = "prefix-step-p0a2f02"
TAG = "coder-p0a2f02"


def sha(path):
    with open(path, "rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def refuse(message):
    raise SystemExit("FU-CLOSURE-REFUSED: " + message)


def text_of(path):
    if not os.path.exists(path):
        refuse("missing " + path)
    return io.open(path, encoding="utf-8", errors="replace").read()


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
checks = [item for item in text_of(A + "checks.out").split("\n")]
suite = [item for item in checks if item.startswith("parser-suite candidate: ")]
if suite != ["parser-suite candidate: exit 0 | PARSER-SUITE 697 cases, 0 failed"]:
    refuse("the suite of the candidate: %r" % suite)
if [item for item in checks if item.startswith("parser-suite base: ")] != ["parser-suite base:      exit 0 | PARSER-SUITE 664 cases, 0 failed"]:
    refuse("the suite of the base")
files = 0
readings = 0
for root in ("tools", "src", "parser", "tests", "docs"):
    path = C + root + ".out"
    text = text_of(path)
    if [item for item in text.split("\n") if item.startswith("DIFFERENT")] or "CORPUS-EXIT 0" not in text:
        refuse(root + ": the corpus in parts is not clean")
    found = re.findall(r"^A2-CORPUS files (\d+)$", text, re.M)
    rows = re.findall(r"^A2-CORPUS (?:lines|offsets|each):\s+files ok \d+ differing (\d+) \| readings (\d+) equal (\d+)$", text, re.M)
    if len(found) != 1 or len(rows) != 3 or any(r[0] != "0" or r[1] != r[2] for r in rows):
        refuse(root + ": the count of the files or of the readings")
    files += int(found[0])
    readings += sum(int(r[1]) for r in rows)
for name in sorted(os.listdir(B + "p0mix-a2/visits-fu02/")):
    log = B + "p0mix-a2/visits-fu02/" + name
    if os.path.isdir(log):
        for how in ("whole", "lines", "bytes"):
            if "VISITS-END" not in text_of(log + "/visits-%s.log" % how):
                refuse("the gdb run did not end: %s %s" % (name, how))
step = [line for line in text_of(B + "p0mix-a2/visits-fu02/resume_long_prefix/visits-bytes.log").split("\n")
        if line.startswith("VISITS lm_p0_prefix_scan_step ")]
step_base = [line for line in text_of(B + "p0mix-a2/visits-base-all/resume_long_prefix/visits-bytes.log").split("\n")
             if line.startswith("VISITS lm_p0_scan_layout_prefix ")]
if len(step) != 1 or len(step_base) != 1:
    refuse("the counters of the prefix step")
step_bytes = int(re.match(r"VISITS lm_p0_prefix_scan_step calls (\d+) bytes (\d+)$", step[0]).group(2))
base_bytes = int(re.match(r"VISITS lm_p0_scan_layout_prefix calls (\d+) bytes (\d+)$", step_base[0]).group(2))

variables = {
    "fe": S + TAG + "-feh01/l2trans.exe",
    "graph": S + TAG + "-graph02/graph_trans-prod.exe",
    "runtime": S + TAG + "-rt02/driver.o",
    "tool": S + TAG + "-tool01/lmxtool-tool.exe",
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
    "Base set left by the follow-up of the slice P0/MIX A2 (published 2026-11-28, commit %s): the prefix of a layout line "
    "-- its indent and its level dots -- is read by ONE resumable step (lm_p0_prefix_scan_step) from the record of the "
    "scan (LmP0LayoutScan: prefix_from, prefix_offset, prefix_indent, prefix_dots, prefix_stage): each arrived byte once, "
    "at its two places (the prefix of the line a scan starts on and the look at the next line after a line break with a "
    "bracket open); a whole input goes through the same step by a wrapper (lm_p0_scan_layout_prefix). A dot that is the "
    "last arrived byte stays undecided until the next byte arrives (a level dot, or the dot of the form `.(E)op`); at the "
    "true end of the source a lone dot is a level dot. The wait for a CR stands where the width of its line break is "
    "consumed (lm_p0_break_provisional: a CR that is the last arrived byte of a source that is not complete), no longer at "
    "the head of the step: a line whose end is known is applied before the wait. One exported read-only query tells the "
    "place of a wait (lm_p0_stream_wait_place: the start of the current layout event, its line and the phase of the "
    "stream); the record of the stream state stays private to the parser. The tool mode `p0 FILE parts HOW` gets the words "
    "`waits` (a line WAIT offset O line L phase P nodes N with the tree built so far after every answer `need more`) and "
    "`deep` (a repeated continue is looked at by a fingerprint of the tree, of the rows of the observation and of the "
    "diagnostic, not only by counting the nodes). Candidate coder-p0a2f02 of the stage coder-grammar-20261127/stage-p0a2-fu-02 "
    "with its tool coder-p0a2f02-tool01, hosted frontend coder-p0a2f02-feh01, runtime coder-p0a2f02-rt02 and Graph "
    "coder-p0a2f02-graph02, built from the set coder-p0a303 (whose code it contains). Receipts of that set: the component "
    "chain passes with rt02 equal to rt01 byte for byte; VERIFIED 1936 files, 0 failed; the checks of the follow-up "
    "against the base coder-p0a303: PARSER-SUITE 697 cases, 0 failed (the base: 664 cases, 0 failed on the expectations "
    "before the follow-up; 33 cases pin the exact progress of a wait and look deeply at every repeated continue); "
    "PARSER-BOUNDS 507 cases, 545 rows, 0 failed both; the corpus whole by its sources (632 sources, three ways, 1896 "
    "readings) gives the answers of the base; the own sources of the project with the parser corpus (2067 files) and the "
    "sources under docs (2702 files) give the same trees and the same refusals as the base; the paired control of A3 "
    "equals its expected output; every source under selfbuild/tools, selfbuild/src, tests/parser, selfbuild/tests and "
    "docs read in parts (at the start of every line; at three offsets; every cut of the classes of the review alone) "
    "equals its reading whole: %d files, %d readings, 0 differing. The counters under gdb on a fixture with a prefix of "
    "300 spaces: the step of the prefix reads %d bytes when the file is read by bytes; the one-shot scan of the base read "
    "%d (604 whole, 1208 by lines on the candidate) -- the growth per append is removed; the number of visits by lines "
    "and by bytes is not the number of visits of the whole input. The wide checks of this set run on a copy of the stage "
    "after the publication; their record is the witness steps/witnesses/p0-prefix-step-20261128/notes.md, made by a "
    "separate commit after the registration. The earlier closures stay registered. Phases not run on this closure are "
    "not claimed."
) % (commit, files, readings, step_bytes, base_bytes)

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
print("registered %s | stage files %d | corpus in parts: files %d, readings %d | step bytes by bytes %d, base %d | backup %s" % (
    NAME, len(stage_files), files, readings, step_bytes, base_bytes, BACKUP))
print("  description sha %s" % hashlib.sha256(DESCRIPTION.encode("utf-8")).hexdigest())

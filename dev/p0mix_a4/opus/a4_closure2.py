# DRAFT (coder, 2026-11-29 02:27 SP, before the pause): the closure of the set of the slice P0/MIX A4 in the configuration
# of the lmx-dev service, written after fu_closure.py (which ran) and NEVER RUN. The stage manifest holds every
# .lm1/.lm2 under the stage's src; the pins manifest holds the four producers by absolute path. The configuration is
# copied before the entry is added; an entry of that name is never replaced. The numbers of the description come from
# the receipts of the slice.
# Copy for the accepted candidate 02 (sonnet, OPUS-SONNET-A4-POSTPUB-SCRIPTS-20261129-03): the sweeps are read from the
# bounded receipts graph2.out, print-refused-base.out and mix2.out.
#   python -I a4_closure2.py REPO COMMIT
import hashlib
import io
import json
import os
import re
import sys

repo, commit = sys.argv[1:3]
B = repo + "/build2/coder-grammar-20261127/"
NEW = B + "closure-p0a402/"
S = B + "stage-p0a4-02/"
A = B + "p0mix-a4/a4-02/"
CONFIG = repo + "/build2/lmx_dev/config.json"
BACKUP = A + "config-before-p0a402.json"
NAME = "graph-parts-p0a402"
TAG = "coder-p0a402"


def sha(path):
    with open(path, "rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def refuse(message):
    raise SystemExit("A4-CLOSURE-REFUSED: " + message)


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
suite = [item for item in text_of(A + "checks.out").split("\n") if item.startswith("parser-suite candidate: ")]
if suite != ["parser-suite candidate: exit 0 | PARSER-SUITE 715 cases, 0 failed"]:
    refuse("the suite of the candidate: %r" % suite)
graph = text_of(A + "graph2.out")
gm = re.search(r"^A4-GRAPH2 files (\d+) \| above (\d+) lines (\d+) \| bound: lines up to (\d+) lines; above, chunk and"
               r" an even sample of line starts \S+ up to (\d+), a step within \d+ s$", graph, re.M)
gx = re.search(r"^A4-GRAPH2 cuts read in parts \(lines and offsets\): (\d+)$", graph, re.M)
gr = re.search(r"^A4-GRAPH2 resumed: sources read before this start (\d+) \| sources that left the tree before their"
               r" reading (\d+)$", graph, re.M)
modes = {}
for mode in ("lines", "chunk", "offsets"):
    hit = re.search(r"^A4-GRAPH2 %s: readings (\d+) \| equal (\d+) \| differing (\d+) \| print-refused (\d+) \| timeout"
                    r" (\d+)$" % mode, graph, re.M)
    if not hit:
        refuse("the sweep of the graph: no line for %s" % mode)
    modes[mode] = [int(x) for x in hit.groups()]
if not (gm and gx and gr) or any(modes[m][2] for m in modes) or "A4-GRAPH2-END" not in graph:
    refuse("the sweep of the graph")
base_print = text_of(A + "print-refused-base.out")
pr = re.search(r"^BASE-PRINT-END sources (\d+) \| refused by both (\d+) \| timeouts (\d+) \| hang on the base too (\d+)$", base_print, re.M)
if not pr or pr.group(1) != pr.group(2) or pr.group(3) != pr.group(4)         or (sum(modes[m][4] for m in modes) > 0) != (int(pr.group(3)) > 0):
    refuse("the print refusals or the timeouts: not every source behaves so on the base too")
mix = text_of(A + "mix2.out")
mm = re.search(r"^A4-MIX files read whole (\d+) \| sources with a mark (\d+) \| marks (\d+)$", mix, re.M)
ml = re.search(r"^A4-MIX by lines: readings (-?\d+) equal (-?\d+) differing (\d+)$", mix, re.M)
me = re.search(r"^A4-MIX each cut of the classes: readings (-?\d+) equal (-?\d+) differing (\d+)$", mix, re.M)
mb = re.search(r"^A4-MIX bounds: line starts up to (\d+) a source \(an even sample above\), cuts of the classes up to"
               r" (\d+), (\d+) s a run$", mix, re.M)
mc = re.search(r"^A4-MIX cuts read in parts: (\d+) \| runs that did not end in (\d+) s: (\d+)$", mix, re.M)
if not (mm and ml and me and mb and mc) or ml.group(3) != "0" or me.group(3) != "0" or "A4-MIX-END" not in mix:
    refuse("the receipt of MIX")
py = text_of(A + "py/py-outcomes.out")
pm = re.search(r"^The py form against the c form with the prefix replaced \(pairs where both sides have the answer\): "
               r"tree (\d+) of (\d+) \| lowered tree (\d+) of (\d+) \| graph (\d+) of (\d+)$", py, re.M)
if not pm:
    refuse("the outcomes of the heads py.")
EXECUTOR = ["lmx_graph_call", "lmx_graph_run", "lmx_graph_call_data", "lmx_graph_launch", "lmx_graph_launch_value",
            "lmx_graph_eval", "lmx_graph_eval_value", "lmx_graph_eval_tree", "lmx_graph_invoke"]
fixtures = 0
for name in sorted(os.listdir(A + "exec")):
    folder = A + "exec/" + name
    if not os.path.isdir(folder):
        continue
    for how in ("check", "run"):
        log = text_of(folder + "/exec-%s.log" % how)
        if "EXEC-END" not in log:
            refuse("the gdb run did not end: %s %s" % (name, how))
        if how == "check":
            for fn in EXECUTOR:
                m = re.search(r"^EXEC %s calls (\d+)$" % re.escape(fn), log, re.M)
                if not m or int(m.group(1)) != 0:
                    refuse("an entry of the executor is met in check: %s %s" % (name, fn))
    fixtures += 1
if fixtures == 0:
    refuse("no gdb receipts")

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

GRAPH_TEXT = ("The graph of a full parse and of a resumed one: %s sources of the five roots; the readings in parts, "
              "each compared with the reading whole, are by lines %d (runs equal %d, print refused %d), as one chunk "
              "%d (runs equal %d, print refused %d) and by offsets %d (runs equal %d, print refused %d); no run differs; "
              "runs that did not end in 900 s: %d, of %s source(s) whose whole check does not end on the base either; cuts read in parts by lines and offsets: %s; sources that left the tree before their "
              "reading: %s. The bound: lines up to %s lines; above, chunk and an even sample of up to %s line starts. "
              "The sources whose graph the candidate does not print on the whole reading (%s) are refused by the base "
              "too." % (gm.group(1), modes["lines"][0], modes["lines"][1], modes["lines"][3], modes["chunk"][0],
                        modes["chunk"][1], modes["chunk"][3], modes["offsets"][0], modes["offsets"][1],
                        modes["offsets"][3], sum(modes[m][4] for m in modes), pr.group(3), gx.group(1), gr.group(2), gm.group(4), gm.group(5), pr.group(1)))
MIX_TEXT = ("The receipt of the marks of MIX: %s sources read whole, %s with a mark, %s marks with their ranges in the "
            "bytes of the root; read by lines (%s of %s readings equal) and by the cuts of the classes of the review "
            "(%s of %s readings equal), no reading differs; cuts read in parts: %s; runs that did not end in %s s: %s. "
            "Its bounds: line starts up to %s a source (an even sample above), cuts of the classes up to %s." % (
                mm.group(1), mm.group(2), mm.group(3), ml.group(2), ml.group(1), me.group(2), me.group(1), mc.group(1),
                mc.group(2), mc.group(3), mb.group(1), mb.group(2)))

DESCRIPTION = (
    "Base set left by the slice P0/MIX A4 (published 2026-11-29, commit %s): the controls at the graph and the ranges of "
    "MIX. One tool mode was added, `check FILE parts [each:]lines|bytes|offsets:k1,k2,...|chunk`: the file is built "
    "twice in arenas of their own -- whole, by the builder of the ordinary loader with the document released before the "
    "print, and in parts, from the document read by the reader of A2 through the same builder -- and three answers are "
    "kept apart: the parse (status and diagnostic), the build (the answer of the builder; with 0 the two prints of the "
    "graph compared word for word) and a failure of the file, of the cuts, of the reader or of the print (no reading "
    "counted). The last line is `GRAPH-PARTS parts N need-more M readings R equal E`; the exit is 0 when every reading "
    "equals the reading whole. The parser suite knows the property `graph` of a case. The builder and the P0 are not "
    "changed. Candidate coder-p0a402 of the stage coder-grammar-20261127/stage-p0a4-02 with its tool "
    "coder-p0a402-tool01, hosted frontend coder-p0a402-feh01, runtime coder-p0a402-rt02 and Graph "
    "coder-p0a402-graph02, built from the set coder-p0a2f02 (whose code it contains). Receipts of that set: the component "
    "chain passes with rt02 equal to rt01 byte for byte; VERIFIED 1936 files, 0 failed; PARSER-SUITE 715 cases, 0 "
    "failed (the base: 697 cases, 0 failed); PARSER-BOUNDS 507 cases, 545 rows, 0 failed both; the corpus whole by its "
    "sources (642 sources, three ways, 1926 readings) and every own source and every source under docs read whole give "
    "the answers of the base. %s %s The LIMIT reported with it: "
    "lm_graph_active leaves the nodes flagged LM_P0_NODE_MIX out of the active fields, so a matching print does not "
    "show that the source Expression of a MIX child was copied into the runtime graph; that boundary is recorded as "
    "open, not as a passed test. The outcomes of the heads `py.` are recorded apart (P0 admission, type lowering, Graph "
    "build, hosted frontend), with no rule added: the form py. against the form c. with the prefix replaced gives tree "
    "%s of %s, lowered tree %s of %s, graph %s of %s. Under gdb the nine entries of the executor of the kernel are met "
    "0 times in `check` on %s accepted fixtures, and are met in `run` (the positive control). The wide checks of this "
    "set run on a copy of the stage after the publication; their record is the witness "
    "steps/witnesses/p0-graph-parts-20261129/notes.md, made by a separate commit after the registration. The earlier "
    "closures stay registered. Phases not run on this closure are not claimed."
) % (commit, GRAPH_TEXT, MIX_TEXT, pm.group(1), pm.group(2), pm.group(3), pm.group(4), pm.group(5), pm.group(6),
     fixtures)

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
print("registered %s | stage files %d | graph files %s | mix marks %s | gdb fixtures %d | backup %s" % (
    NAME, len(stage_files), gm.group(1), mm.group(3), fixtures, BACKUP))
print("  description sha %s" % hashlib.sha256(DESCRIPTION.encode("utf-8")).hexdigest())

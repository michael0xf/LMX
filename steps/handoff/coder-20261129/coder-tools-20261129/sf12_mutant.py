"""Prepare a mutant of the two small fixes in an isolated copy (never in the repository tree).

    python sf12_mutant.py prepare B1|B2|B3|B4|P1|P2

Mutants (each one edit of the candidate):
  B1: in lmx_graph_launch_value every miss of the binding answers 3 (the reason is ignored): the rows that expect 5
      for an extra position, a repeated supply or a formal not supplied must catch it.
  B2: an extra position (a field past the last formal) is reported as the refusal of a requirement: 3, not 5.
  B3: a field supplied twice is reported as the refusal of a requirement: 3, not 5.
  B4: a required formal that is not supplied is reported as the refusal of a requirement: 3, not 5.
  P1: the printer answers by the name of the referent, not by the address itself (the reading that was refused).
  P2: the printer prints the zero for every named reference to data, null or not.
The repository's working tree is only read.
"""
import hashlib
import shutil
import sys
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
CF = REPO / "build2/codex_fix250generationchain01"
CAND = CF / "coder-sf12-build-01"
TMP = Path("C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble")
SRC = "selfbuild/src/l2src/lmx_graph_run.lm2"

MISS = r'''            status := 5
            if: reason != 0
                status := 3
            ---
'''
DUMP = "selfbuild/src/l2src/lmx_graph.lm2"
# The kind-5 branch of the printer (the kind-6 branch below it has the same condition and prints no type).
NULL = r'''            if: name != 0 && c.lmx_arena_pointer_void_read(value) = 0
                c.fprintf(f, "@: %s int 0\n", name)
'''
NAMED = r'''        if: name != 0
            slot := lmx_graph_formal_ordinal(g, formals, name)
            if: slot >= width && reason != 0
                reason[0] := 1
            ---
        ---
'''
NAMED_ALL = r'''        if: name != 0
            slot := lmx_graph_formal_ordinal(g, formals, name)
        ---
        if: slot >= width && reason != 0
            reason[0] := 1
        ---
'''
REPEAT = r'''        if: from[slot] != 0U
            return: 0
        from[slot] := i + 1U
'''
REPEAT_3 = r'''        if: from[slot] != 0U
            if: reason != 0
                reason[0] := 1
            ---
            return: 0
        from[slot] := i + 1U
'''
REQUIRED = r'''        if: from[slot] = 0U && lmx_graph_formal_required(g, formals, slot) != 0
            return: 0
        slot := slot + 1U
'''
REQUIRED_3 = r'''        if: from[slot] = 0U && lmx_graph_formal_required(g, formals, slot) != 0
            if: reason != 0
                reason[0] := 1
            ---
            return: 0
        slot := slot + 1U
'''
EDITS = {
    "B1": [(SRC, MISS, "            status := 3\n")],
    # An extra position (a field past the last formal) answers 3 too.
    "B2": [(SRC, NAMED, NAMED_ALL)],
    # A field supplied twice answers 3.
    "B3": [(SRC, REPEAT, REPEAT_3)],
    # A required formal that is not supplied answers 3.
    "B4": [(SRC, REQUIRED, REQUIRED_3)],
    # The printer answers by the name of the referent, not by the address itself (the reading that was refused).
    "P1": [(DUMP, NULL, r'''            if: name != 0 && lmx_graph_name_of(g, c.lmx_arena_pointer_void_read(value)) = 0
                c.fprintf(f, "@: %s int 0\n", name)
''')],
    # The printer prints the zero for every named reference to data, null or not.
    "P2": [(DUMP, NULL, r'''            if: name != 0
                c.fprintf(f, "@: %s int 0\n", name)
''')],
}


def apply(root, edits, staged=False):
    for rel, old, new in edits:
        path = root / (rel.replace("selfbuild/", "", 1) if staged else rel)
        text = path.read_bytes().decode("utf-8")
        if text.count(old) != 1:
            raise SystemExit("mutant anchor found %d times in %s:\n%s" % (text.count(old), path, old[:120]))
        path.write_bytes(text.replace(old, new).encode("utf-8"))


def prepare(name):
    edits = EDITS[name]
    r2 = TMP / ("sf12-mutant-%s" % name) / "repo"
    s2 = CF / ("coder-sf12-mutant-%s" % name.lower())
    if s2.exists():
        raise SystemExit("the mutant stage exists: " + str(s2))
    if r2.parent.exists():
        shutil.rmtree(r2.parent)
    r2.mkdir(parents=True)
    shutil.copytree(REPO / "selfbuild", r2 / "selfbuild")
    shutil.copytree(CAND, s2)
    apply(r2, edits)
    apply(s2, edits, staged=True)
    print("%s  repo %s  mutant %s" % (SRC, hashlib.sha256((REPO / SRC).read_bytes()).hexdigest()[:16],
                                      hashlib.sha256((r2 / SRC).read_bytes()).hexdigest()[:16]))
    print("R2", r2)
    print("S2", s2)


if __name__ == "__main__":
    if sys.argv[1] == "prepare":
        prepare(sys.argv[2])
    else:
        raise SystemExit("prepare NAME only")

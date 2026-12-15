"""Prepare a mutant of the K3n kernel in an isolated copy (never in the repository tree), then build its runtime and run
the kernel self-test on it.

    python k3n_mutant.py prepare A|BC          -> R2 = <tmp>/k3n-mutant-<M>/repo, S2 = CF/coder-k3n-mutant-<M>
    bash k3n_mutant.sh A|BC                    -> runtime of the mutant (guarded build), then the self-test row

Mutant A : the block is read from the data again where the body returns (the rejected design), not from the frame.
Mutant BC: the selected block is neither marked with the frame nor pinned by an execution root of the launch.
The repository's working tree is only read.
"""
import hashlib
import shutil
import sys
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
CF = REPO / "build2/codex_fix250generationchain01"
CAND = CF / "coder-k3n-build-01"
TMP = Path("C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble")
RUN = "selfbuild/src/l2src/lmx_graph_run.lm2"
GC = "selfbuild/src/l2src/lmx_gc_graph.lm2"

A = [(RUN,
      r'''    frame := (cast: (c.LmxGraphFrame@) active\frame)
    return: (cast: (c.Lmx@) frame\result_description)
''',
      r'''    frame := (cast: (c.LmxGraphFrame@) active\frame)
    # MUTANT A: the block is read from the data again at the return.
    return: lmx_graph_data_structure(g, (cast: (c.Lmx@) frame\data))
''')]
BC = [
    (RUN,
     r'''    if: result_description != 0
        c.lmx_execution_roots_push(g\arena, @ description_roots, 0, 0U, 0, 0U, (cast: (@) result_description), 0)
        ---
''', ""),
    (GC,
     r'''        # The block a structural launch selected for its Structure result (the book #structure-result; step 21.7 K3).
        status := lmx_gc_note(status, lmx_gc_mark_value(arena, (cast: (@) frame\result_description), gen, 0))
''', ""),
]


def apply(root, edits, staged=False):
    for rel, old, new in edits:
        path = root / (rel.replace("selfbuild/", "", 1) if staged else rel)
        text = path.read_bytes().decode("utf-8")
        if text.count(old) != 1:
            raise SystemExit("mutant anchor found %d times in %s" % (text.count(old), path))
        path.write_bytes(text.replace(old, new).encode("utf-8"))


def main():
    name = sys.argv[2]
    edits = {"A": A, "BC": BC}[name]
    r2 = TMP / ("k3n-mutant-%s" % name) / "repo"
    s2 = CF / ("coder-k3n-mutant-%s" % name.lower())
    if r2.exists():
        shutil.rmtree(r2.parent)
    if s2.exists():
        raise SystemExit("the mutant stage exists: " + str(s2))
    r2.mkdir(parents=True)
    shutil.copytree(REPO / "selfbuild", r2 / "selfbuild")
    shutil.copytree(CAND, s2)
    apply(r2, edits)
    apply(s2, edits, staged=True)
    for rel in (RUN, GC):
        repo_sha = hashlib.sha256((REPO / rel).read_bytes()).hexdigest()[:16]
        print("%s  repo %s  mutant %s" % (rel, repo_sha, hashlib.sha256((r2 / rel).read_bytes()).hexdigest()[:16]))
    print("R2", r2)
    print("S2", s2)


if __name__ == "__main__":
    if sys.argv[1] == "prepare":
        main()
    else:
        raise SystemExit("prepare only")

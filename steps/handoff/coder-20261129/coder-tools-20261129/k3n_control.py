"""The control of the speed measure: the sources of HEAD (the baseline kernel) with ONE WORD of a comment changed, in an
isolated copy (never in the repository tree). Its runtime and Graph, built as the baseline was, differ from the
baseline only by the code layout the compiler chooses for the changed text: any difference of time between the two is
the noise of a rebuild, not of an algorithm.

    python k3n_control.py prepare
    bash k3n_control.sh            (build-runtime, then build-graph, both under the watchdog)
"""
import hashlib
import shutil
import subprocess
import sys
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
CF = REPO / "build2/codex_fix250generationchain01"
BASE_STAGE = CF / "coder-k4-build-01"
TMP = Path("C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble")
R2 = TMP / "k3n-control/repo"
S2 = CF / "coder-k3n-control"
SOURCES = ["selfbuild/src/l2src/lmx_graph_run.lm2", "selfbuild/src/l2src/lmx_gc_graph.lm2", "selfbuild/tools/build.lm2",
           "selfbuild/tests/full-suite.tsv", "selfbuild/inputs.list", "selfbuild/inputs.sha256"]
HEAD = "d9a13302a9a49bb7848ca7cb033cac8e397cce6e"
# A comment alone changes nothing in the object (two builds of the candidate gave one driver.o): the control adds a
# function that is never called, before the first function of the module; it only moves the code that follows it.
OLD = "# A physical scalar is proved by its owning pool and companion, not a graph kind.\nfn: lmx_graph_scalar_pool ("
NEW = ("# The noise of the control: this function is never called; it only moves the code that follows it.\n"
       "fn: lmx_graph_control_noise (int: x) int\n"
       "    int: y x\n"
       "    y := y * 3 + 1\n"
       "    y := y + x\n"
       "    return: y\n"
       "\n" + OLD)


def main():
    if R2.parent.exists():
        shutil.rmtree(R2.parent)
    if S2.exists():
        raise SystemExit("the control stage exists: " + str(S2))
    R2.mkdir(parents=True)
    shutil.copytree(REPO / "selfbuild", R2 / "selfbuild")
    for rel in SOURCES:
        data = subprocess.run(["git", "-C", str(REPO), "show", HEAD + ":" + rel], capture_output=True, check=True).stdout
        (R2 / rel).write_bytes(data)
    text = (R2 / SOURCES[0]).read_bytes().decode("utf-8")
    if text.count(OLD) != 1:
        raise SystemExit("the comment of the control is not found once: %d" % text.count(OLD))
    (R2 / SOURCES[0]).write_bytes(text.replace(OLD, NEW).encode("utf-8"))
    shutil.copytree(BASE_STAGE, S2)
    for rel in SOURCES[:3]:
        shutil.copyfile(R2 / rel, S2 / rel.replace("selfbuild/", "", 1))
    for rel in SOURCES:
        print("%s  %s" % (hashlib.sha256((R2 / rel).read_bytes()).hexdigest()[:16], rel))


if __name__ == "__main__":
    if sys.argv[1:] == ["prepare"]:
        main()
    else:
        raise SystemExit("prepare only")

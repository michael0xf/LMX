"""Apply the K3n candidate to the repository working tree and to the private stage.

    python k3n_apply.py STAGE_DIR

The three patched sources are copied from the package's out/ to the repository (selfbuild/...) and to the stage
(src/l2src/..., tools/...). The repository must be clean in these paths before (they must equal the package's base/).
Nothing else is written. Prints the sha256 of every written file.
"""
import hashlib
import shutil
import sys
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
CF = REPO / "build2/codex_fix250generationchain01"
PKG = CF / "runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/w21-7-k3-structure-coder"
FILES = {
    "selfbuild/src/l2src/lmx_graph_run.lm2": "src/l2src/lmx_graph_run.lm2",
    "selfbuild/src/l2src/lmx_gc_graph.lm2": "src/l2src/lmx_gc_graph.lm2",
    "selfbuild/tools/build.lm2": "tools/build.lm2",
}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    stage = Path(sys.argv[1])
    if not (stage / "src/l2src").is_dir():
        raise SystemExit("not a stage: " + str(stage))
    for rel, staged in FILES.items():
        base, new = PKG / "base" / rel, PKG / "out" / rel
        repo_file, stage_file = REPO / rel, stage / staged
        if not stage_file.is_file():
            raise SystemExit("missing in the stage: " + str(stage_file))
        if repo_file.read_bytes() != base.read_bytes() and repo_file.read_bytes() != new.read_bytes():
            raise SystemExit("the repository file is neither the base nor the candidate: " + rel)
        if stage_file.read_bytes() != base.read_bytes() and stage_file.read_bytes() != new.read_bytes():
            raise SystemExit("the stage file is neither the base nor the candidate: " + str(staged))
    for rel, staged in FILES.items():
        new = PKG / "out" / rel
        shutil.copyfile(new, REPO / rel)
        shutil.copyfile(new, stage / staged)
        print("%s  %s  %s" % (sha(new)[:16], rel, staged))


if __name__ == "__main__":
    main()

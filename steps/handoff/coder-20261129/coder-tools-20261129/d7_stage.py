"""A private stage of a working-tree candidate: a copy of an accepted stage without its products (the label folders
and the transient files), with the named files of the repository tree put in place and the stale generated L1 of
the changed kernel modules removed (the next build writes them anew).

    python d7_stage.py FROM_STAGE OUT_STAGE REPO_SELFBUILD REL [REL ...]

REL is a path under the stage root (the same as under selfbuild/ of the repository).
"""
import hashlib
import shutil
import sys
from pathlib import Path

KEEP = ("headers", "src", "tests", "tools", "inputs.list", "inputs.sha256", "README.md")


def main():
    src, out, tree = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    changed = sys.argv[4:]
    if out.exists():
        raise SystemExit("the stage exists: " + str(out))
    if not (src / "src").is_dir() or not (tree / "src").is_dir():
        raise SystemExit("not a stage and a tree")
    out.mkdir(parents=True)
    for name in KEEP:
        item = src / name
        if item.is_dir():
            # the unit modules of machine rows (lmx_unit_*) are transient products of a run, not inputs; so are the launch
            # logs of a tool that runs in this stage right now (l2_driver_launch.*)
            shutil.copytree(str(item), str(out / name), ignore=shutil.ignore_patterns("lmx_unit_*", "l2_driver_launch.*"))
        elif item.exists():
            shutil.copy2(str(item), str(out / name))
    removed = []
    for rel in changed:
        data = (tree / rel).read_bytes()
        (out / rel).write_bytes(data)
        stem = (out / rel).stem
        if rel.startswith("src/l2src/"):
            # only the body L1: the module's .h.lm1 stays (the tool imports it before the new tool rewrites the headers)
            stale = (out / rel).parent / (stem + ".lm1")
            if stale.exists() and stale.name != Path(rel).name:
                removed.append(stale.name)
                stale.unlink()
    rows = []
    for rel in changed:
        digest = hashlib.sha256((out / rel).read_bytes()).hexdigest()
        if digest != hashlib.sha256((tree / rel).read_bytes()).hexdigest():
            raise SystemExit("copy differs: " + rel)
        rows.append("%s  %s" % (digest[:16], rel))
    print("stage %s from %s" % (out.name, src.name))
    print("put in place:\n  " + "\n  ".join(rows))
    print("stale generated removed: " + (" ".join(removed) if removed else "none"))


if __name__ == "__main__":
    main()

"""Place the K3n part 2 candidate (the kernel, the kernel self-test, the fixtures) into the repository working tree, the
stage of the slice and the package; refresh the input manifest of the repository and of the stage.

    python prepare_k3n2_pkg.py STAGE_DIR

The repository must hold HEAD's versions of the modified files before (or already the candidate). Nothing is committed.
"""
import hashlib
import subprocess
import sys
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
PKG = (REPO / "build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/"
       "w21-7-k3-structure-coder-2")
MODIFIED = ["src/l2src/lmx_graph_run.lm2", "tests/dyn/graph_structure_result.lm2"]
NAMES = ("fields", "three", "order", "local_name", "independent", "statement", "short", "extra", "wrong_type",
         "no_description", "scalar_description")
NEW = ["tests/graph/sc_tail_%s.lm3" % name for name in NAMES]
# the stage keeps the sources under the same relative names; the tests directory is `tests/`
STAGED = {"src/l2src/lmx_graph_run.lm2": "src/l2src/lmx_graph_run.lm2"}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    stage = Path(sys.argv[1])
    if not (stage / "src/l2src").is_dir():
        raise SystemExit("not a stage: " + str(stage))
    for rel in MODIFIED:
        data = (PKG / "out/selfbuild" / rel).read_bytes()
        head = subprocess.run(["git", "-C", str(REPO), "show", "HEAD:selfbuild/" + rel], capture_output=True, check=True).stdout
        for path in (REPO / "selfbuild" / rel, stage / rel):
            if path.read_bytes() not in (head, data):
                raise SystemExit("neither HEAD nor the candidate: " + str(path))
            path.write_bytes(data)
        base = PKG / "base/selfbuild" / rel
        base.parent.mkdir(parents=True, exist_ok=True)
        base.write_bytes(head)
        print("%s  %s  (HEAD %s…)" % (sha(data)[:16], rel, sha(head)[:12]))
    fixtures = sorted((PKG / "out/selfbuild/tests/graph").glob("sc_tail_*.lm3"))
    assert sorted(p.relative_to(PKG / "out/selfbuild").as_posix() for p in fixtures) == sorted(NEW), [p.name for p in fixtures]
    for path in fixtures:
        rel = path.relative_to(PKG / "out/selfbuild").as_posix()
        for target in (REPO / "selfbuild" / rel, stage / rel):
            if target.exists() and target.read_bytes() != path.read_bytes():
                raise SystemExit("exists with other bytes: " + str(target))
            target.write_bytes(path.read_bytes())
    listing = subprocess.run(["git", "-C", str(REPO), "show", "HEAD:selfbuild/inputs.list"], capture_output=True, check=True).stdout.decode("utf-8")
    manifest = subprocess.run(["git", "-C", str(REPO), "show", "HEAD:selfbuild/inputs.sha256"], capture_output=True, check=True).stdout.decode("utf-8")
    names = listing.split("\n")[:-1]
    assert listing.endswith("\n")
    for rel in NEW:
        assert rel not in names, rel
        names.append(rel)
    lines = ["%s  %s" % (sha((REPO / "selfbuild" / name).read_bytes()), name) for name in names]
    new_listing = listing + "".join(rel + "\n" for rel in NEW)
    new_manifest = "\n".join(lines) + "\n"
    for root in (PKG / "out/selfbuild", REPO / "selfbuild", stage):
        (root / "inputs.list").write_bytes(new_listing.encode("utf-8"))
        (root / "inputs.sha256").write_bytes(new_manifest.encode("utf-8"))
    for rel in ("inputs.list", "inputs.sha256"):
        base = PKG / "base/selfbuild" / rel
        base.write_bytes(subprocess.run(["git", "-C", str(REPO), "show", "HEAD:selfbuild/" + rel], capture_output=True, check=True).stdout)
    old = dict(reversed(line.split("  ", 1)) for line in manifest.split("\n") if line)
    changed = [name for name in names[:len(names) - len(NEW)] if old[name] != sha((REPO / "selfbuild" / name).read_bytes())]
    print("inputs: %d entries; changed digests of the old entries: %s" % (len(names), ", ".join(changed)))


if __name__ == "__main__":
    main()

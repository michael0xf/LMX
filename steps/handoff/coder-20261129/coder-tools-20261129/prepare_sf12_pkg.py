"""Place the candidate of the two small fixes (plan 29.3, д1 and д2) into the package, a new stage and the input
manifests.

    python prepare_sf12_pkg.py

- the stage is made from `git archive HEAD selfbuild` when it does not exist; the generated headers (headers/) and the
  generated L1 and header files of src/ come from the K5a stage, which was built from the same HEAD (the stale `.lm1`
  of the modules this slice changes is not taken);
- base/: HEAD copies of the modified files; out/: the repository working tree's copies (which must differ from HEAD);
- the stage gets the candidate's files;
- inputs.list / inputs.sha256: the digests are recomputed from the working tree; written to the package, the
  repository and the stage; base/ keeps HEAD's.
Nothing is committed.
"""
import hashlib
import shutil
import subprocess
import tarfile
import io
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
CF = REPO / "build2/codex_fix250generationchain01"
PKG = (CF / "runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/w21-7-smallfix-12-coder")
STAGE = CF / "coder-sf12-build-01"
FROM = CF / "coder-k5-build-01"
MODIFIED = ["src/l2src/lmx_graph.lm2", "src/l2src/lmx_graph_run.lm2", "tests/graph/checks_pointer_nulled_path.expected"]
CHANGED_MODULES = ("lmx_graph", "lmx_graph_run")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def head(rel):
    return subprocess.run(["git", "-C", str(REPO), "show", "HEAD:selfbuild/" + rel], capture_output=True, check=True).stdout


def main():
    if not (STAGE / "src/l2src").is_dir():
        STAGE.mkdir(parents=True)
        archive = subprocess.run(["git", "-C", str(REPO), "archive", "HEAD", "selfbuild"], capture_output=True, check=True).stdout
        with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
            for member in tar.getmembers():
                if not member.isfile():
                    continue
                member.name = member.name.replace("selfbuild/", "", 1)
                tar.extract(member, STAGE)
        print("stage made from git archive HEAD")
    if not (STAGE / "headers/l2src/lmx_pool.lm1.h").is_file():
        shutil.copytree(FROM / "headers", STAGE / "headers", dirs_exist_ok=True)
        print("headers copied from %s" % (FROM / "headers"))
    if not (STAGE / "src/l2src/lmx_array_owned.h.lm1").is_file():
        # The generated L1 and header files a runtime build writes into src/: HEAD's in the K5a stage. The L1 of the
        # modules this slice changes is not taken (a stale one is a silent old module); their `.h.lm1` exports are.
        taken = 0
        for path in sorted((FROM / "src").rglob("*")):
            rel = path.relative_to(FROM / "src")
            if not path.is_file() or rel.parts[0].startswith(("lmx_unit_", "l2_unit_")) or (STAGE / "src" / rel).exists():
                continue
            if rel.name.endswith(".lm1") and not rel.name.endswith(".h.lm1") and rel.name[:-4] in CHANGED_MODULES:
                continue
            (STAGE / "src" / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, STAGE / "src" / rel)
            taken += 1
        print("generated L1 and header files copied from %s/src: %d" % (FROM, taken))
    for rel in MODIFIED:
        data = (REPO / "selfbuild" / rel).read_bytes()
        original = head(rel)
        if data == original:
            raise SystemExit("not changed in the tree: " + rel)
        (STAGE / rel).write_bytes(data)
        for root in (PKG / "base", PKG / "out"):
            (root / "selfbuild" / rel).parent.mkdir(parents=True, exist_ok=True)
        (PKG / "base/selfbuild" / rel).write_bytes(original)
        (PKG / "out/selfbuild" / rel).write_bytes(data)
        print("%s  %s  (HEAD %s...)" % (sha(data)[:16], rel, sha(original)[:12]))
    listing = head("inputs.list").decode("utf-8")
    names = listing.split("\n")[:-1]
    manifest = "\n".join("%s  %s" % (sha((REPO / "selfbuild" / name).read_bytes()), name) for name in names) + "\n"
    for root in (PKG / "out/selfbuild", REPO / "selfbuild", STAGE):
        (root / "inputs.list").write_bytes(listing.encode("utf-8"))
        (root / "inputs.sha256").write_bytes(manifest.encode("utf-8"))
    for rel in ("inputs.list", "inputs.sha256"):
        (PKG / "base/selfbuild" / rel).write_bytes(head(rel))
    old = dict(reversed(line.split("  ", 1)) for line in head("inputs.sha256").decode("utf-8").split("\n") if line)
    changed = [name for name in names if old.get(name) != sha((REPO / "selfbuild" / name).read_bytes())]
    print("inputs: %d entries; changed digests: %s" % (len(names), ", ".join(changed)))


if __name__ == "__main__":
    main()

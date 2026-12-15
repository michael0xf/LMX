"""Place the K5a candidate (three sources, the suite row, the kernel self-test) into the package, a new stage and the
input manifests.

    python prepare_k5a_pkg.py

- the stage is made from `git archive HEAD selfbuild` when it does not exist;
- base/: HEAD copies of the modified files; out/: the repository working tree's copies (which must differ from HEAD);
- the stage gets the candidate's files;
- inputs.list / inputs.sha256: the digests are recomputed from the working tree, the new path goes to the end; the two
  files are written to the package, the repository and the stage; base/ keeps HEAD's.
Nothing is committed.
"""
import hashlib
import io
import shutil
import subprocess
import sys
import tarfile
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
CF = REPO / "build2/codex_fix250generationchain01"
PKG = (CF / "runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/w21-7-k5-arena-hot-arrays-coder")
STAGE = CF / "coder-k5-build-01"
HEADERS_FROM = CF / "coder-k3n2-build-01/headers"
MODIFIED = ["src/l2src/lmx_arena.lm2", "src/l2src/lmx_root.lm2", "tools/build.lm2", "tests/full-suite.tsv"]
NEW = ["tests/dyn/arena_hot_subsequence.lm2"]
ROW = "machine\tdyn/arena_hot_subsequence.lm2\t7\tnf\tahs_check\n"
ROW_AFTER = "machine\tdyn/graph_structure_result.lm2\t7\tnf\tgsr_check\n"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def head(rel):
    return subprocess.run(["git", "-C", str(REPO), "show", "HEAD:selfbuild/" + rel], capture_output=True, check=True).stdout


def add_row():
    path = REPO / "selfbuild/tests/full-suite.tsv"
    text = path.read_bytes().decode("utf-8")
    if ROW in text:
        return
    assert text.count(ROW_AFTER) == 1
    path.write_bytes(text.replace(ROW_AFTER, ROW_AFTER + ROW).encode("utf-8"))
    print("suite row added after graph_structure_result")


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
        print("stage made from git archive HEAD: %d entries" % sum(1 for _ in STAGE.rglob("*")))
    if not (STAGE / "headers/l2src/lmx_pool.lm1.h").is_file():
        # The tool is written in LMX and imports the generated headers of the stage (l2src/lmx_*.h.lm1): they are not in
        # the repository. The accepted stage's copy goes first (the records of the accepted set); the new tool rewrites
        # them in the first build-runtime of the chain. A failed build-self may have made the directory with one file
        # of its own: the test is by one file of the accepted set, and the copy merges.
        shutil.copytree(HEADERS_FROM, STAGE / "headers", dirs_exist_ok=True)
        print("headers copied from %s: %d files" % (HEADERS_FROM, sum(1 for _ in (STAGE / "headers").rglob("*") if _.is_file())))
    if not (STAGE / "src/l2src/lmx_array_owned.h.lm1").is_file():
        # The tool imports the L1 and header files of the kernel modules (l2src/*.h.lm1), which a build of the runtime
        # writes into src/ (the «rt00» of a fresh stage). The accepted stage was built from HEAD's sources: its
        # generated files are HEAD's; the files of the candidate (already in the stage) are kept, and the chain's
        # builds rewrite the products of what changed. The units of self-tests are not taken.
        taken = 0
        for path in sorted(HEADERS_FROM.parent.glob("src/**/*")):
            rel = path.relative_to(HEADERS_FROM.parent / "src")
            if not path.is_file() or rel.parts[0].startswith(("lmx_unit_", "l2_unit_")) or (STAGE / "src" / rel).exists():
                continue
            (STAGE / "src" / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, STAGE / "src" / rel)
            taken += 1
        print("generated L1 and header files copied from the accepted stage's src/: %d" % taken)
    add_row()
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
    for rel in NEW:
        data = (REPO / "selfbuild" / rel).read_bytes()
        if b"\r" in data or not data.endswith(b"\n"):
            raise SystemExit("line hygiene: " + rel)
        (STAGE / rel).write_bytes(data)
        (PKG / "out/selfbuild" / rel).parent.mkdir(parents=True, exist_ok=True)
        (PKG / "out/selfbuild" / rel).write_bytes(data)
        print("%s  %s  (new)" % (sha(data)[:16], rel))
    listing = head("inputs.list").decode("utf-8")
    names = listing.split("\n")[:-1]
    assert listing.endswith("\n")
    for rel in NEW:
        assert rel not in names, rel
        names.append(rel)
    new_listing = listing + "".join(rel + "\n" for rel in NEW)
    manifest = "\n".join("%s  %s" % (sha((REPO / "selfbuild" / name).read_bytes()), name) for name in names) + "\n"
    for root in (PKG / "out/selfbuild", REPO / "selfbuild", STAGE):
        (root / "inputs.list").write_bytes(new_listing.encode("utf-8"))
        (root / "inputs.sha256").write_bytes(manifest.encode("utf-8"))
    for rel in ("inputs.list", "inputs.sha256"):
        (PKG / "base/selfbuild" / rel).write_bytes(head(rel))
    old = dict(reversed(line.split("  ", 1)) for line in head("inputs.sha256").decode("utf-8").split("\n") if line)
    changed = [name for name in names if old.get(name) != sha((REPO / "selfbuild" / name).read_bytes())]
    print("inputs: %d entries; new or changed digests: %s" % (len(names), ", ".join(changed)))


if __name__ == "__main__":
    main()

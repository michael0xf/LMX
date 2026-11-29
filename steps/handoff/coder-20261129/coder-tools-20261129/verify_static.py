"""Prove the 338 package applies outside the repository, twice:

  1. on a scratch root holding base/ (the pre-package state of the changed files);
  2. on a scratch root holding the published files of HEAD for every row that has a base (git archive), which is what
     the lead's tree looks like.
Then every row of files.tsv is compared with the scratch result, a second check must say "already applied", and the
Python tests are run from the applied tree of the second root.

    python verify_static.py
"""
import hashlib
import io
import shutil
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
PYTHON = REPO / "build2/lmx_dev/venv/Scripts/python.exe"
ROOT = Path("C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/"
            "w-lmx-dev-static-coder")
EMITTER = "selfbuild/src/l2src/l2_frontend_emit.lm2"


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def stage(root, source):
    """Lay out the files of a tree description into root: ('base', None) copies base/, ('head', commit) reads git."""
    if source[0] == "base":
        for path in (ROOT / "base").rglob("*"):
            if path.is_file():
                target = root / path.relative_to(ROOT / "base")
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(path, target)
        return
    # The whole service package of HEAD (the unchanged modules too, so that its tests can be run there) and the emitter.
    paths = ["tools/lmx_dev", EMITTER]
    archive = subprocess.run(["git", "-C", str(REPO), "archive", source[1], "--", *paths], capture_output=True).stdout
    with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
        tar.extractall(root, filter="data")


def apply(root, check):
    command = [sys.executable, str(ROOT / "apply.py"), "--root", str(root)] + (["--check"] if check else [])
    done = subprocess.run(command, capture_output=True, text=True)
    lines = (done.stdout + done.stderr).strip().splitlines()
    return done.returncode, lines[0] if lines else ""


ROWS = [line.split("\t") for line in (ROOT / "files.tsv").read_text(encoding="utf-8").splitlines() if line]


def main():
    failures = 0
    for label, source in (("base laid out as the pre-package state", ("base", None)), ("files of HEAD", ("head", "HEAD"))):
        scratch = Path(tempfile.mkdtemp(prefix="lmx_338_scratch_"))
        try:
            stage(scratch, source)
            results = [apply(scratch, True), apply(scratch, False), apply(scratch, True)]
            bad = [rel for rel, _, new in ROWS if sha(scratch / rel) != new]
            print("%s: check %s | apply %s | second %s | mismatches %d | emitter %s" % (
                label, results[0][1], results[1][1], results[2][1][:60], len(bad), sha(scratch / EMITTER)[:16]))
            if results[0][0] or results[1][0] or results[2][0] or bad:
                failures += 1
                print("   FAILED", bad)
            if source[0] == "head":
                (scratch / "docs/spec").mkdir(parents=True)
                for doc in (REPO / "docs/spec").glob("*.md"):
                    shutil.copy2(doc, scratch / "docs/spec" / doc.name)
                names = ["tools.lmx_dev.tests.test_services", "tools.lmx_dev.tests.test_closures", "tools.lmx_dev.tests.test_static"]
                done = subprocess.run([str(PYTHON), "-m", "unittest", *names], cwd=str(scratch), capture_output=True, text=True)
                tail = [line for line in done.stderr.splitlines() if line.startswith(("Ran ", "OK", "FAILED"))]
                print("   tests on the applied HEAD tree: %s (exit %d)" % ("; ".join(tail), done.returncode))
                failures += done.returncode != 0
        finally:
            shutil.rmtree(scratch, ignore_errors=True)
    clean = all(sha(ROOT / rel) == digest for digest, rel in
                (line.split("  ", 1) for line in (ROOT / "SHA256SUMS").read_text(encoding="ascii").splitlines()))
    print("SHA256SUMS clean: %s" % clean)
    raise SystemExit(1 if failures or not clean else 0)


if __name__ == "__main__":
    main()

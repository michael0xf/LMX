"""Prove the 297 package applies on a scratch root OUTSIDE the repository: base/ is laid out as the pre-package
state, apply.py checks and applies there, every row of files.tsv is compared with the scratch result.

    python verify_297.py [--drop-fixture]
"""
import hashlib
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/w21-7-typed-terminal-coder")
FIXTURE = "selfbuild/tests/dyn/graph_typed_terminal.lm2"


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    scratch = Path(tempfile.mkdtemp(prefix="lmx_297_scratch_"))
    for source in (ROOT / "base").rglob("*"):
        if source.is_file():
            target = scratch / source.relative_to(ROOT / "base")
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)
    if "--drop-fixture" in sys.argv:
        pass
    for stage in ("--check", ""):
        command = [sys.executable, str(ROOT / "apply.py"), "--root", str(scratch)] + ([stage] if stage else [])
        done = subprocess.run(command, capture_output=True, text=True)
        print("$ apply.py", stage or "(apply)", "-> exit", done.returncode)
        print((done.stdout + done.stderr).strip()[-900:])
        if done.returncode != 0:
            raise SystemExit("scratch stage failed")
    rows = [line.split("\t") for line in (ROOT / "files.tsv").read_text(encoding="utf-8").splitlines() if line]
    bad = 0
    for rel, _base, new in rows:
        if sha(scratch / rel) != new:
            bad += 1
            print("MISMATCH", rel)
    print("rows %d, mismatches %d" % (len(rows), bad))
    print("fixture in scratch", sha(scratch / FIXTURE))
    done = subprocess.run([sys.executable, str(ROOT / "apply.py"), "--root", str(scratch), "--check"], capture_output=True, text=True)
    print("second check -> exit", done.returncode, "|", (done.stdout + done.stderr).strip().splitlines()[0][:160])
    sums = 0
    for line in (ROOT / "SHA256SUMS").read_text(encoding="ascii").splitlines():
        digest, rel = line.split("  ", 1)
        sums += 1
        if sha(ROOT / rel) != digest:
            raise SystemExit("SHA256SUMS stale: " + rel)
    print("SHA256SUMS %d entries clean; %s" % (sums, sha(ROOT / "SHA256SUMS")))
    shutil.rmtree(scratch)
    if bad:
        raise SystemExit("scratch mismatch")


if __name__ == "__main__":
    main()

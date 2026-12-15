"""The immutable stage of the wide check: `git archive COMMIT selfbuild` with selfbuild/ lifted to the root of the
stage (the layout the bootstrap reads: src/, tests/, tools/, inputs.*), and the smoke list of the lmx-dev service
copied in as tests/service-smoke.tsv.

    python g12_stage.py COMMIT OUT_DIR

The stage has no generated header or L1 file: the first step of a generation (its runtime) writes them. A record of
every file of the stage is written beside it (OUT_DIR.sha256).
"""
import hashlib
import io
import os
import shutil
import subprocess
import sys
import tarfile
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
SMOKE = REPO / "build2/codex_fix250generationchain01/sol-m14-field-values-01/tests/codex-w3-generation-smoke10.tsv"


def main():
    commit, out = sys.argv[1], Path(sys.argv[2])
    if out.exists():
        raise SystemExit("the stage exists: " + str(out))
    out.mkdir(parents=True)
    archive = subprocess.run(["git", "-C", str(REPO), "archive", commit, "selfbuild"], capture_output=True, check=True).stdout
    with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
        tar.extractall(str(out))
    inner = out / "selfbuild"
    for child in sorted(inner.iterdir()):
        shutil.move(str(child), str(out / child.name))
    inner.rmdir()
    shutil.copy2(str(SMOKE), str(out / "tests/service-smoke.tsv"))
    head = subprocess.run(["git", "-C", str(REPO), "rev-parse", commit], capture_output=True, text=True).stdout.strip()
    rows = []
    for folder, _, files in os.walk(out):
        for name in files:
            path = Path(folder) / name
            rows.append("%s  %s\n" % (hashlib.sha256(path.read_bytes()).hexdigest(), path.relative_to(out).as_posix()))
    rows.sort()
    record = Path(str(out) + ".sha256")
    record.write_text("commit %s\nfiles %d\n" % (head, len(rows)) + "".join(rows), encoding="ascii", newline="\n")
    print("stage of %s: %d files; record %s (%s)" % (head[:9], len(rows), record.name, hashlib.sha256(record.read_bytes()).hexdigest()[:16]))


if __name__ == "__main__":
    main()

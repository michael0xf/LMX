# A fresh stage of the WORKING TREE (the uncommitted candidate): every tracked path under selfbuild/ as it lies in the
# working tree, with selfbuild/ lifted to the root (src/, tests/, tools/, inputs.*), and the smoke list of the
# lmx-dev service copied in as tests/service-smoke.tsv. The stage has no generated header or L1 file.
#   python -I stage_from_tree.py OUT_DIR
# Refuses an existing OUT_DIR. Writes OUT_DIR.sha256 (a row per file) beside the stage.
import hashlib
import io
import os
import shutil
import subprocess
import sys
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
SMOKE = REPO / "build2/codex_fix250generationchain01/sol-m14-field-values-01/tests/codex-w3-generation-smoke10.tsv"


def main():
    out = Path(sys.argv[1])
    if out.exists():
        raise SystemExit("the stage exists: " + str(out))
    listing = subprocess.run(["git", "-C", str(REPO), "ls-files", "-z", "selfbuild"], capture_output=True, check=True).stdout
    names = [n.decode("utf-8") for n in listing.split(b"\x00") if n]
    out.mkdir(parents=True)
    copied = 0
    for name in names:
        source = REPO / name
        if not source.is_file():
            continue
        target = out / name[len("selfbuild/"):]
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(str(source), str(target))
        copied += 1
    shutil.copy2(str(SMOKE), str(out / "tests/service-smoke.tsv"))
    head = subprocess.run(["git", "-C", str(REPO), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    rows = []
    for folder, _, files in os.walk(out):
        for name in files:
            path = Path(folder) / name
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            rows.append("%s  %s" % (digest, path.relative_to(out).as_posix()))
    io.open(str(out) + ".sha256", "w", encoding="utf-8", newline="\n").write("\n".join(sorted(rows)) + "\n")
    print("stage %s: %d tracked files of the working tree over HEAD %s, %d rows recorded" % (
        out.name, copied, head[:9], len(rows)))


if __name__ == "__main__":
    main()

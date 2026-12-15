"""Create the package folder of the lmx-dev static phase and lay out base/ and out/ from the commit 9ac4ae598.

    python bootstrap_static.py [<commit>]

Reads the repository through `git show` only. Nothing inside the repository is written.
"""
import subprocess
import sys
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
PACKAGE = Path("C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/"
               "w-lmx-dev-static-coder")
TRACKED = (
    "selfbuild/src/l2src/l2_frontend_emit.lm2",
    "tools/lmx_dev/closures.py",
    "tools/lmx_dev/diagnostics.py",
    "tools/lmx_dev/runner.py",
    "tools/lmx_dev/server.py",
    "tools/lmx_dev/__main__.py",
    "tools/lmx_dev/configure.py",
    "tools/lmx_dev/USAGE.md",
    "tools/lmx_dev/README.md",
    "tools/lmx_dev/tests/fixture_process.py",
)


def main():
    commit = sys.argv[1] if len(sys.argv) > 1 else "9ac4ae59869ffdd11895c5c9949b31077d106c0d"
    head = subprocess.run(["git", "-C", str(REPO), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    if head != commit:
        raise SystemExit("HEAD moved: %s (package base is %s)" % (head, commit))
    for rel in TRACKED:
        data = subprocess.run(["git", "-C", str(REPO), "show", commit + ":" + rel], capture_output=True).stdout
        if not data or b"\r" in data:
            raise SystemExit("base is empty or has CR: " + rel)
        for folder in ("base", "out"):
            target = PACKAGE / folder / rel
            if target.exists() and folder == "out":
                continue  # never overwrite work already done in out/
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
    print("package %s: %d base files from %s" % (PACKAGE, len(TRACKED), commit[:9]))


if __name__ == "__main__":
    main()

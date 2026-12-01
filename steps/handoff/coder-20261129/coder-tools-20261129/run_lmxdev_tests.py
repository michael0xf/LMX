"""Run the unit and protocol tests of the lmx-dev package copy on a scratch tree outside the repository.

    python run_lmxdev_tests.py <package-root> [<service-python>]

Copies <package-root>/out/tools into <package-root>/_scratch/tools, the spec documents the index tests read into
_scratch/docs/spec, and runs unittest there with the service virtual environment. Fixture processes only: the
project's configuration, permit, lock and producers are never touched.
"""
import shutil
import subprocess
import sys
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
DEFAULT_PYTHON = REPO / "build2/lmx_dev/venv/Scripts/python.exe"


def main():
    package = Path(sys.argv[1]).resolve()
    python = Path(sys.argv[2]) if len(sys.argv) > 2 else DEFAULT_PYTHON
    scratch = package / "_scratch"
    shutil.rmtree(scratch, ignore_errors=True)
    (scratch / "docs/spec").mkdir(parents=True)
    shutil.copytree(package / "out/tools", scratch / "tools",
                    ignore=shutil.ignore_patterns("__pycache__"))
    copied = 0
    for doc in (REPO / "docs/spec").glob("*.md"):
        shutil.copy2(doc, scratch / "docs/spec" / doc.name)
        copied += 1
    names = sys.argv[3:] or ["tools.lmx_dev.tests.test_services", "tools.lmx_dev.tests.test_closures"]
    done = subprocess.run([str(python), "-m", "unittest", *names], cwd=str(scratch), capture_output=True, text=True)
    (package / "_last-tests.log").write_text(done.stderr, encoding="utf-8")
    sys.stdout.write(done.stderr[-1500:])
    print("scratch: %s (spec documents copied: %d); exit %d" % (scratch, copied, done.returncode))
    return done.returncode


if __name__ == "__main__":
    sys.exit(main())

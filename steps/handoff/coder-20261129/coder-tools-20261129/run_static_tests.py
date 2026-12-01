"""Run the unit and protocol tests of the lmx-dev package copy on a scratch tree outside the repository.

    python run_static_tests.py <package-root> [<test module> ...]

The scratch tree is the published tools/lmx_dev (git archive HEAD) under the package's out/tools overlay, with the
spec documents the index tests read. unittest runs there with the service virtual environment. Fixture processes
only: the project's configuration, permit, lock and producers are never touched.
"""
import shutil
import subprocess
import sys
import tarfile
import io
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
PYTHON = REPO / "build2/lmx_dev/venv/Scripts/python.exe"
DEFAULT = ["tools.lmx_dev.tests.test_services", "tools.lmx_dev.tests.test_closures", "tools.lmx_dev.tests.test_static"]


def main():
    package = Path(sys.argv[1]).resolve()
    names = sys.argv[2:] or DEFAULT
    scratch = package / "_scratch"
    shutil.rmtree(scratch, ignore_errors=True)
    archive = subprocess.run(["git", "-C", str(REPO), "archive", "HEAD", "tools/lmx_dev"], capture_output=True).stdout
    with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
        tar.extractall(scratch, filter="data")
    shutil.copytree(package / "out/tools", scratch / "tools", dirs_exist_ok=True,
                    ignore=shutil.ignore_patterns("__pycache__"))
    (scratch / "docs/spec").mkdir(parents=True)
    for doc in (REPO / "docs/spec").glob("*.md"):
        shutil.copy2(doc, scratch / "docs/spec" / doc.name)
    done = subprocess.run([str(PYTHON), "-m", "unittest", *names], cwd=str(scratch), capture_output=True, text=True)
    (package / "_last-tests.log").write_text(done.stderr, encoding="utf-8")
    sys.stdout.write(done.stderr[-6000:])
    print("exit %d; scratch %s" % (done.returncode, scratch))
    return done.returncode


if __name__ == "__main__":
    sys.exit(main())

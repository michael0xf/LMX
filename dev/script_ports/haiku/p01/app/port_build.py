"""Build check_coverage.lm2 in the application sandbox, with the accepted L2 chain of the SBCL worked example.

Run only through: lmx-dev --root <LMX> sandbox-build --cwd <this folder> -- <python> -I <this file>
Writes build/ and check_coverage.exe in this folder. Reads the accepted stage; writes nothing there.
"""
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parent
APP = Path("C:/Nyasha_Planet/LMX/build2/haiku-ports-20261129/p01/app")
PIN = json.loads((SRC / "toolchain.json").read_text(encoding="utf-8"))
ROOT = Path("C:/Nyasha_Planet/LMX")
STAGE = ROOT / PIN["stage"]
GCC = Path("C:/Qt/Tools/mingw1310_64/bin/gcc.exe")


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def verify_inputs():
    for name, expected in PIN["sha256"].items():
        assert digest(STAGE / name) == expected, name
    manifest = ROOT / PIN["stageManifest"]
    assert digest(manifest) == PIN["stageManifestSha256"], manifest
    expected = {}
    for line in manifest.read_text(encoding="utf-8").splitlines():
        checksum, name = line.split("  ", 1)
        expected[name] = checksum
    actual = {path.relative_to(STAGE).as_posix(): digest(path)
              for path in (STAGE / "src").rglob("*") if path.is_file()}
    assert actual == expected, "The accepted source stage differs from its manifest"


def main():
    verify_inputs()
    print("pins verified:", PIN["acceptedRevision"], flush=True)
    src = APP / "src"
    build = APP / "build"
    if src.exists():
        shutil.rmtree(src)
    if build.exists():
        shutil.rmtree(build)
    shutil.copytree(STAGE / "src", src)
    build.mkdir()
    l2 = SRC / "check_coverage.lm2"
    l1 = build / "check_coverage.lm1"
    header = build / "check_coverage.h.lm1"
    c_file = build / "check_coverage.c"
    binary = APP / "check_coverage.exe"
    frontend = STAGE / PIN["frontend"]
    backend = [STAGE / PIN["backend"], "--unit-root", build]
    steps = [
        ([frontend, "0", "entry", "0", "--", "--library", "--machine", "main", "--header", header,
          l2, *(STAGE / name for name in PIN["parts"]), "l2src/convert.lm2", "l2src/primitive.lm2", l1],
         src),
        ([*backend, header.name, "check_coverage.lm1.h"], build),
        ([*backend, l1.name, c_file.name], build),
        ([GCC, "-std=gnu11", "-O2", "-Werror=implicit-function-declaration",
          "-Werror=incompatible-pointer-types", c_file, "-o", binary, "-lshell32"], build),
    ]
    for argv, cwd in steps:
        print(subprocess.list2cmdline([str(word) for word in argv]), flush=True)
        result = subprocess.run(argv, cwd=cwd)
        print("exit", result.returncode, flush=True)
        if result.returncode != 0:
            return result.returncode
    print("built", binary, digest(binary), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())

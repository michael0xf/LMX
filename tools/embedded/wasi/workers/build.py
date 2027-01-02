"""Build the freestanding shared-memory kernel and stage the Node workers."""
import os
from pathlib import Path
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent


def build(root):
    output = root / "workers"
    output.mkdir(parents=True, exist_ok=True)
    # This leaf function needs no linear-memory stack, libc or WASI services.
    subprocess.run([
        os.environ.get("ZIG", "zig"), "cc", "-target", "wasm32-freestanding",
        "-std=c11", "-O2", "-matomics", "-mbulk-memory", "-nostdlib", "-fno-stack-protector",
        "-Wl,--no-entry", "-Wl,--import-memory", "-Wl,--shared-memory", "-Wl,-z,stack-size=0",
        "-Wl,--initial-memory=655360", "-Wl,--max-memory=655360", "-Wl,-s",
        HERE / "batch.c", "-o", output / "batch.wasm",
    ], check=True)
    for name in ("index.mjs", "worker.mjs", "check.mjs", "README.md"):
        shutil.copyfile(HERE / name, output / name)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: python3 build.py ABI_FULL_DIR")
    build(Path(sys.argv[1]).resolve())

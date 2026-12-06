"""Translate the standalone L2 service with an already accepted toolchain."""

import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import time
import unicodedata


SOURCE = Path(__file__).resolve().parent
ROOT = SOURCE.parents[2]
TOOLS = ROOT / "selfbuild" / "tools"
PARTS = (
    "text.lm2", "docs_json.lm2", "docs_text.lm2", "unicode_lower.lm2",
    "sha256.lm2", "os_native_path.lm2", "os_file_open.lm2",
    "os_filesystem.lm2", "os_paths.lm2", "os_windows_paths.lm2",
    "winargs.lm2",
)


def unicode_part(path):
    folds = []
    upper = []
    word_ranges = []
    first = None
    for point in range(0x110000):
        char = chr(point)
        for mapped, records in ((char.casefold(), folds), (char.upper(), upper)):
            if mapped != char:
                points = [point, *map(ord, mapped)]
                points.extend([0] * (4 - len(points)))
                records.extend(points)
        word = char.isalnum() or char == "_"
        if word and first is None:
            first = point
        if not word and first is not None:
            word_ranges.extend((first, point - 1))
            first = None
    with path.open("w", encoding="ascii", newline="\n") as output:
        print(f"# Unicode {unicodedata.unidata_version}. Generated at build time.", file=output)
        for name, records in (("dev_fold_table", folds), ("dev_upper_table", upper),
                              ("dev_word_table", word_ranges)):
            data = "".join(f"{point:06X}" for point in records)
            print(f'fn: {name} () char@\n    return: "{data}"\nend: {name}\n', file=output)


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--frontend", type=Path, required=True)
    parser.add_argument("--backend", type=Path, required=True)
    parser.add_argument("--stage", type=Path, required=True)
    parser.add_argument("--cc", default=os.environ.get("CC", "cc"))
    parser.add_argument("--cxx", default=os.environ.get("CXX", "c++"))
    parser.add_argument("--out", type=Path, default=ROOT / "build2/lmx_dev/previous-lmx-implementation/lmx-dev.exe")
    args = parser.parse_args()
    out = args.out.resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    config = json.loads((ROOT / "build2/lmx_dev/config.json").read_bytes())
    lock = Path(config["lock"])
    markers = [Path(p) for p in config.get("busy_markers", [])]
    if any(p.exists() for p in markers):
        parser.error("The shared LMX pipeline is busy")
    try:
        lock.mkdir()
    except FileExistsError:
        parser.error(f"The shared LMX pipeline is busy ({lock})")
    owner = lock / "lmx-dev-owner.json"
    try:
        owner.write_text(json.dumps({"pid": os.getpid(), "created": time.time()}), encoding="utf-8")
        if any(p.exists() for p in markers):
            parser.error("The shared LMX pipeline is busy")
        with tempfile.TemporaryDirectory(prefix="lmx-dev-build-", dir=out.parent) as work:
            temp = Path(work)
            stage_src = temp / "src"
            shutil.copytree(args.stage.resolve() / "src", stage_src)
            header = temp / "lmx-dev.h.lm1"
            types = temp / "lmx-dev-types.h.lm1"
            shutil.copyfile(SOURCE / types.name, types)
            shutil.copyfile(types, stage_src / types.name)
            unicode_source = temp / "unicode_tables.lm2"
            unicode_part(unicode_source)
            l1 = temp / "lmx-dev.lm1"
            generated = temp / "lmx-dev.c"
            app_parts = ("main.lm2", "data.lm2", "spec.lm2", "status.lm2", "pipeline.lm2", "sandbox.lm2",
                         "runner.lm2", "run_files.lm2", "diagnostics.lm2", "incidents.lm2")
            for name in app_parts:
                shutil.copyfile(SOURCE / name, temp / name)
            subprocess.run([
                str(args.frontend.resolve()), "0", "entry", "0", "--",
                "--library", "--machine", "dev_main", "--machine", "dev_serve_worker", "--header", str(header),
                *(str(temp / name) for name in app_parts),
                *(str(TOOLS / name) for name in PARTS), str(unicode_source),
                "l2src/convert.lm2", "l2src/primitive.lm2", str(l1),
            ], cwd=stage_src, check=True)
            backend = str(args.backend.resolve())
            l1_command = [backend, "--unit-root", str(temp)]
            subprocess.run([*l1_command, types.name, "lmx-dev-types.lm1.h"], cwd=temp, check=True)
            subprocess.run([*l1_command, header.name, "lmx-dev.lm1.h"], cwd=temp, check=True)
            subprocess.run([*l1_command, l1.name, generated.name], cwd=temp, check=True)
            binary = temp / out.name
            obj = temp / "lmx-dev.o"
            subprocess.run([
                args.cc, "-std=gnu11", "-O2", "-Werror=implicit-function-declaration",
                "-Werror=incompatible-pointer-types", "-c", str(generated), "-o", str(obj),
            ], cwd=temp, check=True)
            subprocess.run([
                args.cxx, "-std=c++17", "-O2", "-pthread",
                *(["-static", "-municode"] if os.name == "nt" else []),
                str(obj), str(SOURCE / "platform.cpp"), "-o", str(binary),
            ], cwd=temp, check=True)
            os.replace(binary, out)
    finally:
        owner.unlink(missing_ok=True)
        lock.rmdir()
    print(out)


if __name__ == "__main__":
    try:
        run()
    except subprocess.CalledProcessError as error:
        raise SystemExit(f"{Path(error.cmd[0]).name} failed with exit {error.returncode}") from None

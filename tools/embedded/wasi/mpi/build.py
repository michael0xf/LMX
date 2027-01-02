"""Build the project's PnetCDF C sources for local, two-rank WASI programs."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import hashlib
import os
import runpy
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
COMMON = HERE.parents[2] / "full/pnetcdf"
shared = runpy.run_path(str(COMMON/"prepare.py"))
VENDOR = shared["VENDOR"]
SRC = VENDOR / "src"
ZIG = os.environ.get("ZIG", "zig")


def build(abi, work):
    out = abi / "mpi"
    out.mkdir(parents=True, exist_ok=True)
    files = shared["sources"](work, "wasm32-wasi")
    flags = [ZIG, "cc", "-target", "wasm32-wasi", "-std=gnu11", "-Oz", "-fno-lto", "-DHAVE_CONFIG_H",
             "-I", COMMON, "-I", work, "-I", SRC / "include", "-I", SRC / "drivers/include",
             "-I", SRC / "drivers/ncmpio", "-I", SRC / "drivers/common",
             f"-ffile-prefix-map={work}=.", f"-ffile-prefix-map={VENDOR}=pnetcdf"]

    def compile_one(source):
        target = work / source.with_suffix(".o").name
        subprocess.run([*flags, "-c", source, "-o", target], check=True)
        return target

    with ThreadPoolExecutor(max_workers=min(4, os.cpu_count() or 1)) as pool:
        objects = list(pool.map(compile_one, files))
    # Ship the same communicator implementation used by the reactor.
    objects.append(compile_one(COMMON / "runtime.c"))
    archive = work / "libpnetcdf.a"
    subprocess.run([ZIG, "ar", "rcs", archive, *objects], check=True)
    shutil.copyfile(archive, abi / archive.name)
    symbols = runpy.run_path(str(HERE.parent/'build.py'))['symbols']
    exports = sorted(s for s in symbols(archive) if s.startswith(('ncmpi_', 'lmx_')))
    module = out / "pnetcdf.wasm"
    subprocess.run([*flags, "-mexec-model=reactor", "-Wl,--export=malloc", "-Wl,--export=free",
                    *["-Wl,--export="+s for s in exports], archive, "-o", module], check=True)
    (out / "pnetcdf.sha256").write_text(hashlib.sha256(module.read_bytes()).hexdigest() + "\n")
    for name in ("index.mjs", "rank.mjs", "check.mjs"):
        shutil.copyfile(HERE / name, out / name)
    shutil.copyfile(VENDOR / "COPYRIGHT", out / "PnetCDF-COPYRIGHT.txt")
    shutil.copyfile(SRC / "drivers/common/UTF8PROC_LICENSE.md", out / "UTF8PROC_LICENSE.md")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(prefix="lmx-local-mpi-") as temp:
        build(Path(sys.argv[1]).resolve(), Path(temp))

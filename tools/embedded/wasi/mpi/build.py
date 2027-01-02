"""Build the project's PnetCDF C sources for local, two-rank WASI programs."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
VENDOR = HERE.parents[3] / "third_party/lmx_c99_compact/vendor/pnetcdf"
SRC = VENDOR / "src"
ZIG = os.environ.get("ZIG", "zig")


def configure(work):
    # Target ABI is wasm32-wasi with int32 pointers and int64 file offsets.
    version = re.search(r'AC_INIT\(\[PnetCDF\], \[([^\]]+)\]', (VENDOR / "configure.ac").read_text())[1]
    major, minor, patch = version.split(".")
    props = dict(PNETCDF_VERSION=version, PNETCDF_VERSION_MAJOR=major,
                 PNETCDF_VERSION_MINOR=minor, PNETCDF_VERSION_SUB=patch,
                 PNETCDF_VERSION_PRE="", configure_input="Generated for wasm32-wasi",
                 ENABLE_ERANGE_FILL="1", ENABLE_NULL_BYTE_HEADER_PADDING="1")
    template = (SRC / "include/pnetcdf.h.in").read_text()
    (work / "pnetcdf.h").write_text(re.sub(r"@(\w+)@", lambda m: props.get(m[1], "0"), template))
    sizes = {1: "char schar signed_char uchar unsigned_char", 2: "short ushort unsigned_short unsigned_short_int",
             4: "int uint long unsigned_int float mpi_aint mpi_fint ptrdiff_t size_t",
             8: "double longlong long_long ulonglong unsigned_long_long mpi_count mpi_offset off_t"}
    have = """access dirent_h fcntl_h inttypes_h limits_h lstat open ptrdiff_t stat stdbool_h
              stddef_h stdint_h stdio_h stdlib_h strcasecmp strdup strerror strings_h string_h
              sys_stat_h sys_types_h time_h truncate unistd_h unlink _bool decl_mpi_offset
              mpi_type_size_x mpi_statuses_ignore""".split()
    config = ['#define OFFFMT "%lld"', '#define STDC_HEADERS 1']
    config += [f"#define SIZEOF_{k.upper()} {n}" for n, keys in sizes.items() for k in keys.split()]
    config += [f"#define HAVE_{k.upper()} 1" for k in have]
    config.append("#include <nctypes.h>")
    (work / "config.h").write_text("\n".join(config) + "\n")


def expand(source, target):
    with target.open("wb") as stream:
        subprocess.run(["m4", "-DPNETCDF", "-DERANGE_FILL", "-I", VENDOR / "m4", source],
                       stdout=stream, check=True)


def build(abi, work):
    out = abi / "mpi"
    out.mkdir(parents=True, exist_ok=True)
    configure(work)
    expand(SRC / "drivers/include/ncx_h.m4", work / "ncx.h")
    files = []
    for d in ("dispatchers", "drivers/common", "drivers/ncmpio"):
        directory = SRC / d
        files.extend(sorted(directory.glob("*.c")))
        for m4 in sorted(directory.glob("*.m4")):
            target = work / m4.with_suffix(".c").name
            expand(m4, target)
            files.append(target)
    flags = [ZIG, "cc", "-target", "wasm32-wasi", "-std=gnu11", "-Oz", "-fno-lto", "-DHAVE_CONFIG_H",
             "-I", HERE, "-I", work, "-I", SRC / "include", "-I", SRC / "drivers/include",
             "-I", SRC / "drivers/ncmpio", "-I", SRC / "drivers/common",
             f"-ffile-prefix-map={work}=.", f"-ffile-prefix-map={VENDOR}=pnetcdf"]

    def compile_one(source):
        target = work / source.with_suffix(".o").name
        subprocess.run([*flags, "-c", source, "-o", target], check=True)
        return target

    with ThreadPoolExecutor(max_workers=min(4, os.cpu_count() or 1)) as pool:
        objects = list(pool.map(compile_one, files))
    # Ship the same communicator implementation used by the reactor.
    objects.append(compile_one(HERE / "runtime.c"))
    archive = work / "libpnetcdf.a"
    subprocess.run([ZIG, "ar", "rcs", archive, *objects], check=True)
    shutil.copyfile(archive, abi / archive.name)
    import runpy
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

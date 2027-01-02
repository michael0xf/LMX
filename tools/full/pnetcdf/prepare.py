"""Configure local PnetCDF, then generate its dispatchers for each target ABI."""
from pathlib import Path
import re
import subprocess

VENDOR = Path(__file__).resolve().parents[3] / "third_party/lmx_c99_compact/vendor/pnetcdf"
SRC = VENDOR / "src"


def configure(work, target):
    wide = target in ('x86_64-w64-mingw32', 'linux-lp64')
    if not wide and target not in ('wasm32-wasi', 'i686-w64-mingw32', 'i586-pc-msdosdjgpp'):
        raise ValueError(target)
    windows = target.endswith('-w64-mingw32')
    version = re.search(r'AC_INIT\(\[PnetCDF\], \[([^\]]+)\]', (VENDOR / "configure.ac").read_text())[1]
    major, minor, patch = version.split(".")
    props = dict(PNETCDF_VERSION=version, PNETCDF_VERSION_MAJOR=major,
                 PNETCDF_VERSION_MINOR=minor, PNETCDF_VERSION_SUB=patch,
                 PNETCDF_VERSION_PRE="", configure_input="Generated for "+target,
                 ENABLE_ERANGE_FILL="1", ENABLE_NULL_BYTE_HEADER_PADDING="1")
    template = (SRC / "include/pnetcdf.h.in").read_text()
    if windows:
        template = template.replace('__declspec(dllimport)', '')
    (work / "pnetcdf.h").write_text(re.sub(r"@(\w+)@", lambda m: props.get(m[1], "0"), template))
    sizes = {1: "char schar signed_char uchar unsigned_char", 2: "short ushort unsigned_short unsigned_short_int",
             4: "int uint long unsigned_int float mpi_aint mpi_fint ptrdiff_t size_t",
             8: "double longlong long_long ulonglong unsigned_long_long mpi_count mpi_offset off_t"}
    if wide:
        # Win64 has LLP64, while Android and RISC-V musl have LP64.
        sizes[4] = "int uint unsigned_int float mpi_fint" + (" long" if windows else "")
        sizes[8] += " mpi_aint ptrdiff_t size_t" + ("" if windows else " long")
    if target == 'i586-pc-msdosdjgpp':
        sizes[8] = sizes[8].removesuffix(' off_t')
        sizes[4] += ' off_t'
    have = """access dirent_h fcntl_h inttypes_h limits_h lstat open ptrdiff_t stat stdbool_h
              stddef_h stdint_h stdio_h stdlib_h strcasecmp strdup strerror strings_h string_h
              sys_stat_h sys_types_h time_h truncate unistd_h unlink _bool decl_mpi_offset
              mpi_type_size_x mpi_statuses_ignore""".split()
    if windows:
        have.remove("lstat")
    config = ['#define OFFFMT "%lld"', '#define STDC_HEADERS 1']
    config += [f"#define SIZEOF_{k.upper()} {n}" for n, keys in sizes.items() for k in keys.split()]
    config += [f"#define HAVE_{k.upper()} 1" for k in have]
    config.append("#include <nctypes.h>")
    (work / "config.h").write_text("\n".join(config) + "\n")


def expand(source, target):
    with target.open("wb") as stream:
        subprocess.run(["m4", "-DPNETCDF", "-DERANGE_FILL", "-I", VENDOR / "m4", source],
                       stdout=stream, check=True)


def sources(work, target):
    configure(work, target)
    expand(SRC / "drivers/include/ncx_h.m4", work / "ncx.h")
    files = []
    for d in ("dispatchers", "drivers/common", "drivers/ncmpio"):
        directory = SRC / d
        files.extend(sorted(directory.glob("*.c")))
        for m4 in sorted(directory.glob("*.m4")):
            unit = work / m4.with_suffix(".c").name
            expand(m4, unit)
            files.append(unit)
    return files

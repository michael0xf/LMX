"""Tracked LMX sources shared by release packagers. No host runtimes or build cache."""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import re
import subprocess
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[2]
KERNEL = "lmx-dev/kernel-3"
LIBS = "lmx-dev/libraries"
MAP = "docs/com.mtk.map"
PORT = "dev/k3-work/astra-web/x86"


def tracked(*roots):
    paths = subprocess.check_output(
        ["git", "ls-files", "-z", "--", *roots], cwd=ROOT).decode().split("\0")
    for name in sorted(filter(None, paths)):
        path = ROOT / name
        if path.is_symlink() or not path.is_file():
            raise ValueError(f"Expected a tracked regular file: {name}")
        yield name, path


def source_files(*, full, dos=False, recipe=None):
    """Return a usable component tree. DOS aliases preserve Tool's lexical order."""
    files, rows = {}, []
    components = list(tracked(KERNEL + "/kernel"))
    if not components:
        raise ValueError("No LMX kernel components")
    for i, (name, path) in enumerate(components):
        if path.suffix not in (".lm2", ".lm3", ".lmx"):
            raise ValueError(f"Review new kernel component {name}")
        leaf = f"k{i:07d}{path.suffix}" if dos else path.name
        dest = "SRC/kernel/" + leaf
        data = files[dest] = path.read_bytes()
        rows.append(f"{sha256(data).hexdigest()}\t{dest}\t{name}")
    files["SRC/tool.lm2"] = (ROOT / KERNEL / "tool-program.lm2").read_bytes()
    files["SRC/recipe.lm2"] = recipe or (ROOT / KERNEL / "recipe.lm2").read_bytes()
    def index(entries):
        return ("SHA256\tfile\tsource\r\n" + "\r\n".join(entries) + "\r\n").encode()

    files["SRC/FILES.TSV"] = index(rows)
    if full:
        rows = []
        # Keep every LMX module accessible even on a short-name FAT volume.
        libraries = [(name, path) for name, path in tracked(LIBS)
                     if path.suffix in (".lm2", ".lm3", ".lmx")
                     and "tests" not in path.parts]
        for i, (name, path) in enumerate(libraries):
            module = path.relative_to(ROOT / LIBS).as_posix()
            if dos:
                module = f"m{i:07d}{path.suffix}"
            dest = "MODULES/" + module
            data = files[dest] = path.read_bytes()
            rows.append(f"{sha256(data).hexdigest()}\t{dest}\t{name}")
        if not libraries:
            raise ValueError("Missing LMX modules")
        files["SOURCE.ZIP"] = developer_sources()
        files["MODULES/FILES.TSV"] = index(rows)
    return files


def developer_sources():
    """Original long names and module boundaries for the development host."""
    roots = ["LICENSE", KERNEL + "/kernel", KERNEL + "/recipe.lm2",
             KERNEL + "/tool-program.lm2", KERNEL + "/README.md", LIBS,
             "tools/lmx_dev", "tools/platforms", "html/c-api", PORT,
             MAP + "/lmx_commander", MAP + "/http", "docs/runtime_server/native",
             "docs/runtime_server/src/text_api.lmx"]
    extensions = set((".lm2 .lm3 .lmx .h .c .cpp .hpp .inc .def .defines .sources "
                      ".sh .cmd .bat .py .md .txt .pub .exports .map .tsv .sql "
                      ".pas .f90 .js .ts .java .kt .rs .go .php .rb .lua .cs .vb "
                      ".csproj .vbproj .ps1 .jl .zig .asm .s .mk .cmake").split())
    data = BytesIO()
    with ZipFile(data, "w") as archive:
        for name, path in tracked(*roots):
            if (path.suffix.lower() not in extensions
                    and path.name not in ("LICENSE", "Makefile", "CMakeLists.txt")):
                continue
            if "android" in name.split("/") or re.search(r"/(?:build|__pycache__|node_modules)/", name):
                continue
            info = ZipInfo(name)
            info.external_attr = (0o100755 if path.suffix == ".sh" else 0o100644) << 16
            archive.writestr(info, path.read_bytes(), ZIP_DEFLATED, compresslevel=6)
    return data.getvalue()

"""Tracked LMX sources shared by release packagers. No host runtimes or build cache."""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import re
import subprocess
import runpy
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

    def include(original, dest):
        if dest in files:
            raise ValueError("Duplicate source " + dest)
        data = files[dest] = (ROOT / original).read_bytes()
        rows.append(f"{sha256(data).hexdigest()}\t{dest}\t{original}")

    # Keep the verified bootstrap tree distinct from the working kernel.
    # On plain FAT both the folder names and the component order matter.
    include(KERNEL + "/recipe.lm2", "SRC/native.lm2")
    rows.append(f"{sha256(files['SRC/tool.lm2']).hexdigest()}\tSRC/tool.lm2\t{KERNEL}/tool-program.lm2")
    prefix = "SRC/verified/"
    recipe_path = "src/tool/recipe.lm2"
    original = (ROOT / recipe_path).read_text()
    dirs = re.search(r"^    components: (.+)$", original, re.M).group(1).split()
    aliases = {name: f"part{i:04d}" for i, name in enumerate(dirs)}
    verified = list(tracked("src/kernel"))
    if set(path.parent.name for _, path in verified) != set(dirs):
        raise ValueError("Bootstrap recipe and kernel folders differ")
    for i, (name, path) in enumerate(verified):
        if path.suffix not in (".lm2", ".lm3", ".lmx") or len(Path(name).parts) != 4:
            raise ValueError("Review verified kernel component " + name)
        group = path.parent.name
        leaf = (aliases[group] + f"/s{i:07d}{path.suffix}" if dos
                else group + "/" + path.name)
        include(name, prefix + "kernel/" + leaf)
    include("src/tool/tool-program.lm2", prefix + "tool/" + ("tool.lm2" if dos else "tool-program.lm2"))
    if dos:
        include(recipe_path, prefix + "tool/origin.lm2")
        files[prefix + "tool/recipe.lm2"] = re.sub(
            r"^    components: .+$", "    components: " + " ".join(aliases.values()),
            original, flags=re.M).encode()
    else:
        include(recipe_path, prefix + "tool/recipe.lm2")
    files["SRC/FILES.TSV"] = index(rows)
    if full:
        rows = []
        # Keep every LMX module accessible even on a short-name FAT volume.
        exporter = runpy.run_path(str(ROOT / "tools/platforms/lmx-sources.py"))
        libraries = [(name, path) for name, path in tracked(LIBS) if exporter["is_source"](name)]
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
    """Retain original long source names for the legacy 8.3 kits."""
    export = runpy.run_path(str(ROOT / "tools/platforms/lmx-sources.py"))
    data = BytesIO()
    with ZipFile(data, "w") as archive:
        for name, body in export["sources"]():
            info = ZipInfo(name)
            info.external_attr = 0o100644 << 16
            archive.writestr(info, body, ZIP_DEFLATED, compresslevel=6)
    return data.getvalue()

"""Tracked LMX sources shared by release packagers. No host runtimes or build cache."""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import re
import subprocess
import runpy
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[2]
LIBS = "lmx-dev/libraries"
PORT = ROOT / "dev/k3-work/astra-web/x86"


def tracked(*roots):
    paths = subprocess.check_output(
        ["git", "ls-files", "-z", "--", *roots], cwd=ROOT).decode().split("\0")
    for name in sorted(filter(None, paths)):
        path = ROOT / name
        if path.is_symlink() or not path.is_file():
            raise ValueError(f"Expected a tracked regular file: {name}")
        yield name, path


def stage_kernel(dest, *, host=False):
    """Use the same src inputs for the host, cross-build and guest."""
    kernel = dest / "kernel"
    kernel.mkdir(parents=True)
    recipe = (ROOT / "src/tool/recipe.lm2").read_text()
    parts = re.search(r"^    components: (.+)$", recipe, re.M).group(1).split()
    components = list(tracked("src/kernel"))
    if {path.parent.name for _, path in components} != set(parts):
        raise ValueError("Bootstrap recipe and kernel folders differ")
    original = {}
    for name, path in components:
        if path.suffix not in (".lm2", ".lm3", ".lmx") or len(Path(name).parts) != 4:
            raise ValueError(f"Review new kernel component {name}")
        # Tool reads a flat directory in lexical order. Reject name collisions.
        with (kernel / path.name).open("xb") as output:
            output.write(path.read_bytes())
        original[path.name] = name
    recipe = re.sub(r"^    components: .+$", "    components: kernel", recipe, flags=re.M)
    if not host:
        recipe = recipe[recipe.index("\nrecipe:\n") + 1:recipe.index("\n    targets:\n") + 1]
        recipe += (PORT / "targets.lm2").read_text() + "    checks:\n"
    (dest / "recipe.lm2").write_text(recipe)
    (dest / "tool.lm2").write_bytes((ROOT / "src/tool/tool-program.lm2").read_bytes())
    return original


def source_files(*, full, dos=False, recipe=None):
    """Ship the exact Tool inputs. FAT aliases preserve lexical file order."""
    files, rows = {}, []

    def index(entries):
        return ("SHA256\tfile\tsource\r\n" + "\r\n".join(entries) + "\r\n").encode()

    def include(path, dest, name):
        data = files[dest] = path.read_bytes()
        rows.append(f"{sha256(data).hexdigest()}\t{dest}\t{name}")

    with TemporaryDirectory() as folder:
        root = Path(folder)
        original = stage_kernel(root)
        for i, leaf in enumerate(sorted(original)):
            path = root / "kernel" / leaf
            name = f"k{i:07d}{path.suffix}" if dos else leaf
            include(path, "SRC/kernel/" + name, original[leaf])
        include(root / "tool.lm2", "SRC/tool.lm2", "src/tool/tool-program.lm2")
        include(root / "recipe.lm2", "SRC/recipe.lm2", "src/tool/recipe.lm2")
        if recipe is not None and files["SRC/recipe.lm2"] != recipe:
            raise ValueError("The packaged recipe differs from the cross-build")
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
            include(path, "MODULES/" + module, name)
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


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dest", type=Path)
    parser.add_argument("--host", action="store_true")
    args = parser.parse_args()
    stage_kernel(args.dest, host=args.host)

#!/usr/bin/env python3
"""Stage the readable LMX source tree in OUTPUT from the repository root."""
import argparse
from hashlib import sha256
from pathlib import Path
import subprocess
import runpy

KERNEL = ("LICENSE", "src/kernel", "src/tool")
EXPORT = runpy.run_path(str(Path(__file__).with_name("lmx-sources.py")))
STARTER = tuple(EXPORT["starter"]())
TEXT = set(EXPORT["SUFFIXES"]) | {".md"}


def sources(roots):
    # Android also builds in a clean "git archive" directory with no index.
    if Path(".git").exists():
        names = subprocess.check_output(["git", "ls-files", "-z", "--", *roots])
        paths = (Path(p) for p in names.decode("utf-8").split("\0") if p)
    else:
        paths = (p for root in map(Path, roots)
                 for p in (root.rglob("*") if root.is_dir() else [root]) if p.is_file())
    selected = []
    for p in paths:
        if any(s.startswith(".") or s in ("build", "__pycache__", "node_modules",
                                          "jniLibs", "assets") for s in p.parts):
            continue
        if p.suffix.lower() not in TEXT and p.name not in ("LICENSE", "gradlew", "Makefile"):
            continue
        if p.is_symlink() or not p.is_file():
            raise ValueError(f"Missing regular source file {p}")
        selected.append(p)
    return sorted(selected, key=Path.as_posix)


def check(paths, full):
    names = {p.as_posix() for p in paths}
    required = {s for s in KERNEL if Path(s).suffix or s == "LICENSE"}
    extra = {name for name in names if name != "LICENSE" and not EXPORT["is_source"](name)}
    if extra:
        raise ValueError(f"Unexpected release sources: {sorted(extra)}")
    required.update(STARTER)
    required.update({"src/tool/recipe.lm2", "src/tool/tool-program.lm2"})
    tree = {p.name for p in paths if p.parent.parent == Path("src/kernel")}
    if "arena.lm2" not in tree or "tool.lm2" not in tree:
        raise ValueError("Missing kernel source tree")
    if full:
        required.update({
            "lmx-dev/libraries/install/install.lm2",
            "lmx-dev/libraries/api/table.lm2",
            "docs/com.mtk.map/http/network/program.lm2", "docs/com.mtk.map/http/network/mcp/program.lm2",
            "docs/com.mtk.map/lmx_commander/native/window.lm2",
            "docs/com.mtk.map/lmx_commander/native/gui/device.lm2",
            "docs/com.mtk.map/lmx_commander/native/player/player.lm2",
            "docs/runtime_server/native/program.lm2", "docs/runtime_server/src/text_api.lmx",
        })
    if required - names:
        raise ValueError("Missing source files " + ", ".join(sorted(required - names)))


def readme(full):
    text = """# LMX

Ядро для самосборки находится в `src/kernel`, рецепт и программа Tool — в
`src/tool`. В `FILES.TSV` указаны SHA-256 файлов. Сохраняйте графы LMX
вместе с исполняемыми файлами и библиотеками. Встроенные проверки `test`
входят в тот же граф. Модули загрузчика находятся в `lmx-dev/libraries`.

Rebuild the kernel from `src/kernel` with the recipe and Tool program in
`src/tool`. File hashes are listed in `FILES.TSV`. Keep LMX graphs with
their binaries and libraries, including inline `test` declarations.
The loader modules are in `lmx-dev/libraries`.
"""
    if full:
        text += """
В `docs` находятся модули приложений, включая Commander.
Application modules, including Commander, are in `docs`.
"""
    return text.encode("utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--full", action="store_true")
    args = parser.parse_args()
    out = args.output
    if out.is_symlink() or (out.exists() and any(out.iterdir())):
        parser.error(f"Expected an empty output directory, got {out}")
    out.mkdir(parents=True, exist_ok=True)
    rows = ["SHA256\tfile"]
    if args.full:
        EXPORT["export"](out)
        (out / "LICENSE").write_bytes(Path("LICENSE").read_bytes())
        paths = sorted((p.relative_to(out) for p in out.rglob("*") if p.is_file()),
                       key=Path.as_posix)
    else:
        paths = sources(KERNEL + STARTER)
        for path in paths:
            data = path.read_bytes()
            if b"\0" in data:
                raise ValueError(f"Binary file in source tree {path}")
            data.decode("utf-8")
            target = out / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
            target.chmod(0o755 if path.stat().st_mode & 0o111 else 0o644)
    check(paths, args.full)
    for path in paths:
        rows.append(f"{sha256((out / path).read_bytes()).hexdigest()}\t{path.as_posix()}")
    (out / "FILES.TSV").write_bytes(("\n".join(rows) + "\n").encode("utf-8"))
    (out / "README.md").write_bytes(readme(args.full))
    print(f"LMX sources in {out}, {len(paths)} files")


if __name__ == "__main__":
    main()

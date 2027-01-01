#!/usr/bin/env python3
"""Stage the readable LMX source tree in OUTPUT from the repository root."""
import argparse
from hashlib import sha256
from pathlib import Path
import subprocess
import runpy

K3 = "lmx-dev/kernel-3"
KERNEL = (
    "LICENSE", "src/README.md", "src/kernel", "src/tool", K3 + "/kernel",
    K3 + "/recipe.lm2", K3 + "/tool-program.lm2",
)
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
    if full:
        required.discard("src/README.md")
    required.update(STARTER)
    required.update({"src/tool/recipe.lm2", "src/tool/tool-program.lm2"})
    flat = {p.name for p in paths if p.parent == Path(K3, "kernel")}
    tree = {p.name for p in paths if p.parent.parent == Path("src/kernel")}
    if "arena.lm2" not in tree or "tool.lm2" not in tree or not flat:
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


def readme(full, mac):
    text = """# LMX

В `src/kernel` лежат исходные тексты проверенной самосборки, в `src/tool`
её рецепт и программа Tool. В `lmx-dev/kernel-3` сохранена рабочая версия
ядра с собственным рецептом. В `FILES.TSV` указаны SHA-256 исходных файлов.

The verified kernel is in `src/kernel`, with its build recipe and Tool
program in `src/tool`. The development tree in `lmx-dev/kernel-3` has
its own recipe. Keep the two layouts separate. File hashes are in `FILES.TSV`.
"""
    if mac:
        text += """
Сборка macOS использует рабочую версию ядра из `lmx-dev/kernel-3`.
The macOS build uses the development tree in `lmx-dev/kernel-3`.
"""
    text += """
Файлы LMX задают граф программы. Оставляйте их вместе с исполняемыми
файлами и библиотеками. Проверки `test` входят в тот же граф.
Загрузчик и его модули лежат в `lmx-dev/libraries`. В Full там же
находятся остальные модули, а в `docs` — приложения.

LMX files describe the program graph. Keep them together with the native
images. Inline `test` declarations are part of the same graph. Both kits
provide the loader modules in `lmx-dev/libraries`. Full adds the other
modules there and the applications under `docs`.
"""
    return text.encode("utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--full", action="store_true")
    parser.add_argument("--mac", action="store_true")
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
    (out / "README.md").write_bytes(readme(args.full, args.mac))
    print(f"LMX sources in {out}, {len(paths)} files")


if __name__ == "__main__":
    main()

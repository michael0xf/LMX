#!/usr/bin/env python3
"""Stage the readable LMX source tree in OUTPUT from the repository root."""
import argparse
from hashlib import sha256
from pathlib import Path
import subprocess

K3 = "lmx-dev/kernel-3"
LIB = "lmx-dev/libraries"
MAP = "docs/com.mtk.map"
# Union of the LMX source packages in install/prepare.sh, including the
# separately packaged window, player, MCP server and runtime server.
MODULES = (
    LIB, "html/c-api", MAP + "/http", MAP + "/lmx_commander",
    "docs/runtime_server/native", "docs/runtime_server/src/text_api.lmx",
)
KERNEL = (
    "LICENSE", "src/README.md", "src/kernel", "src/tool", K3 + "/kernel",
    K3 + "/recipe.lm2", K3 + "/tool-program.lm2",
)
FULL = (
    "seed/README.md", "seed/linux/lmx.c", "seed/linux/lmx.lmx", "seed/linux/lmx.build",
    "tools/build_from_seed.sh", "tools/lmx_dev/about.sh", "tools/lmx_dev/tool_main.c",
    "tools/lmx_dev/target_row.sh", "tools/lmx_dev/packages.sh",
    "tools/lmx_dev/prepare_program.sh", "tools/lmx_dev/catalogue.py",
)
TEXT = set("""
.lm1 .lm2 .lm3 .lmx .build .rows .defines .sources .pub .h .c .cpp .hpp
.inc .def .map .modulemap .m .in .sh .cmd .bat .awk .sed .patch .py .md
.txt .tsv .sql .toml .yaml .json .jsonl .xml .gradle .properties .pas .f90
.js .mjs .ts .java .kt .rs .go .mod .php .rb .lua .cs .vb .csproj .vbproj
.ps1 .jl .zig .swift .dart .asm .s .mk .cmake
""".split())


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
    required.update({"src/tool/recipe.lm2", "src/tool/tool-program.lm2"})
    flat = {p.name for p in paths if p.parent == Path(K3, "kernel")}
    tree = {p.name for p in paths if p.parent.parent == Path("src/kernel")}
    if "arena.lm2" not in tree or "tool.lm2" not in tree or not flat:
        raise ValueError("Missing kernel source tree")
    if full:
        required.update(FULL)
        required.update({
            LIB + "/install/install.lm2", LIB + "/install/prepare.sh",
            LIB + "/api/table.lm2", LIB + "/sljit/sljit.defines", "html/c-api/lmx.h",
            MAP + "/http/network/program.lm2", MAP + "/http/network/mcp/program.lm2",
            MAP + "/lmx_commander/native/window.lm2",
            MAP + "/lmx_commander/native/gui/device.lm2",
            MAP + "/lmx_commander/native/player/player.lm2",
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
    if full:
        text += """
## Tool

Для пересборки и проверки Tool на Linux x86-64 или WSL запустите из этого
каталога следующие команды с установленным GCC. В конце должна появиться
строка `SEED REPRODUCES ITSELF`. Новый Tool будет в `build/seed/2/lmx`.

To rebuild and verify Tool on Linux x86-64 or WSL, run these commands
here with GCC installed. Use a fresh output directory for each build.

```sh
ulimit -s 65536
CC=gcc sh tools/build_from_seed.sh
```

Модули LMX находятся в `lmx-dev/libraries`, исходники приложений и серверов
в `docs/com.mtk.map` и `docs/runtime_server`. Для сборки приложений могут
понадобиться внешние библиотеки и инструменты из описаний модулей.

LMX modules are in `lmx-dev/libraries`. Applications and servers are in
`docs/com.mtk.map` and `docs/runtime_server`. Building these can require
third-party libraries and tools listed in the module documentation.
"""
    else:
        text += """
Материалы для пересборки Tool входят в Full.
Full includes the bootstrap files and scripts for rebuilding Tool.
"""
    return text.encode("utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--full", action="store_true")
    parser.add_argument("--mac", action="store_true")
    args = parser.parse_args()
    paths = sources(KERNEL + (FULL + MODULES if args.full else ()))
    check(paths, args.full)
    out = args.output
    if out.is_symlink() or (out.exists() and any(out.iterdir())):
        parser.error(f"Expected an empty output directory, got {out}")
    out.mkdir(parents=True, exist_ok=True)
    rows = ["SHA256\tfile"]
    for path in paths:
        data = path.read_bytes()
        if b"\0" in data:
            raise ValueError(f"Binary file in source tree {path}")
        data.decode("utf-8")
        target = out / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        target.chmod(0o755 if path.stat().st_mode & 0o111 else 0o644)
        rows.append(f"{sha256(data).hexdigest()}\t{path.as_posix()}")
    (out / "FILES.TSV").write_bytes(("\n".join(rows) + "\n").encode("utf-8"))
    (out / "README.md").write_bytes(readme(args.full, args.mac))
    print(f"LMX sources in {out}, {len(paths)} files")


if __name__ == "__main__":
    main()

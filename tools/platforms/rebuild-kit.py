#!/usr/bin/env python3
"""Verify a desktop LMX Full kit with Python 3.10+.

Run python3 rebuild-kit.py FULL_ROOT, where FULL_ROOT contains LMX-Tool,
core and abi. By default the signed LMX catalogue supplies GCC on Linux
and Windows, Clang on macOS. --cc PATH selects an existing compiler instead.
The temporary module profile, compiler and build products are discarded.
"""

import argparse
import os
from pathlib import Path
import platform
import re
import subprocess
import sys
import tempfile

WINDOWS = sys.platform == "win32"
MAC = sys.platform == "darwin"
EXE = ".exe" if WINDOWS else ""
LIB = "lmx.dll" if WINDOWS else "liblmx.dylib" if MAC else "liblmx.so"


def run(args, cwd, env, expected=0):
    print("+", *args, flush=True)
    p = subprocess.run(args, cwd=cwd, env=env, timeout=1800, stdout=subprocess.PIPE,
                       stderr=subprocess.STDOUT, encoding="utf-8", errors="replace")
    if p.stdout:
        print(p.stdout, flush=True)
    if p.returncode != expected:
        raise RuntimeError(f"{args[0]} returned {p.returncode}, expected {expected}")
    return p.stdout


def install(cli, root, env, source):
    target = {
        ("linux", "x86_64"): "linux-x86_64-gnu",
        ("darwin", "arm64"): "macos-arm64",
        ("darwin", "x86_64"): "macos-x86_64",
        ("win32", "amd64"): "windows-x86_64",
        ("win32", "x86_64"): "windows-x86_64",
    }[sys.platform, platform.machine().lower()]
    name = "clang" if MAC else "gcc"
    listing = run([cli, "install", "list", *source, "--yes"], root, env)
    versions = re.findall(rf"^{name}\s+([A-Za-z0-9.+_-]+)\s+tool\s+{re.escape(target)}\s", listing, re.M)
    if len(versions) != 1:
        raise RuntimeError(f"Expected one {name} in the signed catalogue for {target}: {versions}")
    version = versions[0]
    output = run([cli, "install", "add", name, version, *source, "--yes"], root, env)
    prefix = f"Installed {name} {version} at "
    paths = [line[len(prefix):] for line in output.splitlines() if line.startswith(prefix)]
    if len(paths) != 1:
        raise RuntimeError(f"Missing installed compiler path for {name}")
    entry = Path(paths[0]).resolve(strict=True)
    folder = root / "data" / "modules" / f"{name}@{version}"
    if not entry.is_file() or not entry.is_relative_to(folder):
        raise RuntimeError(f"Unexpected compiler location {entry}")
    if not re.fullmatch("[0-9a-f]{64}", (folder / ".lmx-installed").read_text("ascii").strip()):
        raise RuntimeError(f"Bad module receipt in {folder}")
    return entry


def rebuild(kit, cc, root, env):
    core = kit / "core"
    original = kit / "LMX-Tool"
    tool = original / ("lmx" + EXE)
    graph = (original / "lmx.lmx").read_bytes()
    if graph == (Path(__file__).resolve().parents[2] / "seed/linux/lmx.lmx").read_bytes():
        src = core / "src"
        recipe, components, program = src / "tool/recipe.lm2", src / "kernel", src / "tool/tool-program.lm2"
    else:
        src = core / "lmx-dev/kernel-3"
        recipe, components, program = src / "recipe.lm2", src, src / "tool-program.lm2"

    env = dict(env, PATH=str(cc.parent) + os.pathsep + env["PATH"])
    run([cc, "--version"], root, env)
    product = root / "tool"
    product.mkdir()
    run([tool, recipe, components, program, product], root, env)
    if (product / "lmx.lmx").read_bytes() != graph:
        raise RuntimeError("Rebuilt Tool graph differs from the shipped graph")

    # Use the generated target settings. Keep GCC and Clang version-specific
    # warnings visible without treating newer diagnostics as syntax errors.
    settings = dict(row.split("=", 1) for row in (product / "lmx.build").read_text("ascii").splitlines())
    target = "win" if WINDOWS else "mac" if MAC else "default"
    flags = [s for s in settings[target + ".switches"].split() if s != "-Werror"]
    libs = ["-l" + s for s in settings[target + ".libraries"].split()]
    if MAC:
        sdk = run(["xcrun", "--sdk", "macosx", "--show-sdk-path"], root, env).strip()
        flags.extend(["-D_DARWIN_C_SOURCE", "-isysroot", sdk, "-Wl,-stack_size,0x4000000"])

    def compile_c(folder):
        binary = folder / ("lmx" + EXE)
        run([cc, "-std=gnu11", "-O0", *flags, folder / "lmx.c", "-o", binary, *libs], root, env)
        return binary

    rebuilt = compile_c(product)
    # Start the newly built translator and reproduce the original graph.
    replay = root / "replay"
    replay.mkdir()
    run([rebuilt, recipe, components, program, replay], root, env)
    if (replay / "lmx.lmx").read_bytes() != graph:
        raise RuntimeError("Restarted Tool produced a different graph")
    if not (core / "lmx-dev/libraries/toy/toy.lm2").is_file():
        print("PASS: Compact Tool rebuilt its own graph twice")
        return
    # Execute a fresh program with a module supplied by Full.
    recipe = root / "recipe.lm2"
    recipe.write_bytes(b'recipe:\n    start: compact\n    packages: toy\n    product: "lmx.c"\n    checks:\n')
    program = root / "program.lm2"
    program.write_bytes(b"toy.base + toy.decimal\\half\\of(4)\n")
    sample = root / "sample"
    sample.mkdir()
    run([rebuilt, recipe, core / "lmx-dev/libraries", program, sample], root, env)
    run([compile_c(sample)], root, env, expected=42)
    print("PASS: rebuilt Tool reproduced its graph and compiled the toy program, exit 42")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("full_root", type=Path)
    opts = parser.add_mutually_exclusive_group()
    opts.add_argument("--cc", type=Path, help="path to a local C compiler")
    opts.add_argument("--from", dest="mirror", type=Path, help="local signed catalogue and archive mirror")
    args = parser.parse_args()
    kit = args.full_root.resolve(strict=True)
    abi = kit / "abi" if (kit / "abi").is_dir() else kit
    cli = (abi / ("lmx-cli" + EXE)).resolve(strict=True)
    library = (abi / LIB).resolve(strict=True)
    if sys.platform == "linux":
        import resource
        soft, hard = resource.getrlimit(resource.RLIMIT_STACK)
        if 0 < soft < 64 << 20:
            resource.setrlimit(resource.RLIMIT_STACK, (min(64 << 20, hard) if hard > 0 else 64 << 20, hard))
    with tempfile.TemporaryDirectory(prefix="lmx-rebuild-") as tmp:
        root = Path(tmp).resolve()
        env = dict(os.environ, LMX_APP_DIR=str(root), LMX_LIBRARY=str(library))
        for key in ("LD_LIBRARY_PATH", "DYLD_LIBRARY_PATH", "DYLD_FALLBACK_LIBRARY_PATH",
                    "GCC_EXEC_PREFIX", "COMPILER_PATH", "LIBRARY_PATH", "CPATH", "C_INCLUDE_PATH"):
            env.pop(key, None)
        run([cli, "check"], root, env)
        if args.cc:
            cc = args.cc.resolve(strict=True)
        else:
            source = ["--from", args.mirror.resolve(strict=True)] if args.mirror else ["--online"]
            cc = install(cli, root, env, source)
        rebuild(kit, cc, root, env)


if __name__ == "__main__":
    main()

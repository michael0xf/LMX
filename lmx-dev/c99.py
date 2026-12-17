"""Build a program emitted by LMX for a native host, cross target or MIR."""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import platform
import shlex
import shutil
import subprocess
import sys
import tempfile
from typing import NamedTuple


class Compiler(NamedTuple):
    driver: str
    family: str
    prefix: tuple[str, ...]


ZIG_TARGETS = {
    "windows-x86_64": "x86_64-windows-gnu",
    "linux-x86_64": "x86_64-linux-musl",
    "linux-arm64": "aarch64-linux-musl",
    "macos-x86_64": "x86_64-macos",
    "macos-arm64": "aarch64-macos",
    "riscv64-linux": "riscv64-linux-musl",
    "wasm32-wasi": "wasm32-wasi",
}
ANDROID_TARGETS = {"android-arm64": "aarch64", "android-x86_64": "x86_64"}
PROFILES = ("fast", "small", "checked")


def tool_settings() -> dict:
    """Installed providers may live outside PATH. The checkout remains host independent."""
    override = os.environ.get("LMX_C99_CONFIG")
    base = os.environ.get("XDG_CONFIG_HOME")
    if not base and os.name == "nt":
        base = os.environ.get("LOCALAPPDATA")
    path = Path(override) if override else Path(base or Path.home() / ".config") / "lmx" / "c99.json"
    try:
        values = json.loads(path.read_bytes())
    except FileNotFoundError:
        if override:
            raise ValueError(f"Missing LMX_C99_CONFIG: {path}") from None
        return {}
    if not isinstance(values, dict):
        raise ValueError(f"Expected a JSON object in {path}")
    for key in ("tcc", "zig", "c2m", "android_ndk", "p5"):
        if key in values and not isinstance(values[key], str):
            raise ValueError(f"{path}: {key} must be a path")
    flags = values.get("c2m_flags", [])
    if not isinstance(flags, list) or not all(isinstance(flag, str) for flag in flags):
        raise ValueError(f"{path}: c2m_flags must be a list of arguments")
    return values


def executable(name: str) -> str:
    found = shutil.which(name)
    if not found:
        raise ValueError(f"Compiler executable not found: {name}")
    # Preserve the invoked name. Zig and several other toolchains use argv[0].
    return os.path.abspath(found)


def native_compiler(profile: str, cc: str | None = None) -> Compiler:
    if profile not in PROFILES:
        raise ValueError(f"Unknown build profile: {profile}")
    selected = cc or os.environ.get("CC")
    if not selected:
        candidates = ["clang", "gcc", "cc"]
        if profile == "fast":
            tcc = os.environ.get("LMX_TCC") or tool_settings().get("tcc")
            if tcc:
                return native_compiler(profile, tcc)
            candidates.insert(0, "tcc")
        selected = next((name for name in candidates if shutil.which(name)), None)
    if not selected:
        raise ValueError(f"No native C compiler for profile {profile}; set CC or use --cc")
    path = executable(selected)
    stem = Path(path).stem.lower()
    if stem == "zig":
        return Compiler(path, "zig", (path, "cc"))
    if stem == "tcc" or stem.endswith("-tcc"):
        family = "tcc"
    else:
        version = subprocess.run([path, "--version"], stdout=subprocess.PIPE,
                                 stderr=subprocess.STDOUT, text=True, errors="replace", timeout=15)
        banner = version.stdout.lower()
        if "clang" in banner and stem != "clang-cl":
            family = "clang"
        elif "gcc" in banner or "free software foundation" in banner:
            family = "gcc"
        elif "tiny c compiler" in banner or "tcc version" in banner:
            family = "tcc"
        else:
            raise ValueError(f"Unrecognized C99 driver: {path}")
    if family == "tcc" and profile == "checked":
        raise ValueError("The checked profile requires AddressSanitizer and UBSan; use GCC or Clang")
    return Compiler(path, family, (path,))


# -fwrapv: the rule is «The interpreter and L3 do not check an integer operation for overflow». Generated C therefore wraps, and the compiler
# may not fold a comparison such as `a + 1 > a` to true. The author, 17 December 2026: «переполнение используется в алгоритмах везде».
# The checked profile does not report the wrap as undefined behaviour: -fno-sanitize=signed-integer-overflow comes after -fsanitize.
# TinyCC does no such folding and gets no flag.
def native_flags(compiler: Compiler, profile: str) -> list[str]:
    if profile == "checked":
        if compiler.family == "tcc":
            raise ValueError("TinyCC does not implement AddressSanitizer and UBSan")
        return ["-std=c99", "-O0", "-g0", "-fsanitize=address,undefined",
                "-fno-sanitize-recover=all", "-fno-omit-frame-pointer", "-fwrapv",
                "-fno-sanitize=signed-integer-overflow"]
    if profile not in ("small", "fast"):
        raise ValueError(f"Unknown build profile: {profile}")
    if compiler.family == "tcc":
        return ["-std=c99"]
    return ["-std=c99", "-Os" if profile == "small" else "-O0", "-fwrapv"]


def android_clang(ndk: str | None) -> str:
    root = ndk or os.environ.get("ANDROID_NDK_HOME") or os.environ.get("ANDROID_NDK_ROOT") or tool_settings().get("android_ndk")
    if not root:
        raise ValueError("Set ANDROID_NDK_HOME or pass --ndk to select the Android NDK")
    hosts = {"Windows": "windows", "Darwin": "darwin", "Linux": "linux"}
    host = hosts[platform.system()]
    prebuilt = Path(root) / "toolchains" / "llvm" / "prebuilt"
    name = "clang.exe" if host == "windows" else "clang"
    for host_tools in sorted(prebuilt.glob(f"{host}-*")):
        if (host_tools / "sysroot" / "usr" / "include").is_dir() and (host_tools / "bin" / name).is_file():
            return executable(str(host_tools / "bin" / name))
    raise ValueError(f"No {host} NDK compiler and sysroot under {prebuilt}")


def command(target: str, profile: str, cc: str | None, ndk: str | None, api: int) -> list[str]:
    if target == "native":
        compiler = native_compiler(profile, cc)
        return [*compiler.prefix, *native_flags(compiler, profile)]
    if profile == "checked":
        raise ValueError("Use --target native for the executable ASan+UBSan acceptance profile")
    if target == "mir":
        settings = tool_settings()
        path = executable(cc or os.environ.get("LMX_C2M") or settings.get("c2m") or "c2m")
        flags = settings.get("c2m_flags", []) if settings.get("c2m") and Path(settings["c2m"]) == Path(path) else []
        return [path, "-c", *flags]
    if target in ANDROID_TARGETS:
        if cc:
            raise ValueError("Select the matching compiler and sysroot together using --ndk")
        if api < 21:
            raise ValueError("64-bit Android targets require API 21 or later")
        path = android_clang(ndk)
        triple = f"{ANDROID_TARGETS[target]}-linux-android{api}"
        return [path, f"--target={triple}", "-std=c99", "-Os" if profile == "small" else "-O0", "-fwrapv"]
    path = executable(cc or os.environ.get("LMX_ZIG") or tool_settings().get("zig") or "zig")
    flags = [path, "cc", "-target", ZIG_TARGETS[target], "-std=c99", "-Os" if profile == "small" else "-O0", "-fwrapv"]
    if target.startswith("linux-") or target == "riscv64-linux":
        flags.append("-static")
    if target == "riscv64-linux":
        flags += ["-mcpu=baseline_rv64+m+a+f+d+c+zicsr+zifencei", "-mabi=lp64d"]
    return flags


def lower(entry: str, modules: list[Path], target: str, translator: str | None, output: Path) -> int:
    """Resolve the entry and lower its reachable calls through the host's P5 driver."""
    p5 = translator or os.environ.get("LMX_P5") or tool_settings().get("p5")
    if not p5:
        raise ValueError("Select the host lower_case executable with --p5 or LMX_P5")
    base = Path(os.path.commonpath([module.parent for module in modules]))
    paths = [module.relative_to(base).as_posix() for module in modules]
    if any(";" in path for path in paths):
        raise ValueError("The P5 module list uses ';' as a path separator")
    if target in ("native", "mir"):
        target_os = {"Windows": "win", "Linux": "linux", "Darwin": "macos"}[platform.system()]
    elif target in ANDROID_TARGETS:
        target_os = "android"
    else:
        target_os = {"windows": "win", "linux": "linux", "macos": "macos",
                     "riscv64": "linux", "wasm32": "wasi"}[target.split("-")[0]]
    env = {**os.environ, "LMX_KERNEL_TEST_ROOT": str(base), "LMX_KERNEL_TEST_MODULES": ";".join(paths),
           "LMX_LOWER_ENTRY": entry, "LMX_LOWER_TARGET": target_os, "LMX_LOWER_OUT": str(output)}
    return subprocess.run([executable(p5)], env=env).returncode


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="first LMX module with --entry, or C generated for the target ABI")
    parser.add_argument("--entry", help="path to the LMX method selected by the P5 driver")
    parser.add_argument("--module", type=Path, action="append", default=[], help="additional LMX module in lookup order")
    parser.add_argument("--p5", help="host lower_case translator (default: LMX_P5)")
    parser.add_argument("-o", "--output", type=Path, required=True)
    parser.add_argument("--target", choices=["native", *ZIG_TARGETS, *ANDROID_TARGETS, "mir"], default="native")
    parser.add_argument("--profile", choices=PROFILES, default="fast")
    parser.add_argument("--cc", help="native compiler, Zig executable for a cross target, or c2m for MIR")
    parser.add_argument("--cflag", action="append", default=[], metavar="FLAG",
                        help="pass one compiler argument, e.g. --cflag=-I/path/to/target/headers")
    parser.add_argument("--ldflag", action="append", default=[], metavar="FLAG",
                        help="pass one linker argument after the input, e.g. --ldflag=-lm")
    parser.add_argument("--ndk", help="Android NDK root (default: ANDROID_NDK_HOME)")
    parser.add_argument("--android-api", type=int, default=21, help="minimum Android API (default: 21)")
    parser.add_argument("--wasm-memory-limit", type=int, metavar="BYTES",
                        help="cap WASI linear memory in whole 64 KiB pages; select a 64 KiB stack")
    args = parser.parse_args(argv)
    try:
        source = args.source.resolve(strict=True)
        output = args.output.absolute()
        modules = [source, *(p.resolve(strict=True) for p in args.module)]
        if any(not p.is_file() or p == output.resolve() for p in modules):
            raise ValueError("Supply input files and a distinct output path")
        if not args.entry and (args.module or args.p5 or source.suffix.lower() in (".lm2", ".lmx")):
            raise ValueError("Pass --entry to lower LMX input")
        driver = command(args.target, args.profile, args.cc, args.ndk, args.android_api)
        if args.wasm_memory_limit is not None:
            if args.target != "wasm32-wasi" or args.wasm_memory_limit < 65536:
                raise ValueError("--wasm-memory-limit requires wasm32-wasi and at least one 64 KiB page")
            limit = args.wasm_memory_limit // 65536 * 65536
            driver.append(f"-Wl,--max-memory={limit}")
        if args.target == "wasm32-wasi" and (args.profile == "small" or args.wasm_memory_limit is not None):
            driver.append("-Wl,-z,stack-size=65536")
        output.parent.mkdir(parents=True, exist_ok=True)
        # A failed or interrupted link must preserve a previously built program.
        with tempfile.TemporaryDirectory(prefix=".lmx-c99-", dir=output.parent) as temporary:
            windows_executable = args.target == "windows-x86_64" or (args.target == "native" and os.name == "nt")
            artifact = Path(temporary) / ("program.exe" if windows_executable else "program" + output.suffix)
            if args.entry:
                source = Path(temporary) / "lowered" / "program.c"
                source.parent.mkdir()
                status = lower(args.entry, modules, args.target, args.p5, source)
                if status:
                    return status
                if not source.is_file() or source.stat().st_size == 0:
                    raise ValueError("P5 completed without writing the C program")
            invocation = [*driver, *args.cflag, "-o", str(artifact), str(source), *args.ldflag]
            print(shlex.join(invocation), file=sys.stderr, flush=True)
            result = subprocess.run(invocation)
            if result.returncode:
                return result.returncode
            os.replace(artifact, output)
    except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
        parser.exit(2, f"lmx-c99: {exc}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())

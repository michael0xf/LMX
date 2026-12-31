"""Test a desktop Compact kit in a fresh, disposable module profile.

Run with Python 3.10+ and an absolute LMX_PYTHON_PROBE executable. Only
the orchestrator runs on the CI Python. The Python tests use the downloaded
interpreter and a native host that loads the downloaded CPython library.
"""
import argparse
import json
import os
from pathlib import Path
import platform
import re
import subprocess
import sys
import tempfile

WINDOWS = sys.platform == "win32"
MAC = sys.platform == "darwin"
EXT = ".exe" if WINDOWS else ""
LIB = "lmx.dll" if WINDOWS else "liblmx.dylib" if MAC else "liblmx.so"

PYTHON_CHECK = r"""
import ctypes, pathlib, sqlite3, ssl, sys
Path = pathlib.Path
kit, home, entry, library, version = sys.argv[1:]
assert sys.implementation.name == "cpython"
assert sys.flags.isolated and sys.flags.no_user_site and not sys.flags.optimize
assert sys.version.split()[0] == version, sys.version
assert Path(sys.executable).resolve() == Path(entry).resolve(), sys.executable
assert Path(sys.prefix).resolve() == Path(sys.base_prefix).resolve() == Path(home), sys.prefix
sys.path.insert(0, kit)
import lmx
assert Path(lmx.__file__).resolve().parent == Path(kit) / "lmx"
with lmx.Context(library) as ctx:
    with ctx.read("count: 0\n") as doc:
        doc["count"] = doc["count"] + 1
        assert doc.dumps().strip() == "count: 1"
        print("Hello, World!", sys.version.split()[0], doc.dumps().strip())
"""

def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def run(args, cwd, env, timeout=120):
    print("+", *args, flush=True)
    p = subprocess.run(args, cwd=cwd, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                       text=True, encoding="utf-8", errors="replace", timeout=timeout)
    print(p.stdout, end="" if p.stdout.endswith("\n") else "\n", flush=True)
    require(not p.returncode, f"{args[0]} exited {p.returncode}: {p.stdout[-900:]}")
    return p.stdout


def test_python(entry, version, kit, probe, cwd, env):
    exact = version.split("+")[0]
    minor = ".".join(exact.split(".")[:2])
    home = entry.parent if WINDOWS else entry.parent.parent
    if WINDOWS:
        library = home / ("python" + minor.replace(".", "") + ".dll")
    elif MAC:
        library = home / "lib" / f"libpython{minor}.dylib"
    else:
        library = home / "lib" / f"libpython{minor}.so.1.0"
    library = library.resolve(strict=True)
    require(library.is_relative_to(home), f"CPython library outside {home}")
    env = dict(env, PATH=str(entry.parent) + os.pathsep + env["PATH"])
    result = run([probe, library, home, minor, kit], cwd, env)
    require("Embedded LMX pages: 42" in result, "Embedded LMX update failed")
    require(f"Embedded CPython {exact} " in result, "The C host did not load the requested CPython")
    example = cwd / "check_lmx.py"
    example.write_text(PYTHON_CHECK, encoding="utf-8")
    text = run([entry, "-I", "-S", "-B", example, kit, home, entry, kit / LIB, exact], cwd, env)
    require(f"Hello, World! {exact} count: 1" in text, "Python / LMX round trip failed")


def test_compiler(entry, name, cwd, env):
    source = cwd / "hello.c"
    source.write_text('extern int puts(const char *);\n'
                      'int main(void) { puts("Hello, World!"); return 0; }\n', encoding="ascii")
    env = dict(env, PATH=str(entry.parent) + os.pathsep + env["PATH"])
    if name == "tcc":
        # The wheel carries its own support files. Compile and execute in
        # memory to avoid assuming a distribution-specific C startup path.
        support = entry.parent if WINDOWS else entry.parent.parent / "lib" / "tcc"
        require(support.is_dir(), f"Missing TinyCC support files in {support}")
        flags = ["-B" + str(support)]
        if MAC:
            sdk = run(["xcrun", "--sdk", "macosx", "--show-sdk-path"], cwd, env).strip()
            flags.append("-L" + str(Path(sdk) / "usr" / "lib"))
        elif not WINDOWS:
            flags.extend(["-L/usr/lib", "-L/usr/lib/x86_64-linux-gnu"])
        output = run([entry, *flags, "-run", source], cwd, env)
    else:
        program = cwd / ("hello" + EXT)
        run([entry, "--version"], cwd, env)
        run([entry, source, "-o", program], cwd, env)
        output = run([program], cwd, env)
    require("Hello, World!" in output.splitlines(), f"Missing greeting from {name}")


def test_one(name, version, kit, probe, root, env, cli, source):
    modules = root / "data" / "modules"
    folder = modules / f"{name}@{version}"
    require(not folder.exists(), f"Module already present: {folder}")
    add = [cli, "install", "add", name, version, *source]
    remove = [cli, "install", "remove", name, version]
    case = root / f"test-{name}-{version}"
    case.mkdir()
    preview = run(add, root, env)
    require("Add --yes to install." in preview and not folder.exists(), "Invalid add preview")
    try:
        text = run([*add, "--yes"], root, env, timeout=1200)
        prefix = f"Installed {name} {version} at "
        paths = [line[len(prefix):] for line in text.splitlines() if line.startswith(prefix)]
        require(len(paths) == 1, f"Missing installed path for {name} {version}")
        entry = Path(paths[0]).resolve(strict=True)
        require(entry.is_file() and entry.is_relative_to(folder), f"Unexpected entry {entry}")
        receipt = (folder / ".lmx-installed").read_text(encoding="ascii").strip()
        require(re.fullmatch("[0-9a-f]{64}", receipt), f"Invalid receipt for {name}")
        if name == "python":
            test_python(entry, version, kit, probe, case, env)
        else:
            test_compiler(entry, name, case, env)
    finally:
        if folder.exists():
            plan = run(remove, root, env)
            require("with --yes" in plan and folder.is_dir(), "Invalid remove preview")
            result = run([*remove, "--yes"], root, env)
            require(f"Removed {name} {version}" in result and not folder.exists(), "Removal failed")
    require(not (modules / ".busy").exists(), "Stale module lock")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kit", type=Path, help="absolute path to the extracted LMX-Embedded folder")
    parser.add_argument("--from", dest="mirror", type=Path, help="use a local module mirror instead of HTTPS")
    args = parser.parse_args()
    if not args.kit.is_absolute():
        parser.error("Expected an absolute path to LMX-Embedded")
    kit = args.kit.resolve(strict=True)
    cli = kit / ("lmx-cli" + EXT)
    probe = Path(os.environ.get("LMX_PYTHON_PROBE", ""))
    if not probe.is_absolute() or not probe.is_file():
        parser.error("Set LMX_PYTHON_PROBE to the absolute path of the native CPython probe")
    for path in (cli, kit / LIB, kit / "lmx" / "__init__.py"):
        require(path.is_file(), f"Missing {path}")
    machine = platform.machine().lower()
    target = {("win32", "amd64"): "windows-x86_64", ("win32", "x86_64"): "windows-x86_64",
              ("darwin", "x86_64"): "macos-x86_64", ("darwin", "arm64"): "macos-arm64",
              ("linux", "x86_64"): "linux-x86_64-gnu"}[sys.platform, machine]
    expected = {"python", "tcc", "clang"} | (set() if MAC else {"gcc"})
    source = ["--from", args.mirror.resolve(strict=True)] if args.mirror else ["--online"]
    rows = []
    with tempfile.TemporaryDirectory(prefix="lmx-test-") as tmp:
        root = Path(tmp).resolve()
        env = dict(os.environ, LMX_APP_DIR=str(root), LMX_LIBRARY=str(kit / LIB))
        for key in ("PYTHONPATH", "PYTHONHOME", "PYTHONSTARTUP", "PYTHONOPTIMIZE",
                    "__PYVENV_LAUNCHER__", "PYTHONEXECUTABLE", "VIRTUAL_ENV", "LD_LIBRARY_PATH",
                    "DYLD_LIBRARY_PATH", "DYLD_FALLBACK_LIBRARY_PATH"):
            env.pop(key, None)
        try:
            run([cli, "check"], root, env)
            listing = run([cli, "install", "list", *source, "--yes"], root, env)
            available = re.findall(r"^(python|gcc|clang|tcc)\s+([A-Za-z0-9.+_-]+)\s+tool\s+"
                                   + re.escape(target) + r"\s", listing, re.M)
            require({n for n, _ in available} == expected, f"Unexpected tools for {target}: {available}")
            require({"3.13", "3.14"} <= {".".join(v.split(".")[:2]) for n, v in available if n == "python"},
                    "Missing CPython 3.13 or 3.14")
            for name, version in available:
                try:
                    test_one(name, version, kit, probe, root, env, cli, source)
                except Exception as error:
                    rows.append((name, version, "FAIL", str(error)))
                else:
                    rows.append((name, version, "PASS", ""))
                print(target, *rows[-1], flush=True)
        except Exception as error:
            rows.append(("catalogue", "-", "FAIL", str(error)))
    report = {"target": target, "source": "mirror" if args.mirror else "https", "results": [
        dict(tool=n, version=v, status=s, detail=d) for n, v, s, d in rows]}
    if path := os.getenv("LMX_INSTALL_REPORT"):
        Path(path).write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    if summary := os.getenv("GITHUB_STEP_SUMMARY"):
        with open(summary, "a", encoding="utf-8") as stream:
            stream.write(f"### LMX Embedded · {target}\n\n| Tool | Version | Result |\n| --- | --- | --- |\n")
            for name, version, status, _ in rows:
                stream.write(f"| {name} | {version} | {status} |\n")
    if any(r[2] != "PASS" for r in rows):
        raise SystemExit("Installation checks failed. See the preceding log and report.")


if __name__ == "__main__":
    main()

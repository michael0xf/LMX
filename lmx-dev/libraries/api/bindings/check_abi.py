"""Check the packaged source list, generated declarations and native names."""
import re
from generate_scripts import HERE, generate, symbols
from generate_dart import generate as dart


def check():
    manifest = (HERE / "files.txt").read_text(encoding="utf8").splitlines()
    if manifest != sorted(set(manifest)):
        raise SystemExit("Expected a sorted list of unique binding files")
    for path in manifest:
        if not (HERE / path).is_file():
            raise SystemExit(f"Missing SDK file: {path}")

    for name, lines in [*generate(), ("dart/lib/abi.dart", list(dart()))]:
        if (HERE / name).read_text(encoding="utf8") != '\n'.join(lines) + '\n':
            raise SystemExit(f"Stale generated declarations: {name}")

    expected = {name for name, _, _ in symbols()}
    packages = ["cpp/lmx.hpp", "dotnet/Lmx/Native.cs", "go/lmx.go",
                "jvm/src/lmx/Abi.java", "rust/src/ffi.rs", "swift/LMX.swift",
                "zig/lmx.zig", "dart/lib/abi.dart", "node/abi.js", "ruby/abi.rb",
                "php/abi.h", "luajit/lmx_abi.lua", "julia/abi.jl"]
    paths = {name: [HERE / name] for name in packages}
    python = HERE.parent / ("lmx" if (HERE.parent / "lmx.h").exists() else "python/lmx")
    paths["python"] = [python / "_abi.py", python / "_api.py"]
    for name, files in paths.items():
        text = '\n'.join(f.read_text(encoding="utf8") for f in files)
        missing = expected - set(re.findall(r"\blmx_\w+\b", text))
        if missing:
            raise SystemExit(f"{name}: missing {sorted(missing)}")
    print(f"PASS: {len(expected)} ABI names in {len(paths)} adapters, {len(manifest)} packaged files")


if __name__ == "__main__":
    check()

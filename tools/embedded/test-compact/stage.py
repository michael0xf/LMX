"""Prepare an isolated tree for standalone Compact clients. Never edit the SDK."""
from argparse import ArgumentParser
from pathlib import Path
from shutil import copy2, copytree

CLIENTS = Path(__file__).resolve().with_name("clients")
SAMPLES = {
    "": ("pages.c", "cpp.cpp", "pages.py", "pages.rs"),
    "bindings/dotnet/CSharp": ("Program.cs",),
    "bindings/dotnet/VisualBasic": ("Program.vb",),
    "bindings/dotnet": ("Pages.ps1",),
    "bindings/jvm": ("Pages.java", "Pages.kt"),
    "bindings/node": ("pages.js", "pages.ts"),
    "bindings/go/pages": ("main.go",),
    "bindings/ruby": ("pages.rb",),
    "bindings/php": ("pages.php",),
    "bindings/luajit": ("pages.lua",),
    "bindings/dart/example": ("pages.dart",),
    "bindings/julia": ("pages.jl",),
    "bindings/swift/standalone": ("main.swift",),
    "bindings/zig": ("pages.zig",),
}


def stage(src, dst):
    src, dst = src.resolve(), dst.resolve()
    if src == dst or src in dst.parents or dst.exists():
        raise ValueError("Choose a new output directory outside the SDK")
    if not (src / "bindings/files.txt").is_file() or not (src / "lmx.h").is_file():
        raise ValueError("Expected the root of a desktop LMX SDK")
    copytree(src, dst)
    for folder, files in SAMPLES.items():
        target = dst / folder
        target.mkdir(exist_ok=True, parents=True)
        for name in files:
            # The two .NET sample projects each have a single Program entry.
            # Use the standalone entry in this disposable copy only.
            copy2(CLIENTS / name, target / name)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("sdk", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    stage(args.sdk, args.destination)

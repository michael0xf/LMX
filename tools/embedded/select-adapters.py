"""Select host adapters in a staged ABI 1 directory, after attach-abi.sh."""
import argparse
import ast
from pathlib import Path
import re
import shutil
import subprocess
import sys

# Keep portable source adapters even where the runtime needs a local build.
# Julia 1.10 targets neither Bionic nor RV64 musl. LuaJIT 2.1 lacks RV64,
# and the supplied .NET 8 projects have no RV64 musl runtime.
EXCLUDE = {"rv64": {"dotnet", "julia", "luajit"}, "android": {"julia"}}


def filter_lines(path, keep):
    lines = path.read_text(encoding="utf8").splitlines(keepends=True)
    path.write_text("".join(line for line in lines if keep(line)), encoding="utf8")


def select(root, target):
    directory = root / "bindings"
    checker = directory / "check_abi.py"
    manifest = directory / "files.txt"
    if not all((root / name).is_file() for name in ("lmx.h", "lmx_loader.h", "exports.txt")):
        raise SystemExit(f"Expected a staged SDK or abi directory in {root}")
    subprocess.run([sys.executable, "-B", checker], check=True)

    excluded = EXCLUDE[target]
    for language in sorted(excluded):
        shutil.rmtree(directory / language)
    if target == "android":
        dotnet = directory / "dotnet"
        (dotnet / "Example.ps1").unlink()
        filter_lines(dotnet / "check.sh", lambda line: "Example.ps1" not in line)
        (dotnet / "README.md").write_text("""# .NET for Android

Reference `Lmx/Lmx.csproj` from your Android application. Use the C# and
Visual Basic samples for document operations. Before creating a context,
set `LMX_LIBRARY` with `Environment.SetEnvironmentVariable` to the absolute
path of the extracted `liblmx.so` for your process. The project targets
.NET 8. The shell script is for a Linux development host.
""", encoding="utf8")
        note = """## Android

Add `src/lmx` to your Java source tree and use
`implementation("net.java.dev.jna:jna:5.17.0@aar")` for the Android JNA
native bridge. Put each matching `liblmx.so` under
`src/main/jniLibs/<abi>/`. The adapter needs an absolute file path.
For an APK built with Android Gradle Plugin 8, use
`android { packaging { jniLibs { useLegacyPackaging = true } } }`
to extract native libraries at installation. Pass
`new File(context.getApplicationInfo().nativeLibraryDir, "liblmx.so").getAbsolutePath()`
to `new Lmx(path)`. Keep JNA and the `lmx.Abi` method names when shrinking.
The desktop command lines below are for a separate JVM host.
"""
    else:
        note = """## Linux RV64GC

Use a musl JVM and matching musl JNA native bridge. Alpine provides
`java-jna` and `java-jna-native`. Use the JAR and `libjnidispatch.so`
from the same package version. Set `LMX_LIBRARY` to the absolute path of
the included RV64 musl `liblmx.so`.
"""
    jvm = directory / "jvm/README.md"
    jvm.write_text(note + "\n" + jvm.read_text(encoding="utf8"), encoding="utf8")

    # Fix the adapter set in the packaged checker. A later deletion must fail
    # even if someone also removes that file from the packaged manifest.
    source = checker.read_text(encoding="utf8")
    match = re.search(r"^    packages = (\[.*?\])\n", source, re.M | re.S)
    if not match:
        raise SystemExit("Expected a package list in check_abi.py")
    packages = [name for name in ast.literal_eval(match[1]) if name.split("/")[0] not in excluded]
    names = "".join(f"        {name!r},\n" for name in packages)
    checker.write_text(source[:match.start(1)] + "[\n" + names + "    ]" + source[match.end(1):],
                       encoding="utf8")
    filter_lines(directory / "generate_scripts.py",
                 lambda line: not any(f"yield '{name}/" in line for name in excluded))
    filter_lines(directory / "check_scripts.sh",
                 lambda line: not any(name.upper() + ":-" in line for name in excluded))
    filter_lines(manifest, lambda line: line.split("/")[0] not in excluded
                 and line.strip() != "dotnet/Example.ps1")

    platform = "Linux RV64GC musl" if target == "rv64" else "Android arm64-v8a and x86_64"
    guide = directory / "README.md"
    links = [line for line in guide.read_text(encoding="utf8").splitlines()
             if line.startswith("- **") and "PowerShell" not in line
             and not any(f"]({name}/" in line for name in excluded)]
    links[0] = "- **C** · See `lmx.h`, `lmx_loader.h` and `check.c` in the ABI directory."
    python = "lmx" if (root / "lmx").is_dir() else "python/lmx"
    links = [line.replace("`lmx/` in the SDK root", f"`{python}/` in the ABI directory") for line in links]
    guide.write_text(f"""# LMX ABI 1 · {platform}

Use one shared library matching the host process. These adapters are
source files. Each host needs its own compatible runtime or cross compiler.
The document API and loader are available in Compact. Examples calling
application handlers such as `tools/list` need a host implementing them
and can return `LMX_UNAVAILABLE` with Compact.

""" + "\n".join(links) + """

Run `python3 -B bindings/check_abi.py` in the ABI directory to check
the file list, generated declarations and all 34 names for each adapter.
""", encoding="utf8")
    subprocess.run([sys.executable, "-B", checker], check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("target", choices=EXCLUDE)
    args = parser.parse_args()
    select(args.directory, args.target)

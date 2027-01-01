"""Add platform notes to the ABI kit without filtering the source adapters."""
import argparse
from pathlib import Path
import subprocess
import sys


NOTES = {
    "android": """## Android arm64-v8a and x86_64

The archive includes all host adapter sources. Run examples with a runtime
and a native library built for the same ABI. The desktop setup commands
in the individual guides apply to development hosts.

For Java and Kotlin, add `bindings/jvm/src/lmx` to your Java source tree and
use `implementation("net.java.dev.jna:jna:5.17.0@aar")`. Put each matching
`liblmx.so` under `src/main/jniLibs/<abi>/`. With Android Gradle Plugin 8,
use `android { packaging { jniLibs { useLegacyPackaging = true } } }` to
extract native libraries at installation. Pass
`new File(context.getApplicationInfo().nativeLibraryDir, "liblmx.so").getAbsolutePath()`
to `new Lmx(path)`. Keep JNA and the `lmx.Abi` method names when shrinking.

For .NET on Android, reference `bindings/dotnet/Lmx/Lmx.csproj`. Before
creating a context, set `LMX_LIBRARY` with `Environment.SetEnvironmentVariable`
to the absolute path of the extracted library for your process.
""",
    "rv64": """## Linux RV64GC musl

The archive includes all host adapter sources. For local execution each
host needs a compatible RV64 musl runtime. Use a musl JVM and matching JNA
native bridge. Alpine provides `java-jna` and `java-jna-native`. Use the
JAR and `libjnidispatch.so` from the same package version. Set `LMX_LIBRARY`
to the absolute path of the included RV64 musl `liblmx.so`.
""",
}


def select(root, target):
    directory = root / "bindings"
    if not all((root / name).is_file() for name in ("lmx.h", "lmx_loader.h", "exports.txt")):
        raise SystemExit(f"Expected a staged SDK or abi directory in {root}")
    original = Path(__file__).resolve().parents[2] / "lmx-dev/libraries/api/bindings"
    if (directory / "files.txt").read_bytes() != (original / "files.txt").read_bytes():
        raise SystemExit("Incomplete adapter manifest")
    subprocess.run([sys.executable, "-B", directory / "check_abi.py"], check=True)

    guide = root / "ABI.md"
    text = guide.read_text(encoding="utf8")
    if NOTES[target] not in text:
        guide.write_text(text.rstrip() + "\n\n" + NOTES[target], encoding="utf8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("target", choices=NOTES)
    args = parser.parse_args()
    select(args.directory, args.target)

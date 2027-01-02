#!/usr/bin/env python3
"""Check or set package versions and seed hashes after a successful self-build.

python3 -B tools/platforms/prepare-release.py --check
python3 -B tools/platforms/prepare-release.py --write 233-r35
Review and commit with the seed and src changes using [build-desktop] [rv64-sdk].
This script does not stage, publish or approve any build.
"""
import argparse
from hashlib import sha256
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
PACKAGES = "tools/platforms/packages.sh"
GRADLE = "docs/com.mtk.map/lmx_commander/native/android/app/build.gradle"
VERSION = r"[1-9][0-9]*-r[1-9][0-9]*"


def prepare(version):
    sdk = version.replace("-r", "-abi1-r")
    code = version.split("-r")[1]
    changes = {}

    def update(path, pattern, value, count=1):
        original = (ROOT / path).read_bytes().decode("utf-8")
        text, found = re.subn(pattern, lambda m: m[1] + value, changes.get(path, original))
        if found != count:
            raise SystemExit(f"{path}: expected {count} matches for {pattern}, found {found}")
        if text != original:
            changes[path] = text

    update(PACKAGES, r"(default_version=|COMPACT_VERSION:-)" + VERSION, version, 2)
    update(PACKAGES, r"(EMBEDDED_VERSION:-)[0-9]+-abi1-r[0-9]+", sdk)
    update(GRADLE, r'(versionName +")' + VERSION, version)
    update(GRADLE, r"(versionCode +)[0-9]+", code)

    def workflow(name):
        return f".github/workflows/{name}.yml"

    for name, prefix, count in (
        ("arm-kits", "LMX_VERSION: ", 1),
        ("commander-gcc", "LMX_VERSION: |commander-arm64-gnu-", 2),
        ("embedded-cross", "COMPACT_VERSION: ", 1),
        ("embedded-desktop", "COMMANDER_VERSION: ", 1),
        ("rv64-graphics", 'LMX-Graphics-|version: "', 2),
        ("terminal-cross", "VERSION: |LMX-Terminal-", 2),
        ("terminal-desktop", "VERSION: ", 2),
    ):
        update(workflow(name), f"({prefix})" + VERSION, version, count)
    update(workflow("arm-kits"), r"(LMX_SDK: )[0-9]+-abi1-r[0-9]+", sdk)
    update(workflow("embedded-cross"), r"(LMX-Embedded-)[0-9]+-abi1-r[0-9]+", sdk)
    update(workflow("embedded-desktop"), r"(LMX_VERSION: |EMBEDDED_VERSION: )[0-9]+-abi1-r[0-9]+", sdk, 2)

    # Windows diagnostics intentionally keep their own test version.
    for ext in ("c", "lmx", "build"):
        seed = "seed/linux/lmx." + ext
        data = (ROOT / seed).read_bytes()
        if not data:
            raise SystemExit(f"Empty seed file: {seed}")
        pattern = r'([ "])[0-9a-f]{64}(?=  ' + re.escape(seed) + r"\b)"
        digest = sha256(data).hexdigest()
        for name in ("embedded-desktop", "commander-windows-build", "commander-gcc"):
            if name == "commander-gcc" and ext != "lmx":
                continue
            update(workflow(name), pattern, digest)
    return changes


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", nargs="?", const="", metavar="VERSION", help="default to packages.sh")
    mode.add_argument("--write", metavar="VERSION", help="update the local build files only")
    args = parser.parse_args()
    version = args.write if args.write is not None else args.check
    if args.check == "":
        defaults = re.findall(r"^default_version=(\S+)", (ROOT / PACKAGES).read_text(), re.M)
        if len(defaults) != 1:
            parser.error(f"Expected one default_version in {PACKAGES}")
        version = defaults[0]
    if not re.fullmatch(VERSION, version):
        parser.error("Expected a version such as 233-r35")
    changes = prepare(version)
    if changes and args.write is None:
        raise SystemExit(f"Version or seed mismatch for {version}: " + ", ".join(changes))
    for path, text in changes.items():
        (ROOT / path).write_bytes(text.encode("utf-8"))
        print(path)
    print(f"{version}: package versions and seed hashes agree")


if __name__ == "__main__":
    main()

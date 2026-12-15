#!/usr/bin/env python3
"""Reproduce the pinned display bundle from an offline Prism 1.30.0 checkout."""
import argparse
import hashlib
import json
from pathlib import Path


PREFIX = (
    "/*! Prism 1.30.0 · comparison languages · MIT (see LICENSE).\n"
    " * Unmodified official components in dependency order; see LANGUAGES.json.\n"
    " * Private instance: no DOM, worker listeners or global Prism mutation.\n"
    " */\nconst prism = (() => {\n"
    "  const window = { Prism: { manual: true, disableWorkerMessageHandler: true } };\n"
    "  const self = undefined, global = undefined, module = undefined;\n"
).encode("utf-8")
SUFFIX = b"  return Prism;\n})();\n\nexport default prism;\n"


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def checked_bytes(path, expected):
    data = path.read_bytes()
    if sha256(data) != expected:
        raise ValueError(f"Pinned source SHA-256 mismatch: {path}")
    return data


def reproduce(source, manifest):
    registry = json.loads(checked_bytes(source / "components.json", manifest["dependency_registry"]["sha256"]))
    checked_bytes(source / "LICENSE", manifest["license"]["sha256"])
    bundle = bytearray(PREFIX)
    loaded = set()
    for name, item in zip(manifest["components"], manifest["embedded_sources"], strict=True):
        if item["path"] != f"components/prism-{name}.min.js":
            raise ValueError(f"Component order mismatch: {name}")
        if name != "core":
            required = registry["languages"][name].get("require", [])
            required = [required] if isinstance(required, str) else required
            if not set(required).issubset(loaded):
                raise ValueError(f"Missing preceding dependencies for {name}: {required}")
        data = checked_bytes(source / item["path"], item["sha256"])
        if len(data) != item["bytes"]:
            raise ValueError(f"Source size mismatch: {name}")
        bundle.extend(f"  /* upstream: {item['path']} */\n".encode("utf-8"))
        if len(bundle) != item["bundle_start"]:
            raise ValueError(f"Source start offset mismatch: {name}")
        bundle.extend(data)
        if len(bundle) != item["bundle_end"]:
            raise ValueError(f"Source end offset mismatch: {name}")
        if not data.endswith(b"\n"):
            bundle.extend(b"\n")
        loaded.add(name)
    bundle.extend(SUFFIX)
    if len(bundle) != manifest["bundle_bytes"] or sha256(bundle) != manifest["bundle_sha256"]:
        raise ValueError("Reproduced bundle differs from the pinned manifest")
    return bytes(bundle)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-dir", type=Path, required=True, help="Offline upstream v1.30.0 checkout")
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--check", action="store_true", help="Compare without writing")
    action.add_argument("--generate", action="store_true", help="Write the exact pinned bundle")
    args = parser.parse_args()
    directory = Path(__file__).resolve().parent
    manifest = json.loads((directory / "LANGUAGES.json").read_text(encoding="utf-8"))
    data = reproduce(args.source_dir, manifest)
    destination = directory / manifest["bundle"]
    if args.generate:
        destination.write_bytes(data)
    elif destination.read_bytes() != data:
        raise SystemExit("FAIL: vendored bundle differs from the reproduced bytes")
    print(f"PASS: {len(manifest['languages'])} languages, {len(manifest['components'])} components, {len(data)} bytes; {sha256(data)}")


if __name__ == "__main__":
    main()

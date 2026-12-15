#!/usr/bin/env python3
"""Copy the verified maintained source package into a new initial-host stage.

This is an initial-host operation. Once the native tool bundle exists, use its
ordinary `verify` and `stage-copy` commands. No generated import is copied from
the repository or from an earlier stage by this helper. --source-only leaves
producer selection to the caller and installs no recovery executable or adapter.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shlex
import shutil
import sys

ROOT = Path(__file__).resolve().parents[3]


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def inputs(package: Path) -> list[tuple[str, str]]:
    listing = (package / "inputs.list").read_text(encoding="utf-8").splitlines()
    manifest = (package / "inputs.sha256").read_text(encoding="utf-8").splitlines()
    rows = []
    for line in manifest:
        match = re.fullmatch(r"([0-9a-fA-F]{64})  (.+)", line)
        if not match:
            raise ValueError("Malformed source manifest row: " + line[:100])
        checksum, name = match.groups()
        path = PurePosixPath(name)
        if (path.is_absolute() or str(path) != name or ".." in path.parts
                or "\\" in name or ":" in name or any(ord(c) < 32 for c in name)):
            raise ValueError("Unsafe source path: " + name)
        source = package / name
        if source.is_symlink() or not source.is_file() or not source.resolve().is_relative_to(package):
            raise ValueError("Source is not a regular package file: " + name)
        if digest(source) != checksum.lower():
            raise ValueError("Source differs from inputs.sha256: " + name)
        rows.append((name, checksum.lower()))
    names = [name for name, _ in rows]
    if listing != names or len(set(names)) != len(names):
        raise ValueError("inputs.list and inputs.sha256 must have the same unique, ordered paths")
    if "src/l2src/lmx_platform.lm2" not in names:
        raise ValueError("The Linux platform module is missing from the maintained input package")
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--source-only", action="store_true",
                        help="Stage only verified raw sources and a work directory; install no producer")
    parser.add_argument("--producer", type=Path,
                        help="Explicit executable built from the pinned historical L2 source")
    parser.add_argument("--backend", type=Path,
                        help="Explicit historical L1 seed executable")
    args = parser.parse_args()
    if args.source_only:
        if args.producer is not None or args.backend is not None:
            parser.error("--source-only rejects --producer and --backend")
    elif args.producer is None or args.backend is None:
        parser.error("recovery mode requires both --producer and --backend")
    package = (ROOT / "selfbuild").resolve(strict=True)
    rows = inputs(package)  # Validate every input before creating the output.
    producer = backend = None
    if not args.source_only:
        producer, backend = args.producer.resolve(strict=True), args.backend.resolve(strict=True)
        for executable in (producer, backend):
            if not executable.is_file() or not os.access(executable, os.X_OK):
                raise ValueError("Not an executable file: " + str(executable))
    out = args.out.resolve()
    if out.exists() or package.is_relative_to(out) or out.is_relative_to(package):
        raise ValueError("Use a new stage outside the maintained selfbuild package")
    out.mkdir(parents=True)
    receipt = out / ("source-inputs.json" if args.source_only else "recovery-inputs.json")
    note = {"scope": ("initial Linux source stage, maintained sources only" if args.source_only
                      else "initial Linux recovery stage, maintained sources only"),
            "mode": "source-only" if args.source_only else "recovery", "status": "copying",
            "source_root": str(package), "stage": str(out),
            "source_manifest_sha256": digest(package / "inputs.sha256"),
            "source_list_sha256": digest(package / "inputs.list"), "files": []}
    if not args.source_only:
        note["producer"] = {"path": str(producer), "sha256": digest(producer)}
        note["backend"] = {"path": str(backend), "sha256": digest(backend)}
    try:
        for name, checksum in rows:
            target = out / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(package / name, target)
            if digest(target) != checksum:
                raise ValueError("Source changed during copy: " + name)
            note["files"].append({"path": name, "sha256": checksum})
        (out / "work").mkdir()
        if not args.source_only:
            seed_dir = out / "producer"
            seed_dir.mkdir()
            (out / "recovery-logs").mkdir()
            config = seed_dir / "config.json"
            config.write_text(json.dumps({"producer": str(producer),
                                         "log_root": str(out / "recovery-logs")}, indent=2) + "\n")
            adapter = Path(__file__).with_name("seed_frontend.py")
            launcher = seed_dir / "l2trans.exe"
            launcher.write_text("#!/bin/sh\nexport LMX_RECOVERY_CONFIG=" + shlex.quote(str(config))
                                + "\nexec " + shlex.quote(sys.executable) + " "
                                + shlex.quote(str(adapter)) + ' "$@"\n')
            launcher.chmod(0o755)
            shutil.copyfile(backend, seed_dir / "l1trans.exe")
            (seed_dir / "l1trans.exe").chmod(0o755)
            note["adapter"] = {"path": str(adapter), "sha256": digest(adapter)}
            note["launch_sha256"] = digest(launcher)
        note["status"] = "SOURCE_STAGE_READY"
    except BaseException as exc:
        note.update(status="failed", error=type(exc).__name__ + ": " + str(exc))
        raise
    finally:
        receipt.write_text(json.dumps(note, indent=2) + "\n")
    print(str(out))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError) as exc:
        print("prepare stage: " + str(exc), file=sys.stderr)
        raise SystemExit(2)

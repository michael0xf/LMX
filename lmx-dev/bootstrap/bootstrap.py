#!/usr/bin/env python3
"""Temporary, deterministic LMX-to-C bootstrap. No LMX code is executed."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile

from compiler import Backend
from model import Scope, analyze, resolve
from syntax import BootstrapError
from numeric import NumericABI


def input_files(arguments: list[Path]) -> list[Path]:
    files = set()
    for argument in arguments:
        if argument.is_dir():
            files.update(path.resolve() for path in argument.rglob("*.lm2") if path.is_file())
        elif argument.is_file():
            if argument.suffix.lower() != ".lm2":
                raise ValueError(f"bootstrap input must be .lm2: {argument}")
            files.add(argument.resolve())
        else:
            raise ValueError(f"input does not exist: {argument}")
    if not files:
        raise ValueError("no .lm2 sources: the new kernel has not been written yet")
    return sorted(files, key=lambda path: path.as_posix())


def publish(path: Path, data: str):
    path = path.resolve()
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", newline="\n",
                                         dir=path.parent, prefix="." + path.name + ".",
                                         suffix=".tmp", delete=False) as stream:
            temporary = Path(stream.name)
            stream.write(data)
        os.replace(temporary, path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", nargs="+", type=Path, help="LM2 sources or source directories")
    parser.add_argument("--entry", required=True, help=r"selected body, e.g. Check\run")
    parser.add_argument("-o", "--output", required=True, type=Path, help="generated standalone C99 file")
    parser.add_argument("--observe", action="append", default=[], metavar="PATH",
                        help="print a ready scalar graph field after entry, for bootstrap checks")
    parser.add_argument("--manifest", type=Path, help="write deterministic source/closure information as JSON")
    parser.add_argument("--catalogue-output", type=Path, help="export the source graph and completed analysis for development tooling")
    parser.add_argument("--data-model", required=True, choices=("lp64", "llp64", "ilp32"),
                        help="target C data model, always explicit; generated C checks it before compilation")
    parser.add_argument("--target-os", choices=("linux", "win"),
                        help="target platform for os: branches, always explicit; the translator host never decides it")
    args = parser.parse_args(argv)
    try:
        files = input_files(args.inputs)
        if args.output.resolve() in files or (args.manifest and args.manifest.resolve() in files):
            raise ValueError("an output must not replace an input")
        if args.manifest and args.manifest.resolve() == args.output.resolve():
            raise ValueError("C output and manifest need different paths")
        outputs = [p.resolve() for p in (args.output, args.manifest, args.catalogue_output) if p is not None]
        if len(set(outputs)) != len(outputs) or any(path in files for path in outputs):
            raise ValueError("Outputs must have distinct paths and must not replace inputs")
        common_parent = Path(os.path.commonpath([path.parent for path in files]))
        sources = [(path.relative_to(common_parent).as_posix(), path.read_text(encoding="utf-8-sig")) for path in files]
        abi = NumericABI.for_model(args.data_model)
        program = analyze(sources, abi=abi, entry=args.entry, target_os=args.target_os)
        entries = []
        for root in program.roots:
            try:
                found = resolve(root, args.entry, program)
                if isinstance(found, Scope) and found.is_method and found not in entries:
                    entries.append(found)
            except (BootstrapError, KeyError, ValueError):
                continue
        if not entries:
            raise ValueError(f"entry is not a supported method body: {args.entry}")
        if len(entries) != 1:
            raise ValueError(f"entry is ambiguous; name its package explicitly: {args.entry}")
        entry = entries[0]
        from flow import validate_entry
        validate_entry(program, entry)
        backend = Backend(program, abi)
        result = backend.compile(entry, args.observe)
        manifest = {
            "format": "lmx-bootstrap-closure-1",
            "entry": "\\".join(entry.path),
            "data_model": abi.name,
            "target_os": args.target_os,
            "sources": [{"path": path.relative_to(common_parent).as_posix(), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
                        for path in files],
            "c_headers": sorted(set(program.includes)),
            "build_checks": [],
            "build_check_policy": "reject forms requiring execution before C publication",
            "output_sha256": hashlib.sha256(result.encode("utf-8")).hexdigest(),
        }
        catalogue = None
        if args.catalogue_output:
            from catalogue import export_graph
            catalogue = export_graph(sources, program, backend, phase="translate")
        # Analysis, all lowering and manifest construction finish before publication.
        publish(args.output, result)
        if args.manifest:
            publish(args.manifest, json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
        if args.catalogue_output:
            publish(args.catalogue_output, json.dumps(catalogue, ensure_ascii=False) + "\n")
        return 0
    except (BootstrapError, ValueError, OSError) as error:
        print(f"bootstrap: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())

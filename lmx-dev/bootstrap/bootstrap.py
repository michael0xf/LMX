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
import time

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


def read_source_files(named_paths):
    """Read each source once; parser text and raw-byte evidence share bytes."""
    sources = []
    hashes = {}
    for name, path in named_paths:
        raw = path.read_bytes()
        text = raw.decode('utf-8-sig').replace('\r\n', '\n').replace('\r', '\n')
        sources.append((name, text))
        hashes[name] = hashlib.sha256(raw).hexdigest()
    return sources, hashes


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


def publish_json(path: Path, value):
    """Write a catalogue without materializing a second dense JSON string."""
    path = path.resolve()
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", newline="\n",
                                         dir=path.parent, prefix="." + path.name + ".",
                                         suffix=".tmp", delete=False) as stream:
            temporary = Path(stream.name)
            json.dump(value, stream, ensure_ascii=False)
            stream.write("\n")
        os.replace(temporary, path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)



class Phases:
    """Seconds per phase on this process's clock. It changes no output; it only tells where the time goes."""

    def __init__(self):
        self.seconds = {}
        self._mark = time.perf_counter()

    def lap(self, name: str):
        now = time.perf_counter()
        self.seconds[name] = self.seconds.get(name, 0.0) + (now - self._mark)
        self._mark = now

    def total(self) -> float:
        return sum(self.seconds.values())


def peak_rss() -> tuple[int | None, str | None]:
    """Peak resident memory of this process in bytes: getrusage on POSIX, PeakWorkingSetSize on Windows."""
    try:
        import resource
    except ImportError:
        resource = None
    if resource is not None:
        peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        # ru_maxrss is in kilobytes on Linux and in bytes on macOS
        return (peak if sys.platform == "darwin" else peak * 1024), "getrusage RUSAGE_SELF ru_maxrss"
    try:
        import ctypes
        from ctypes import wintypes

        class Counters(ctypes.Structure):
            _fields_ = [("cb", wintypes.DWORD), ("PageFaultCount", wintypes.DWORD),
                        ("PeakWorkingSetSize", ctypes.c_size_t), ("WorkingSetSize", ctypes.c_size_t),
                        ("QuotaPeakPagedPoolUsage", ctypes.c_size_t), ("QuotaPagedPoolUsage", ctypes.c_size_t),
                        ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t), ("QuotaNonPagedPoolUsage", ctypes.c_size_t),
                        ("PagefileUsage", ctypes.c_size_t), ("PeakPagefileUsage", ctypes.c_size_t)]

        counters = Counters()
        counters.cb = ctypes.sizeof(counters)
        psapi = ctypes.WinDLL("psapi")
        kernel32 = ctypes.WinDLL("kernel32")
        kernel32.GetCurrentProcess.restype = wintypes.HANDLE
        psapi.GetProcessMemoryInfo.argtypes = [wintypes.HANDLE, ctypes.POINTER(Counters), wintypes.DWORD]
        psapi.GetProcessMemoryInfo.restype = wintypes.BOOL
        if psapi.GetProcessMemoryInfo(kernel32.GetCurrentProcess(), ctypes.byref(counters), counters.cb):
            return int(counters.PeakWorkingSetSize), "GetProcessMemoryInfo PeakWorkingSetSize"
    except (OSError, AttributeError, ValueError):
        pass
    return None, None


def main(argv=None, *, graph_evidence_callback=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", nargs="+", type=Path, help="LM2 sources or source directories")
    parser.add_argument("--entry", help=r"selected body, e.g. Check\run")
    parser.add_argument("-o", "--output", type=Path, help="generated standalone C99 file")
    parser.add_argument("--batch", type=Path, metavar="FILE",
                        help="instead of --entry/-o/--manifest: a JSON list of {case, entry, output, manifest}; the sources are "
                             "analysed once and each entry is translated in turn (batch.py), one JSON line per event on stdout")
    parser.add_argument("--check-flow", action="store_true",
                        help="run the flow analysis of each entry before it is translated, the presence pass of flow.py that refuses a read "
                             "of a place that provably has no value. A translation does not: native L2 checks nothing (the author, 14 "
                             "December 2026), the entry is typed and taken as proven, and the C is the same byte for byte")
    parser.add_argument("--flow-memory", choices=("on", "off"),
                        help="with --batch --check-flow: whether the flow analysis keeps its callee regions from entry to entry (default on); "
                             "off gives each entry the analysis of a single-entry run. The report names the one used")
    parser.add_argument("--verify-single", type=int, default=0, metavar="N",
                        help="with --batch: translate the first N items again the single-entry way and require equal C and manifest")
    parser.add_argument("--jobs", type=int, default=1, metavar="N",
                        help="with --batch: fork N workers after the one analysis, Linux only (batch_fork.py); 1 is the plain batch")
    parser.add_argument("--observe", action="append", default=[], metavar="PATH",
                        help="print a ready scalar graph field after entry, for bootstrap checks")
    parser.add_argument("--manifest", type=Path, help="write deterministic source/closure information as JSON")
    parser.add_argument("--catalogue-output", type=Path, help="export the source graph and completed analysis for development tooling")
    parser.add_argument("--timings", type=Path, help="write seconds per phase and the peak memory of this process as JSON")
    parser.add_argument("--data-model", required=True, choices=("lp64", "llp64", "ilp32"),
                        help="target C data model, always explicit; generated C checks it before compilation")
    parser.add_argument("--target-os", choices=("linux", "win"),
                        help="target platform for os: branches, always explicit; the translator host never decides it")
    args = parser.parse_args(argv)
    if args.flow_memory is not None and args.batch is None:
        parser.error("--flow-memory belongs to --batch")
    if args.flow_memory is not None and not args.check_flow:
        parser.error("--flow-memory belongs to --check-flow: a translation keeps no flow analysis")
    if args.batch is not None:
        args.flow_memory = args.flow_memory or "on"
        if args.entry or args.output or args.manifest or args.catalogue_output or args.timings or args.observe:
            parser.error("--batch takes the entries, outputs and manifests from its file")
        if args.jobs < 1:
            parser.error("--jobs must be at least 1")
        if args.jobs > 1:
            if os.name == "nt" or not hasattr(os, "fork"):
                parser.error("--jobs above 1 needs fork: this host has none (Linux only)")
            if args.verify_single:
                parser.error("--verify-single does not combine with --jobs above 1")
            from batch_fork import run_forked
            return run_forked(args, input_files, publish, Phases, peak_rss, args.jobs)
        from batch import run_batch
        return run_batch(args, input_files, publish, Phases, peak_rss)
    if args.entry is None or args.output is None:
        parser.error("--entry and -o/--output are required without --batch")
    try:
        phases = Phases()
        files = input_files(args.inputs)
        if args.output.resolve() in files or (args.manifest and args.manifest.resolve() in files):
            raise ValueError("an output must not replace an input")
        if args.manifest and args.manifest.resolve() == args.output.resolve():
            raise ValueError("C output and manifest need different paths")
        outputs = [p.resolve() for p in (args.output, args.manifest, args.catalogue_output, args.timings)
                   if p is not None]
        if len(set(outputs)) != len(outputs) or any(path in files for path in outputs):
            raise ValueError("Outputs must have distinct paths and must not replace inputs")
        common_parent = Path(os.path.commonpath([path.parent for path in files]))
        sources, source_raw_hashes = read_source_files(
            [(path.relative_to(common_parent).as_posix(), path) for path in files])
        phases.lap("read")
        abi = NumericABI.for_model(args.data_model)
        program = analyze(sources, abi=abi, entry=args.entry, target_os=args.target_os,
                          source_raw_hashes=source_raw_hashes)
        phases.lap("analyze")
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
        phases.lap("resolve")
        if args.check_flow:
            from flow import validate_entry
            validate_entry(program, entry)
        else:
            from compiler import ensure_typed
            ensure_typed(program)
            program.frame_proof_entries.add(entry)
        phases.lap("validateEntry")
        backend = Backend(program, abi)
        result = backend.compile(entry, args.observe, capture_graph=bool(args.catalogue_output))
        phases.lap("compile")
        from graph_provenance import target_coverage
        graph_evidence = target_coverage(backend.graph_result, 'translate')
        manifest = {
            "targetCoverage": graph_evidence,
            "format": "lmx-bootstrap-closure-1",
            "entry": "\\".join(entry.path),
            "data_model": abi.name,
            "target_os": args.target_os,
            "sources": [{"path": name, "sha256": source_raw_hashes[name]} for name, _ in sources],
            "c_headers": sorted(set(program.includes)),
            "build_checks": [],
            "build_check_policy": "reject forms requiring execution before C publication",
            "output_sha256": hashlib.sha256(result.encode("utf-8")).hexdigest(),
        }
        phases.lap("manifest")
        catalogue = None
        if args.catalogue_output:
            from catalogue import export_graph
            catalogue = export_graph(sources, program, backend, phase="translate")
        phases.lap("catalogue")
        # Analysis, all lowering and manifest construction finish before publication.
        publish(args.output, result)
        if args.manifest:
            publish(args.manifest, json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
            # The files the emitter visits, beside the closure: the native syntax pin fingerprints exactly these.
            publish(args.manifest.with_name(args.manifest.stem + ".reached.json"), json.dumps(
                {"format": "lmx-bootstrap-reached-1", "entry": "\\".join(entry.path), "data_model": abi.name,
                 "target_os": args.target_os, "sources": backend.reached_sources}, ensure_ascii=False, indent=2) + "\n")
        if args.catalogue_output:
            publish_json(args.catalogue_output, catalogue)
        phases.lap("write")
        if args.timings:
            peak, method = peak_rss()
            timings = {
                "format": "lmx-bootstrap-timings-1",
                "entry": "\\".join(entry.path),
                "dataModel": abi.name,
                "targetOs": args.target_os,
                "sourceFiles": len(files),
                "catalogue": bool(args.catalogue_output),
                "outputBytes": len(result.encode("utf-8")),
                "seconds": {name: round(value, 6) for name, value in phases.seconds.items()},
                "secondsTotal": round(phases.total(), 6),
                "peakRssBytes": peak,
                "peakRssMethod": method,
            }
            publish(args.timings, json.dumps(timings, ensure_ascii=False, indent=2) + "\n")
        if graph_evidence_callback is not None:
            graph_evidence_callback(graph_evidence)
        return 0
    except (BootstrapError, ValueError, OSError) as error:
        print(f"bootstrap: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())

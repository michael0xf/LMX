"""bootstrap.py --batch FILE --jobs N on Linux: the entries of one analysed program, translated by N forked workers.

After the one analysis and the one typing (batch.analyse_once, batch.prepare) the entries are grouped by family (the part of
the case name before the first `_`: array, array_commit, array_snapshot and array_snapshot_reason are one family). The flow memory of a batch
process keeps the callee regions of the entries it has seen, so the cases of one family share their work only in the same
process. Therefore a worker takes whole families, never single cases: the families are dealt to the workers, the largest first,
to the least loaded one, and each worker runs its families one after another, in the order they first appear in the file.

Each worker translates its entries on its own copy of the analysed program (copy on write), writes their C and manifests as
batch.run_batch does, with the same seconds keys, and writes one event line per entry to a file of its own. The parent
prints the analysis line, then the case lines in the order of the batch file, then the end line, as run_batch does.
There is no fork on Windows: bootstrap.py refuses --jobs above 1 there.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
import time

from batch import BatchUnsupported, analyse_once, prepare, read_items, translate
from numeric import NumericABI
from syntax import BootstrapError


def families(items: list[dict]) -> list[list[int]]:
    """The item numbers of each family, the families in the order of their first item."""
    order: dict[str, list[int]] = {}
    for number, item in enumerate(items):
        key = str(item.get("case", item["entry"])).split("_", 1)[0]
        order.setdefault(key, []).append(number)
    return list(order.values())


def deal(groups: list[list[int]], workers: int) -> list[list[int]]:
    """Whole groups to the least loaded worker, the largest group first. A worker's list runs its groups in the order they
    first appear in the file, one family after another."""
    loads = [0] * workers
    shares: list[list[int]] = [[] for _ in range(workers)]
    for group in sorted(groups, key=lambda group: (-len(group), group[0])):
        worker = min(range(workers), key=lambda index: (loads[index], index))
        shares[worker].append(group)
        loads[worker] += len(group)
    return [[number for group in sorted(share, key=lambda group: group[0]) for number in group] for share in shares]


def entry_line(program, abi: NumericABI, target_os: str | None, source_hashes: list[dict], item: dict, publish,
               peak_rss, flow: str, check_flow: bool = False) -> dict:
    """One entry, translated and timed as batch.run_batch translates it (the same keys in seconds)."""
    seconds: dict = {}
    started = time.perf_counter()
    line = {"event": "case", "case": item.get("case", item["entry"]), "entry": item["entry"], "flowMemory": flow}
    try:
        _, result, manifest = translate(program, abi, target_os, source_hashes, item["entry"], item.get("observe", []),
                                        seconds, check_flow)
        written = time.perf_counter()
        publish(Path(item["output"]), result)
        if item.get("manifest"):
            publish(Path(item["manifest"]), json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
        seconds["write"] = time.perf_counter() - written
        line.update(ok=True, outputBytes=len(result.encode("utf-8")))
    except Exception as error:  # a worker reports every entry it was given, whatever the entry raised
        line.update(ok=False, message=str(error) if str(error) else type(error).__name__)
        # as run_batch: a refusal inside the typing leaves the program half typed; the next entry types it again
        program.typed = False
        program.results.clear()
    peak, _ = peak_rss()
    seconds["total"] = time.perf_counter() - started
    line.update(seconds={name: round(value, 6) for name, value in seconds.items()}, peakRssBytes=peak)
    return line


def run_forked(args, input_files, publish, Phases, peak_rss, jobs: int) -> int:
    """The batch of args.batch with `jobs` forked workers. Exit codes as run_batch: 0, 1 (a refused case), 3 (unsupported)."""
    try:
        items = read_items(args.batch)
        phases = Phases()
        files = input_files(args.inputs)
        outputs = [Path(item[key]).resolve() for item in items for key in ("output", "manifest") if item.get(key)]
        if any(path in files for path in outputs):
            raise ValueError("Outputs must not replace inputs")
        common_parent = Path(os.path.commonpath([path.parent for path in files]))
        sources = [(path.relative_to(common_parent).as_posix(), path.read_text(encoding="utf-8-sig")) for path in files]
        source_hashes = [{"path": path.relative_to(common_parent).as_posix(),
                          "sha256": hashlib.sha256(path.read_bytes()).hexdigest()} for path in files]
        phases.lap("read")
        abi = NumericABI.for_model(args.data_model)
        try:
            program = analyse_once(sources, abi, args.target_os)
        except BatchUnsupported as error:
            print(json.dumps({"event": "unsupported", "message": str(error)}), flush=True)
            return 3
        phases.lap("analyze")
        if args.flow_memory == "off":
            program.flow_memory = False
        prepare(program)
        phases.lap("typing")
        peak, method = peak_rss()
        print(json.dumps({"event": "analysis", "flowMemory": args.flow_memory, "sourceFiles": len(files),
                          "seconds": {name: round(value, 6) for name, value in phases.seconds.items()},
                          "peakRssBytes": peak, "peakRssMethod": method}), flush=True)
    except (BootstrapError, ValueError, OSError) as error:
        print(f"bootstrap: {error}", file=sys.stderr)
        return 1
    shares = [share for share in deal(families(items), min(jobs, len(families(items)))) if share]
    spool = Path(tempfile.mkdtemp(prefix="lmx-batch-fork-"))
    children = []
    try:
        sys.stdout.flush()
        sys.stderr.flush()
        for worker, share in enumerate(shares):
            spool_file = spool / f"worker-{worker}.jsonl"
            pid = os.fork()
            if pid == 0:
                code = 0
                try:
                    with spool_file.open("w", encoding="utf-8") as stream:
                        for number in share:
                            line = entry_line(program, abi, args.target_os, source_hashes, items[number], publish,
                                              peak_rss, args.flow_memory, getattr(args, "check_flow", False))
                            line["index"] = number
                            stream.write(json.dumps(line) + "\n")
                            stream.flush()
                except BaseException:
                    code = 1
                finally:
                    os._exit(code)
            children.append((share, pid, spool_file))
        lines: dict[int, dict] = {}
        notes: dict[int, str] = {}
        for share, pid, spool_file in children:
            _, status = os.waitpid(pid, 0)
            if spool_file.is_file():
                for text in spool_file.read_text(encoding="utf-8").splitlines():
                    if text.strip():
                        line = json.loads(text)
                        lines[line.pop("index")] = line
            for number in share:
                if number not in lines:
                    notes[number] = f"the worker of this family ended without this entry (status {status})"
        failed = 0
        for number, item in enumerate(items):
            line = lines.get(number)
            if line is None:
                line = {"event": "case", "case": item.get("case", item["entry"]), "entry": item["entry"], "ok": False,
                        "message": notes.get(number, "no event"), "seconds": {}, "peakRssBytes": None}
            if not line.get("ok"):
                failed += 1
            print(json.dumps(line), flush=True)
        print(json.dumps({"event": "done", "cases": len(items), "failed": failed, "flowMemory": args.flow_memory}),
              flush=True)
        return 1 if failed else 0
    finally:
        shutil.rmtree(spool, ignore_errors=True)

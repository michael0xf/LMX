"""The gate of a joined tree by the service's batch: the cases of a batch that ran BEFORE (their names and entries are read from its
batch.json: `case`, `entry`) translated in ONE batch by the service of the checkout given — the AFTER of the same cases on that tree.
The lead runs the pairs (each case's C before and after) and publishes.

Usage: python gate_cases.py <checkout> <tag> <batch.json of the BEFORE batch> [<out folder>]
Prints the run folder of the batch and the summary. One process: about 730 MiB and seven and a half minutes for seventeen cases.
"""
from __future__ import annotations

import json
from pathlib import Path
import sys
from threading import Event


def main() -> int:
    if len(sys.argv) < 4:
        print(__doc__.split("\n")[0])
        return 2
    checkout, tag = Path(sys.argv[1]).resolve(), sys.argv[2]
    cases = [(row["case"], row["entry"]) for row in json.loads(Path(sys.argv[3]).read_text(encoding="utf-8"))]
    out = Path(sys.argv[4]).resolve() if len(sys.argv) > 4 else Path(tempfile.gettempdir()) / "lmx_coder_assemble" / "gate"
    (out / tag).mkdir(parents=True, exist_ok=True)
    build = checkout / "build/lmx_dev"
    config = out / tag / "source-check.config.json"
    config.write_text(json.dumps({"version": 1, "runs": str(build / "runs"), "lock": str(build / "machine.lock.d"),
                                  "busy_markers": [], "memory_start_mb": 0, "memory_floor_mb": 0,
                                  "bootstrapSourceChecks": {"enabled": True, "timeout": 3600, "keepRuns": 20}}, indent=2),
                      encoding="utf-8")
    sys.path.insert(0, str(checkout))
    from tools.lmx_dev.runner import Runner

    revision = subprocess.run(["git", "-C", str(checkout), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    print("%s: %s at %s; %d cases" % (tag, checkout, revision[:9], len(cases)), flush=True)
    runner = Runner(checkout, config)
    summary, receipts = runner.translate_batch("lmx-dev/kernel-3/tests/syntax_check.lm2", cases, Event(), keep_runs=20, jobs=1)
    run = Path(summary.get("runDirectory") or "")
    print(json.dumps({key: summary.get(key) for key in ("execution", "result", "durationSeconds", "peakRssMiB", "message",
                                                        "runDirectory", "slot")}, ensure_ascii=False))
    written = sorted(receipt.get("case") for receipt in receipts.values() if receipt.get("result") == "passed")
    print("cases passed:", len(written), "of", len(cases))
    for name, receipt in sorted(receipts.items()):
        if receipt.get("result") != "passed":
            print("  ", name, receipt.get("result"), str(receipt.get("message") or "")[:300])
    if run.is_dir():
        (out / tag / "batch.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
        (out / tag / "run.txt").write_text(str(run), encoding="utf-8")
        return 0 if summary.get("result") == "passed" else 1
    return 1


if __name__ == "__main__":
    import subprocess
    import tempfile
    sys.exit(main())

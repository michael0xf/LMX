"""The gate of a series that adds code to the kernel and changes nothing for the others: the eight cases of the entry (the six natives of
the Thread, recipe, platform_file) translated in ONE batch by the service of a checkout, on each of two trees (before: main alone; after:
main with the series), and the C of each case compared between the two. Equal C means an equal binary and an equal run; where the C
differs, the cases are run on both sides (thread_gate.py).

Usage: python gate_batch.py <checkout> <tag> [<out folder>]
       python gate_batch.py --compare <run folder before> <run folder after>
Prints the run folder of the batch and the summary. One process: about 710 MiB and seven minutes for the kernel closure.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys
from threading import Event

EIGHT = [("s191t_callback", r"CallbackCheck\check\run"), ("s191t_executor_mail", r"ExecutorMailCheck\run"),
         ("s191t_mail", r"MailCheck\run"), ("s191t_running", r"RunningCheck\run"), ("s191t_thread", r"ThreadCheck\run"),
         ("s191t_translation_service_start", r"TranslationServiceStartCheck\run"), ("s191t_recipe", r"RecipeCheck\run"),
         ("s191t_platform_file", r"PlatformFileCheck\run")]


def compare(before: Path, after: Path) -> int:
    """The C of each case on the two sides: equal or not, with the hashes."""
    same = 0
    for tag, _ in EIGHT:
        rows = []
        for side in (before, after):
            found = sorted(side.glob(f"*/{tag}/output.c")) + sorted(side.glob(f"{tag}/output.c"))
            rows.append(hashlib.sha256(found[0].read_bytes()).hexdigest()[:16] if len(found) == 1 else "-")
        equal = rows[0] == rows[1] and rows[0] != "-"
        same += equal
        print("%-40s %s %s" % (tag, "EQUAL  " if equal else "DIFFERS", " ".join(rows)))
    print("%d of %d cases with the same C on both sides" % (same, len(EIGHT)))
    return 0 if same == len(EIGHT) else 1


def main() -> int:
    if len(sys.argv) > 1 and sys.argv[1] == "--compare":
        return compare(Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve())
    if len(sys.argv) < 3:
        print(__doc__.split("\n")[0])
        return 2
    checkout, tag = Path(sys.argv[1]).resolve(), sys.argv[2]
    out = Path(sys.argv[3]).resolve() if len(sys.argv) > 3 else Path(tempfile.gettempdir()) / "lmx_coder_assemble" / "gate"
    (out / tag).mkdir(parents=True, exist_ok=True)
    build = checkout / "build/lmx_dev"
    config = out / tag / "source-check.config.json"
    config.write_text(json.dumps({"version": 1, "runs": str(build / "runs"), "lock": str(build / "machine.lock.d"),
                                  "busy_markers": [], "memory_start_mb": 0, "memory_floor_mb": 0,
                                  "bootstrapSourceChecks": {"enabled": True, "timeout": 3600, "keepRuns": 20}}, indent=2),
                      encoding="utf-8")
    sys.path.insert(0, str(checkout))
    from tools.lmx_dev.runner import Runner

    runner = Runner(checkout, config)
    summary, receipts = runner.translate_batch("lmx-dev/kernel-3/tests/syntax_check.lm2", EIGHT, Event(), keep_runs=20, jobs=1)
    run = Path(summary.get("runDirectory") or "")
    print(json.dumps({key: summary.get(key) for key in ("execution", "result", "durationSeconds", "peakRssMiB", "message",
                                                        "runDirectory", "slot")}, ensure_ascii=False))
    written = sorted(receipt.get("case") for receipt in receipts.values() if receipt.get("result") == "passed")
    print("cases passed:", len(written), "of", len(EIGHT))
    for name, receipt in sorted(receipts.items()):
        if receipt.get("result") != "passed":
            print("  ", name, receipt.get("result"), str(receipt.get("message") or "")[:300])
    if run.is_dir():
        (out / tag / "batch.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
        (out / tag / "run.txt").write_text(str(run), encoding="utf-8")
        return 0 if summary.get("result") == "passed" else 1
    return 1


if __name__ == "__main__":
    import tempfile
    sys.exit(main())

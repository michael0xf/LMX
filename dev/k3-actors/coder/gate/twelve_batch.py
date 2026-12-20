"""The twelve cases of the pairs of a kernel change, translated in ONE batch by the service of a checkout: the AFTER side.
The BEFORE side is the batch that was run on the commit before the change.

Usage: python twelve_batch.py <checkout> <config.json> [<tag>]

`<config.json>` is the configuration of a run of the service (thread_gate.py writes one beside its results): its `runs`
folder receives the batch. The tags are `s191t_<case>`, as in the batches of the coordinated Windows route, so that the
script of the pairs finds `<run>/s191t_<case>/output.c` behind the prefix `<run>/s191t_`. Prints the run folder and the
summary. One process: about 710 MiB and seven minutes for the kernel closure.
"""
from __future__ import annotations

import json
from pathlib import Path
import sys
from threading import Event

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))  # dev/k3-actors/coder/gate/twelve_batch.py

TWELVE = [("s191t_reader_check", r"ReaderCheck\run"), ("s191t_kernel_lines", r"KernelLinesCheck\run"),
          ("s191t_lower_draft", r"LowerDraftCheck\run"), ("s191t_typing", r"TypingCheck\run"),
          ("s191t_expression", r"ExpressionCheck\run"), ("s191t_static", r"StaticCheck\run"),
          ("s191t_physical", r"PhysicalCheck\run"), ("s191t_printer", r"PrinterCheck\run"),
          ("s191t_binding", r"BindingCheck\run"), ("s191t_lower_run", r"LowerRunCheck\run"),
          ("s191t_conversion", r"ConversionCheck\run"), ("s191t_builder_pair", r"BuilderPairCheck\run")]


def main() -> int:
    checkout, config = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    tag = sys.argv[3] if len(sys.argv) > 3 else "twelve"
    from tools.lmx_dev.runner import Runner

    runner = Runner(checkout, config)
    summary, receipts = runner.translate_batch("lmx-dev/kernel-3/tests/syntax_check.lm2", TWELVE, Event(), keep_runs=20, jobs=1)
    run = Path(summary.get("runDirectory") or "")
    print(json.dumps({key: summary.get(key) for key in ("execution", "result", "durationSeconds", "peakRssMiB", "message",
                                                        "runDirectory", "slot")}, ensure_ascii=False))
    written = sorted(receipt.get("case") for receipt in receipts.values() if receipt.get("result") == "passed")
    print("cases passed:", len(written), "of", len(TWELVE))
    if summary.get("runDirectory") and run.is_dir():
        (run.parent / f"{tag}.batch.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0 if summary.get("result") == "passed" else 1


if __name__ == "__main__":
    sys.exit(main())

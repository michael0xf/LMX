"""Write source-only sample evidence; never manufacture a kernel-3 golden."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))
from tools.astra_mcp.documentation_backend import run_parser


def main(samples, argv, historical_source):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Optional JSON report; default is stdout")
    args = parser.parse_args(argv)
    sources = [{"source": name, "text": text} for name, text in samples.items()]
    syntax = run_parser(ROOT, sources)
    records = [{"name": name, "source": text,
                "sourceSha256": hashlib.sha256(text.encode()).hexdigest(),
                "expectation_status": "PENDING_KERNEL3", "execution": "NOT_RUN"}
               for name, text in samples.items()]
    report = {"format": "lmx-pending-parser-samples-1", "samples": records, "syntax": syntax,
              "historicalSource": historical_source, "kernel3GoldenGenerated": False}
    output = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(output)
        print(json.dumps({"samples": len(records), "output": str(args.output),
                          "expectation_status": "PENDING_KERNEL3"}))
    else:
        print(output, end="")

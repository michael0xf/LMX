#!/usr/bin/env python3
"""Component checks for this copy on Linux LP64. No installation or source rewriting."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

DRAFT = Path(__file__).resolve().parent
ROOT = DRAFT.parents[3]
ENTRIES = (
    r"DraftChecks\run", r"NamesCheck\run", r"MemoryCheck\run", r"OwnershipCheck\run",
    r"LexerCheck\run", r"ParserOutputCheck\run", r"ParserStreamCheck\run", r"PrinterCheck\run",
    r"ExpressionCheck\run", r"BindingCheck\run", r"LowerCheck\offsets",
    r"TypingCheck\run", r"StaticCheck\run", r"ArrayCheck\run", r"L1GraphCheck\run", r"L1EmitExprCheck\run",
)


def inventory():
    """Current spelling/structure check, without flattening declaration groups."""
    sys.path.insert(0, str(ROOT))
    from tools.astra_mcp.documentation_backend import run_parser
    sources = [{"source": str(path.relative_to(ROOT)), "text": path.read_text(encoding="utf-8")}
               for section in ("kernel", "tests", "cases")
               for path in sorted((DRAFT / section).rglob("*.lm2"))]
    result = run_parser(ROOT, sources)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if result.get("execution") != "completed" or any(row["errors"] or row["unsupported"] for row in result.get("results", [])):
        raise ValueError("The staged draft has unresolved syntax; this is not a native acceptance result")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("entries", nargs="*", help="LMX entry points to run in place of the default set")
    parser.add_argument("--cc", default="gcc", help="native C99 compiler on Linux LP64")
    parser.add_argument("--translate-only", action="store_true")
    parser.add_argument("--inventory", action="store_true", help="check declaration parsing and count fields")
    args = parser.parse_args()
    if args.inventory:
        inventory()
        return 0
    with TemporaryDirectory(prefix="astra-") as tmp:
        folder = Path(tmp)
        entries = args.entries or ENTRIES
        batch = [
            {"case": name, "entry": name, "output": str(folder / f"{i}.c"),
             "manifest": str(folder / f"{i}.json")}
            for i, name in enumerate(entries)
        ]
        manifest = folder / "batch.json"
        manifest.write_text(json.dumps(batch), encoding="utf-8")
        subprocess.run(
            [sys.executable, "-B", DRAFT / "bootstrap_astra.py", DRAFT / "kernel", DRAFT / "tests",
             "--target-os", "linux", "--data-model", "lp64", "--batch", manifest],
            cwd=ROOT, check=True,
        )
        if args.translate_only:
            return 0
        errors = []
        for item in batch:
            exe = Path(item["output"]).with_suffix("")
            subprocess.run([args.cc, "-std=c99", "-pthread", item["output"], "-lm", "-latomic",
                            "-o", exe], cwd=ROOT, check=True)
            result = subprocess.run([exe], cwd=ROOT, env={**os.environ, "LMX_KERNEL_TEST_ROOT": str(ROOT)})
            print(item["entry"], result.returncode, flush=True)
            if result.returncode:
                errors.append(item["entry"])
        if errors:
            print("Failed:", ", ".join(errors), file=sys.stderr)
            return 1
        print(f"BOOTSTRAP_SUBSET_PASS {len(entries)}/{len(entries)}; full kernel-3 model is not certified")
        return 0


if __name__ == "__main__":
    sys.exit(main())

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
    """Check the declaration adapter and count fields, including the isolated case."""
    from bootstrap_astra import parse_source, syntax, type_start

    def statements(items):
        for item in items:
            yield item
            yield from statements(item.children)

    def tokens(source):
        return [tuple(t.text for t in item.tokens) for item in parse_source(source)]

    samples = [
        ("int: a b c := 1", [("int", ":", "a"), ("int", ":", "b"), ("int", ":", "c", "1")]),
        ("int: a := f(1, 2), b := 3", [("int", ":", "a", "f", "(", "1", ",", "2", ")"),
                                        ("int", ":", "b", "3")]),
        ("int:\n    a := 0\n    b := 2\n    c",
         [("int", ":", "a", "0"), ("int", ":", "b", "2"), ("int", ":", "c")]),
        ("int(x)", [("int", "(", "x", ")")]),
        ("T: arg", [("T", ":", "arg")]),
    ]
    for source, expected in samples:
        if tokens(source) != expected:
            raise ValueError(f"unexpected declaration view: {source}")
    files = fields = initialized = 0
    for section in ("kernel", "tests", "cases"):
        for path in sorted((DRAFT / section).rglob("*.lm2")):
            files += 1
            for item in statements(parse_source(path.read_text(encoding="utf-8"), str(path))):
                parts = item.tokens
                if [t.text for t in parts[:2]] == ["const", ":"]:
                    parts = parts[2:]
                if not type_start(parts):
                    continue
                colon = syntax.head_colon(parts)
                if colon and colon + 1 < len(parts):
                    fields += 1
                    initialized += int(colon + 2 < len(parts))
    print(f"Files {files}, fields {fields}, initializers {initialized}")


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
        print(f"PASS {len(entries)}/{len(entries)}")
        return 0


if __name__ == "__main__":
    sys.exit(main())

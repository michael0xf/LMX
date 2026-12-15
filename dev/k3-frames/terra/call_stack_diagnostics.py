"""Run fixed-bootstrap call-stack cases at two optimisation levels, one at a time."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[3]
BOOTSTRAP = ROOT / "lmx-dev/bootstrap/bootstrap.py"
FIXTURES = ROOT / "lmx-dev/bootstrap/tests/fixtures"
CASES = (
    ("direct", ROOT / "lmx-dev/review/fable/probes/p01_own_formal_recursion.lm2", "Demo\\run", 120),
    ("typed_receiving", FIXTURES / "call_frame_typed_receiving.lm2", "probe\\run", 48),
    ("omission", FIXTURES / "call_frame_lazy.lm2", "probe\\run", 0),
    ("typed_reuse", FIXTURES / "call_stack_typed_reuse.lm2", "probe\\run", 0),
    ("callback_reuse", FIXTURES / "call_stack_callback_reuse.lm2", "probe\\run", 0),
    ("typed_depth", FIXTURES / "call_stack_typed_depth.lm2", "probe\\run", 0),
    ("marker_alignment", FIXTURES / "call_stack_marker_alignment.lm2", "probe\\run", 3),
    ("typed_alignment", FIXTURES / "call_stack_typed_alignment.lm2", "probe\\run", 35),
)


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(argv, timeout=60):
    return subprocess.run([str(a) for a in argv], stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                          timeout=timeout, check=False)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True, help="generated build/test output directory")
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    report = []
    for name, source, entry, expected in CASES:
        output = args.out / (name + ".c")
        translated = run([sys.executable, "-B", BOOTSTRAP, source, "--entry", entry,
                          "--data-model", "llp64", "--target-os", "win", "-o", output])
        if translated.returncode:
            raise RuntimeError(f"{name}: translation failed: {translated.stderr.decode(errors='replace')}")
        code = output.read_bytes()
        if b"unsigned char call_storage[" in code or b"unsigned char storage[entry->storage_size" in code:
            raise RuntimeError(f"{name}: old dynamic-call character array remains")
        results = []
        for opt, flags in (("O0", ["-std=c99", "-O0"]),
                           ("O2-level3", ["-std=c99", "-O2", "-fstrict-aliasing", "-Wstrict-aliasing"]),
                           ("O2-level1", ["-std=c99", "-O2", "-fstrict-aliasing", "-Wstrict-aliasing=1"])):
            exe = args.out / (name + "-" + opt + ".exe")
            compiled = run(["gcc", *flags, output, "-o", exe, "-pthread"])
            warnings = args.out / (name + "-" + opt + ".warnings.txt")
            warnings.write_bytes(compiled.stderr)
            if compiled.returncode:
                raise RuntimeError(f"{name}/{opt}: C compile failed: {compiled.stderr.decode(errors='replace')}")
            if opt == "O2-level3" and compiled.stderr:
                raise RuntimeError(f"{name}/{opt}: warnings: {compiled.stderr.decode(errors='replace')}")
            process = run([exe], timeout=30)
            if process.returncode != expected or process.stderr:
                raise RuntimeError(f"{name}/{opt}: exit={process.returncode}, expected={expected}, "
                                   f"stderr={process.stderr.decode(errors='replace')}")
            results.append({"flags": flags, "exit": process.returncode,
                            "stdout": process.stdout.decode(errors="replace"),
                            "warning_lines": sum(b"warning:" in line for line in compiled.stderr.splitlines()),
                            "warnings_sha256": sha(warnings), "warnings": warnings.name})
        if any(item["stdout"] != results[0]["stdout"] or item["exit"] != results[0]["exit"] for item in results[1:]):
            raise RuntimeError(f"{name}: optimisation changed observations")
        report.append({"case": name, "source_sha256": sha(source), "c_sha256": sha(output), "runs": results})
    (args.out / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False))


if __name__ == "__main__":
    main()

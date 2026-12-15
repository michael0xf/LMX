"""Compile the native L1 emitter, then compile and run its emitted C.

Run only in an approved native window, after a non-stale translation of
ShapeL1Roundtrip. The receipt distinguishes each leg of the round trip.
"""
from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import sys
import time
from pathlib import Path


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    gate = Path(__file__).resolve().parent
    summary = json.loads((gate / "translate.stdout.json").read_text(encoding="utf-8-sig"))
    translation = json.loads(Path(summary["receipt"]).read_text(encoding="utf-8-sig"))
    if translation.get("result") != "passed" or translation.get("stale") is not False:
        raise SystemExit("the emitter translation did not pass with current inputs")
    artifacts = translation.get("artifacts", {})
    candidates = [(Path(path), digest) for path, digest in artifacts.items() if path.endswith("output.c")]
    if len(candidates) != 1 or sha(candidates[0][0]) != candidates[0][1]:
        raise SystemExit("the translated emitter C is missing, ambiguous or changed")
    compiler = shutil.which("gcc")
    if not compiler:
        raise SystemExit("gcc is unavailable")
    compiler_path = Path(compiler)
    emitter_c = candidates[0][0]
    emitter = gate / "shape_emitter.exe"
    generated_c = gate / "shape_generated.c"
    generated_exe = gate / "shape_generated.exe"
    receipt = {"translationRunId": translation.get("runId"), "emitterC": str(emitter_c),
               "emitterCSha256": sha(emitter_c), "compiler": compiler,
               "compilerSha256": sha(compiler_path), "steps": {}}

    def step(name: str, argv: list[str]) -> bytes | None:
        start = time.monotonic()
        try:
            proc = subprocess.run(argv, cwd=gate, capture_output=True, timeout=900)
        except subprocess.TimeoutExpired:
            receipt["steps"][name] = {"timeout": True, "seconds": round(time.monotonic() - start, 3)}
            return None
        (gate / (name + ".stdout")).write_bytes(proc.stdout)
        (gate / (name + ".stderr")).write_bytes(proc.stderr)
        receipt["steps"][name] = {"exit": proc.returncode, "seconds": round(time.monotonic() - start, 3),
                                  "argv": argv}
        return proc.stdout if proc.returncode == 0 else None

    emitter_ok = step("compile_emitter", [compiler, "-std=c99", "-O0", str(emitter_c), "-o", str(emitter), "-lm"])
    if emitter_ok is not None:
        text = step("run_emitter", [str(emitter)])
        if text:
            generated_c.write_bytes(text)
            receipt["generatedC"] = str(generated_c)
            receipt["generatedCSha256"] = sha(generated_c)
            compiled = step("compile_generated", [compiler, "-std=c99", "-Wall", "-Wextra", "-pedantic-errors",
                                                   str(generated_c), "-o", str(generated_exe)])
            if compiled is not None:
                step("run_generated", [str(generated_exe)])
    receipt["compilerStale"] = sha(compiler_path) != receipt["compilerSha256"]
    receipt["emitterCStale"] = sha(emitter_c) != receipt["emitterCSha256"]
    receipt["generatedCStale"] = ("generatedCSha256" in receipt
                                   and sha(generated_c) != receipt["generatedCSha256"])
    receipt["passed"] = (not receipt["compilerStale"] and not receipt["emitterCStale"]
                         and not receipt["generatedCStale"]
                         and receipt["steps"].get("run_generated", {}).get("exit") == 0)
    (gate / "roundtrip.receipt.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(receipt, ensure_ascii=False))
    return 0 if receipt["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())

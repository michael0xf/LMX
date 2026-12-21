#!/usr/bin/env python3
"""Re-run pinned BEFORE/AFTER C outputs with a complete common BEFORE root.

Usage: python3 terra_natives_rerun.py C_ROOT CALLBACK_C_ROOT BEFORE_ROOT NEW_OUT

C_ROOT contains b/<case>.c and n/<case>.c; callback's corrected files are
read from CALLBACK_C_ROOT. NEW_OUT must not exist. No input is modified.
Run inside WSL under the caller's overall timeout; this program also limits
each compiler and native invocation independently.
"""

import hashlib
import json
import os
import resource
import subprocess
import sys
import time
from pathlib import Path


CASES = (
    ("reader_check", "ReaderCheck\\run"),
    ("kernel_lines", "KernelLinesCheck\\run"),
    ("static_rules", "StaticRulesCheck\\run"),
    ("fold", "FoldCheck\\run"),
    ("printer", "PrinterCheck\\run"),
    ("physical", "PhysicalCheck\\run"),
    ("arrays", "ArrayCheck\\run"),
    ("l1_unit", "L1UnitCheck\\run"),
    ("walk_check", "WalkCheck\\run"),
    ("l1_emit_expr", "L1EmitExprCheck\\run"),
    ("l1_receivers", "L1ReceiversCheck\\run"),
    ("l1_two_routes", "L1TwoRoutes\\run"),
    ("l1_emit_decl", "L1EmitDeclCheck\\run"),
    ("l1_emit_stmt", "L1EmitStmtCheck\\run"),
    ("forms", "FormsCheck\\run"),
    ("builder_pair", "BuilderPairCheck\\run"),
    ("l1_emit_fn", "L1EmitFnCheck\\run"),
    ("definition_collision_check", "DefinitionCollisionCheck\\run"),
    ("thread", "ThreadCheck\\run"),
    ("mail", "MailCheck\\run"),
    ("callback", "CallbackCheck\\check\\run"),
    ("running", "RunningCheck\\run"),
    ("extents", "ExtentsCheck\\run"),
    ("p0_square_terminal", "P0SquareTerminalCheck\\run"),
    ("conversion", "ConversionCheck\\run"),
    ("memory", "MemoryCheck\\run"),
)
TCC_ROOT = Path("/home/mtk/.local/opt/lmx-tcc-jammy/root/usr")
TCC = TCC_ROOT / "bin/tcc"
TCC_LIB = TCC_ROOT / "lib/x86_64-linux-gnu/tcc"
ATOMIC = Path("/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0")
TCC_SHA = "fb07d3c3d5d2ee7fbc5821dbe870c7651aea8f41dc38c089c5dcbb266f62ba89"
ATOMIC_SHA = "d4a3c900a38ad280bb34003fbf8326fff53229d4bc4fc368bd48783b74680a36"
LIMIT_BYTES = 1241088 * 1024
MIN_AVAILABLE_MIB = 1724


def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as src:
        for chunk in iter(lambda: src.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def equal_bytes(left, right):
    with left.open("rb") as a, right.open("rb") as b:
        while True:
            x, y = a.read(1024 * 1024), b.read(1024 * 1024)
            if x != y:
                return False
            if not x:
                return True


def wait_memory(stage):
    last_message = 0.0
    while True:
        available = None
        for line in Path("/proc/meminfo").read_text().splitlines():
            if line.startswith("MemAvailable:"):
                available = int(line.split()[1]) // 1024
                break
        if available is None:
            raise RuntimeError("MemAvailable is missing")
        if available >= MIN_AVAILABLE_MIB:
            print(f"START {stage}: available_mib={available}", flush=True)
            return available
        now = time.monotonic()
        if now - last_message >= 60:
            print(f"WAIT {stage}: available_mib={available}", flush=True)
            last_message = now
        time.sleep(5)


def invoke(command, seconds, label, folder, cwd, env):
    available = wait_memory(label)
    prefix = folder / label
    argv = ["/usr/bin/time", "-f", "peak_kib=%M elapsed_s=%e exit=%x",
            "-o", str(prefix) + ".time", "timeout", str(seconds), *command]
    with open(str(prefix) + ".stdout", "wb") as out, open(str(prefix) + ".stderr", "wb") as err:
        completed = subprocess.run(argv, cwd=cwd, env=env, stdout=out, stderr=err, check=False)
    result = {"exit": completed.returncode, "available_mib_before": available,
              "stdout": str(prefix) + ".stdout", "stderr": str(prefix) + ".stderr",
              "time": str(prefix) + ".time"}
    print(f"DONE {label}: exit={completed.returncode}", flush=True)
    return result


def main():
    if len(sys.argv) != 5:
        raise SystemExit(__doc__)
    c_root, callback_root, before, out = (Path(x).resolve() for x in sys.argv[1:])
    if out.exists():
        raise SystemExit(f"output already exists: {out}")
    if not before.is_dir() or not (before / "tests/parser/current/empty_vertical_body.lmx").is_file():
        raise SystemExit("BEFORE root lacks the parser corpus")
    kernel = before / "lmx-dev/kernel-3/kernel"
    tests = before / "lmx-dev/kernel-3/tests"
    if not kernel.is_dir() or not tests.is_dir():
        raise SystemExit("BEFORE root lacks kernel or tests")
    if sha256(TCC) != TCC_SHA or sha256(ATOMIC) != ATOMIC_SHA:
        raise SystemExit("pinned TinyCC or libatomic hash differs")

    inputs = {}
    for case, entry in CASES:
        for side in ("b", "n"):
            root = callback_root if case == "callback" else c_root
            source = root / side / (case + ".c")
            if not source.is_file():
                raise SystemExit(f"missing input C: {source}")
            inputs[f"{side}/{case}"] = {"path": str(source), "sha256": sha256(source), "entry": entry}

    module_paths = sorted(kernel.glob("*.lm2")) + sorted(tests.glob("*.lm2"))
    modules = ";".join(str(p.relative_to(before)) for p in module_paths)
    if not module_paths:
        raise SystemExit("empty BEFORE module list")
    old_soft, old_hard = resource.getrlimit(resource.RLIMIT_AS)
    if old_hard != resource.RLIM_INFINITY and old_hard < LIMIT_BYTES:
        raise SystemExit("inherited address-space hard limit is below requested limit")
    resource.setrlimit(resource.RLIMIT_AS, (LIMIT_BYTES, LIMIT_BYTES))

    out.mkdir(parents=False, exist_ok=False)
    (out / "b").mkdir()
    (out / "n").mkdir()
    env_base = os.environ.copy()
    env_base.update({"LMX_KERNEL_TEST_ROOT": str(before), "LMX_KERNEL_TEST_MODULES": modules})
    summary = {"before_root": str(before), "c_root": str(c_root), "callback_c_root": str(callback_root),
               "limit_kib": LIMIT_BYTES // 1024, "tcc_sha256": TCC_SHA, "libatomic_sha256": ATOMIC_SHA,
               "module_count": len(module_paths), "modules": modules, "inputs": inputs, "cases": []}

    def save():
        temporary = out / "summary.json.tmp"
        temporary.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        os.replace(temporary, out / "summary.json")

    save()
    for case, entry in CASES:
        case_result = {"case": case, "entry": entry, "sides": {}}
        summary["cases"].append(case_result)
        for side in ("b", "n"):
            folder = out / side
            info = inputs[f"{side}/{case}"]
            source = Path(info["path"])
            side_result = {"source": str(source), "source_sha256": info["sha256"]}
            case_result["sides"][side] = side_result
            if sha256(source) != info["sha256"]:
                side_result["unavailable"] = "input C changed before compile"
                continue
            exe = folder / (case + ".exe")
            compile_result = invoke(
                [str(TCC), "-std=c99", "-B" + str(TCC_LIB), "-DLMX_USE_LIBATOMIC=1",
                 "-DLMX_USE_PTHREAD_TLS=1", str(source), "-o", str(exe), "-pthread", str(ATOMIC), "-lm"],
                120, case + ".compile", folder, before, env_base)
            side_result["compile"] = compile_result
            if compile_result["exit"] != 0 or not exe.is_file():
                side_result["unavailable"] = "compile failed, timed out, or produced no executable"
                continue
            if sha256(source) != info["sha256"]:
                side_result["unavailable"] = "input C changed during compile"
                continue
            env = env_base.copy()
            env["LMX_KERNEL_TEST_CASE"] = case
            native = invoke([str(exe)], 1200, case + ".native", folder, before, env)
            native["stdout_sha256"] = sha256(Path(native["stdout"]))
            native["executable_sha256"] = sha256(exe)
            side_result["native"] = native
            if native["exit"] in (124, 137) or native["exit"] < 0:
                side_result["unavailable"] = "native timed out or was killed"
        left, right = case_result["sides"]["b"], case_result["sides"]["n"]
        if "unavailable" in left or "unavailable" in right:
            verdict = "UNAVAILABLE"
        elif (left["native"]["exit"] == right["native"]["exit"] and
              left["native"]["stdout_sha256"] == right["native"]["stdout_sha256"] and
              equal_bytes(Path(left["native"]["stdout"]), Path(right["native"]["stdout"]))):
            verdict = "EQUAL_ZERO" if left["native"]["exit"] == 0 else "EQUAL_NONZERO"
        else:
            verdict = "DIFFERENT"
        case_result["verdict"] = verdict
        print(f"PAIR {case}: {verdict}", flush=True)
        save()
    summary["complete"] = True
    summary["equal_zero"] = sum(c["verdict"] == "EQUAL_ZERO" for c in summary["cases"])
    summary["equal_nonzero"] = sum(c["verdict"] == "EQUAL_NONZERO" for c in summary["cases"])
    summary["different"] = sum(c["verdict"] == "DIFFERENT" for c in summary["cases"])
    summary["unavailable"] = sum(c["verdict"] == "UNAVAILABLE" for c in summary["cases"])
    save()
    return 1 if summary["different"] or summary["unavailable"] else 0


if __name__ == "__main__":
    raise SystemExit(main())

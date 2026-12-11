"""Run the emitted probes and verify that disabling signature comparison loses all eight refusals.

Pass the report.json from a completed draft run that included lower and lower_run.
Reports, logs and binaries go under build. The mutated source snapshot is disposable
and lives in the system temporary directory outside the repository.
"""

import argparse
import json
import os
from pathlib import Path
import re
import shutil
import sys
import tempfile
from threading import Event

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))
from tools.lmx_dev import process
from tools.lmx_dev.new_sources import settings
from tools.lmx_dev.runner import Runner, machine_lock, sha


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("--config", type=Path, default=ROOT / "build/lmx_dev/config.json")
    args = parser.parse_args()
    report = json.loads(args.report.read_text(encoding="utf-8"))
    cases = {case["case"]: case for case in report["cases"]}
    for name in ("lower", "lower_run"):
        case = cases.get(name, {})
        if case.get("result") != "passed" or case.get("stale") is not False:
            sys.exit(f"A successful and stable {name} case is required")

    case = cases["lower"]
    compiler = report["compiler"]
    compiler_prefix = compiler.get("prefix", [compiler["path"]])
    config = settings(Runner(ROOT, args.config.resolve()))
    markers = [Path(path) for path in config.get("busy_markers", [])]
    temporary_root = Path(tempfile.gettempdir()).resolve()
    if temporary_root.is_relative_to(ROOT):
        sys.exit("Set the system temporary directory outside the repository")
    build = ROOT / "build"
    build.mkdir(exist_ok=True)
    output = Path(tempfile.mkdtemp(prefix="reference-signature-mutation-", dir=build))
    print(output, flush=True)

    def run_phase(argv, name, environment):
        state, exit_code = process.execute(argv, output, environment, output / (name + ".log"), 240,
                                           Event(), config.get("memory_floor_mb", 0))
        print(f"{name}: {state}, {exit_code}", flush=True)
        if state != "completed":
            sys.exit(f"{name} did not complete")
        return exit_code

    environment = dict(os.environ)
    with machine_lock(Path(config["lock"]), markers), tempfile.TemporaryDirectory(
            prefix="lmx-signature-source-", dir=temporary_root) as scratch:
        snapshot = Path(scratch)
        source_root = ROOT / "lmx-dev/kernel-draft"
        for source in map(Path, case["sourceFiles"]):
            saved_sha = report["inputsAfter"][str(source.relative_to(ROOT))]
            destination = snapshot / source.relative_to(source_root)
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, destination)
            if sha(destination) != saved_sha:
                sys.exit(f"Source changed since the recorded check: {source}")

        fixture_root = snapshot / "acceptance-root"
        reference = Path("lmx-dev/kernel-draft/tests/lower-reference.txt")
        (fixture_root / reference).parent.mkdir(parents=True)
        shutil.copyfile(ROOT / reference, fixture_root / reference)
        print(f"Reference SHA-256: {sha(fixture_root / reference)}", flush=True)

        target = snapshot / "kernel/lower_ref.lm2"
        contents = target.read_bytes()
        start = contents.index(b"        compared:")
        end = contents.index(b"    ---", start)
        method = contents[start:end]
        original = b"            return: outcome"
        if method.count(original) != 1:
            sys.exit("Expected exactly one result to replace in the signature comparison")
        target.write_bytes(contents[:start] + method.replace(original, b"            return: 0") + contents[end:])

        probes = [sys.executable, "-I", "-B", str(Path(__file__).with_name("run_probes.py")),
                  cases["lower_run"]["execution"]["log"], str(output / "normal"), *compiler_prefix]
        if run_phase(probes, "normal-probes", environment):
            sys.exit("A normal emitted probe failed")
        generated_c = output / "lower.c"
        translate = [sys.executable, "-E", "-s", "-B", str(ROOT / "lmx-dev/bootstrap/bootstrap.py"),
                     str(snapshot / "kernel"), str(snapshot / "tests"), "--entry", case["entry"],
                     "--target-os", report["target"]["targetOs"], "--data-model", report["target"]["dataModel"],
                     "-o", str(generated_c)]
        if run_phase(translate, "translate", environment):
            sys.exit("The mutation did not translate")
        executable = output / ("lower.exe" if os.name == "nt" else "lower")
        command = case["compilation"]["argv"][:-3]
        if run_phase([*command, str(generated_c), "-o", str(executable)], "compile", environment):
            sys.exit("The mutation did not compile")
        mutant_environment = {**environment, **case["environment"], "LMX_KERNEL_TEST_ROOT": str(fixture_root)}
        exit_code = run_phase([str(executable)], "mutated-lower", mutant_environment)

    log = (output / "mutated-lower.log").read_text(encoding="utf-8", errors="replace")
    failures = re.findall(r"^failed case:\n([^\n]+)", log, re.MULTILINE)
    expected = {"refuse_reference_signature_" + name for name in
                ("count", "type", "result", "default", "write", "actual", "array_extent", "nested")}
    if exit_code != 3 or len(failures) != len(expected) or set(failures) != expected:
        sys.exit(f"Expected eight failed signature checks, got exit {exit_code} and {failures}")
    print("All eight signature cases detected the disabled comparison", flush=True)


if __name__ == "__main__":
    main()

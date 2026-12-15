"""Run the emitted probes and verify that disabling signature comparison loses all eight refusals.

Pass the report.json from a completed draft run that included lower and lower_run.
Reports, logs and binaries go under build. The mutated source snapshot is disposable
and lives in the system temporary directory outside the repository.
"""

import argparse
import hashlib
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
sys.path.insert(0, str(Path(__file__).resolve().parent))
from run_probes import atomic_policy, atomic_provider, report_compiler


def check_reference_fixture(report, path, reference):
    """Keep legacy receipts usable, but require recorded fixture bytes for structured reports."""
    actual = sha(Path(path))
    inventory = report.get("inputsAfter")
    reference_key = str(reference).replace("\\", "/")
    matches = ([value for key, value in inventory.items()
                if isinstance(key, str) and key.replace("\\", "/") == reference_key]
               if isinstance(inventory, dict) else [])
    if len(matches) > 1:
        raise ValueError("Ambiguous duplicate lower-reference fixture keys in the report")
    recorded = matches[0] if matches else None
    if recorded is None:
        if "compileFlags" in report.get("compiler", {}):
            raise ValueError("Structured report does not pin the lower-reference fixture")
        return actual, False
    if not isinstance(recorded, str) or recorded.lower() != actual.lower():
        raise ValueError("Lower-reference fixture differs from the recorded SHA-256")
    return actual, True


def snapshot_probe_log(report, case, destination):
    """Verify, copy and recheck the lower_run log before consuming its emitted C."""
    execution = case.get("execution", {})
    log = execution.get("log")
    if not isinstance(log, str) or not log:
        raise ValueError("Lower-run execution log path is missing")
    expected = execution.get("logSha256")
    structured = "compileFlags" in report.get("compiler", {})
    if expected is None:
        if structured:
            raise ValueError("Structured report does not pin the lower-run log")
    elif (not isinstance(expected, str) or len(expected) != 64 or
          any(character not in "0123456789abcdefABCDEF" for character in expected)):
        raise ValueError("Invalid lower-run log SHA-256 in report")
    source = Path(log)
    before = sha(source)
    if expected is not None and before.lower() != expected.lower():
        raise ValueError("Lower-run log differs from the recorded SHA-256")
    destination = Path(destination)
    if destination.exists():
        raise ValueError("Probe log snapshot already exists")
    shutil.copyfile(source, destination)
    copied = sha(destination)
    if copied != before or (expected is not None and copied.lower() != expected.lower()):
        raise ValueError("Lower-run log changed while it was copied")
    return copied, expected is not None


def mutation_compile_phase(call, source, source_sha, provider, receipt, receipt_path):
    """Record compile and input/provider postflight even if launching the compiler fails."""
    result, primary, errors = None, None, []
    try:
        result = call()
    except BaseException as error:
        primary = error
    finally:
        if provider is not None:
            try:
                atomic_provider.check_provider(provider)
            except (ValueError, OSError, KeyError) as error:
                errors.append(str(error))
        try:
            atomic_provider.inspect_c(source, source_sha)
        except (ValueError, OSError, KeyError) as error:
            errors.append(str(error))
        receipt["compilationExit"] = result
        if primary is not None:
            receipt["compilationError"] = f"{type(primary).__name__}: {primary}"
        if errors:
            receipt["stale"] = True
            receipt["compilePostflightErrors"] = errors
        try:
            Path(receipt_path).write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
        except OSError as error:
            if primary is None:
                raise
            print(f"Could not save mutation compilation receipt: {error}", file=sys.stderr)
    if primary is not None:
        raise primary
    if errors:
        detail = f"C compilation failed ({result}); " if result else ""
        raise ValueError(detail + "postflight: " + "; ".join(errors))
    return result


def mutation_execution_phase(call, source, source_sha, executable, provider, marker,
                             case_dir, environment, receipt, receipt_path):
    """Keep the primary execution error while recording every postflight result."""
    result, primary, errors = None, None, []
    try:
        result = call()
    except BaseException as error:
        primary = error
    finally:
        if provider is not None:
            try:
                atomic_provider.check_provider(provider)
            except (ValueError, OSError, KeyError) as error:
                errors.append(str(error))
        try:
            atomic_provider.inspect_c(source, source_sha)
        except (ValueError, OSError, KeyError) as error:
            errors.append(str(error))
        try:
            if sha(executable) != receipt["executableSha256"]:
                errors.append("Mutant executable changed during the run")
        except (ValueError, OSError, KeyError) as error:
            errors.append(str(error))
        if marker:
            try:
                _, after = atomic_provider.loader_preflight(executable, provider, case_dir, environment)
                receipt["providerAfter"] = after
                if after != receipt["providerBefore"]:
                    errors.append("Atomic loader receipt changed during the run")
            except (ValueError, OSError, KeyError) as error:
                errors.append(str(error))
        receipt["executionExit"] = result
        if primary is not None:
            receipt["executionError"] = f"{type(primary).__name__}: {primary}"
        if errors:
            receipt["stale"] = True
            receipt["postflightErrors"] = errors
        try:
            Path(receipt_path).write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
        except OSError as error:
            if primary is None:
                raise
            print(f"Could not save mutation execution receipt: {error}", file=sys.stderr)
    if primary is not None:
        raise primary
    if errors:
        raise SystemExit("; ".join(errors))
    return result


def mutation_compile_argv(report, case, source, executable):
    """Rebuild the recorded command with only its C input and output changed."""
    prefix, compile_flags, link_flags = report_compiler(report)
    recorded = case["compilation"]["argv"]
    original_source = case["artifacts"]["c"]["path"]
    original_executable = case["executable"]["path"]
    if not isinstance(recorded, list) or not all(isinstance(value, str) for value in recorded):
        raise ValueError("Invalid recorded compilation argv")
    suffix = [original_source, "-o", original_executable]
    if compile_flags is None:
        if report.get("atomicProvider") is not None:
            raise ValueError("Atomic provider requires a per-case compiler policy")
        if len(recorded) < len(prefix) + len(suffix) or recorded[:len(prefix)] != prefix or recorded[-3:] != suffix:
            raise ValueError("Legacy compilation argv does not match its compiler, C source and output")
        return [*recorded[:-3], str(source), "-o", str(executable)]
    compilation = case["compilation"]
    case_keys = ("compileFlags", "linkFlags", "atomicMarker")
    if report.get("atomicProvider") is not None and not all(key in compilation for key in case_keys):
        raise ValueError("Atomic provider requires a per-case compiler policy")
    if any(key in compilation for key in case_keys):
        if not all(key in compilation for key in case_keys):
            raise ValueError("Incomplete per-case compiler policy")
        source_sha = case["artifacts"]["c"]["sha256"]
        marker, _, actual_flags, actual_links = atomic_policy(
            report, original_source, compile_flags, link_flags, source_sha)
        if (compilation["atomicMarker"] is not marker or compilation["compileFlags"] != actual_flags or
                compilation["linkFlags"] != actual_links):
            raise ValueError("Recorded per-case compiler policy differs from the original C")
        expected = [*prefix, *actual_flags, *suffix, *actual_links]
        if recorded != expected:
            raise ValueError("Recorded compilation argv differs from the per-case compiler arguments")
        _, _, new_flags, new_links = atomic_policy(report, source, compile_flags, link_flags)
        return [*prefix, *new_flags, str(source), "-o", str(executable), *new_links]
    expected = [*prefix, *compile_flags, *suffix, *link_flags]
    if recorded != expected:
        raise ValueError("Recorded compilation argv differs from the structured compiler arguments")
    return [*prefix, *compile_flags, str(source), "-o", str(executable), *link_flags]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("--config", type=Path, default=ROOT / "build/lmx_dev/config.json")
    args = parser.parse_args()
    report_bytes = args.report.read_bytes()
    report = json.loads(report_bytes)
    report_sha = hashlib.sha256(report_bytes).hexdigest()

    def check_report():
        try:
            if sha(args.report) != report_sha:
                sys.exit("Compiler report changed during the mutation check")
        except OSError as error:
            sys.exit(f"Compiler report unavailable during the mutation check: {error}")
    cases = {case["case"]: case for case in report["cases"]}
    for name in ("lower", "lower_run"):
        case = cases.get(name, {})
        if case.get("result") != "passed" or case.get("stale") is not False:
            sys.exit(f"A successful and stable {name} case is required")

    case = cases["lower"]
    compiler = report["compiler"]
    try:
        report_compiler(report)
    except (ValueError, KeyError) as error:
        sys.exit(str(error))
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
        try:
            reference_sha, pinned = check_reference_fixture(report, fixture_root / reference, reference)
        except (ValueError, OSError) as error:
            sys.exit(str(error))
        if pinned:
            print(f"Reference SHA-256: {reference_sha} (verified)", flush=True)
        else:
            print(f"Reference SHA-256: {reference_sha} (legacy report did not pin fixture)", flush=True)

        target = snapshot / "kernel/lower_ref.lm2"
        contents = target.read_bytes()
        start = contents.index(b"        compared:")
        end = contents.index(b"    ---", start)
        method = contents[start:end]
        original = b"            return: outcome"
        if method.count(original) != 1:
            sys.exit("Expected exactly one result to replace in the signature comparison")
        target.write_bytes(contents[:start] + method.replace(original, b"            return: 0") + contents[end:])

        probe_log = snapshot / "lower-run-output.log"
        try:
            probe_log_sha, probe_log_pinned = snapshot_probe_log(report, cases["lower_run"], probe_log)
        except (ValueError, OSError) as error:
            sys.exit(str(error))
        if probe_log_pinned:
            print(f"Lower-run log SHA-256: {probe_log_sha} (verified)", flush=True)
        else:
            print(f"Lower-run log SHA-256: {probe_log_sha} (legacy report did not pin log)", flush=True)
        probes = [sys.executable, "-I", "-B", str(Path(__file__).with_name("run_probes.py")),
                  str(probe_log), str(output / "normal"),
                  "--compiler-report", str(args.report.resolve())]
        probe_environment = ({**environment, **cases["lower_run"]["environment"]}
                             if "compileFlags" in compiler else environment)
        check_report()
        try:
            probes_exit = run_phase(probes, "normal-probes", probe_environment)
        finally:
            check_report()
            try:
                if sha(probe_log) != probe_log_sha:
                    sys.exit("Lower-run log snapshot changed during the probes")
            except OSError as error:
                sys.exit(f"Lower-run log snapshot unavailable during the probes: {error}")
        if probes_exit:
            sys.exit("A normal emitted probe failed")
        generated_c = output / "lower.c"
        translate = [sys.executable, "-E", "-s", "-B", str(ROOT / "lmx-dev/bootstrap/bootstrap.py"),
                     str(snapshot / "kernel"), str(snapshot / "tests"), "--entry", case["entry"],
                     "--target-os", report["target"]["targetOs"], "--data-model", report["target"]["dataModel"],
                     "-o", str(generated_c)]
        if run_phase(translate, "translate", environment):
            sys.exit("The mutation did not translate")
        executable = output / ("lower.exe" if os.name == "nt" else "lower")
        try:
            command = mutation_compile_argv(report, case, generated_c, executable)
            per_case = "atomicMarker" in case["compilation"]
            if per_case:
                _, compile_flags, link_flags = report_compiler(report)
                marker, generated_sha, mutant_flags, mutant_links = atomic_policy(
                    report, generated_c, compile_flags, link_flags)
        except (ValueError, OSError, KeyError) as error:
            sys.exit(str(error))
        provider = report.get("atomicProvider") if per_case else None
        compile_receipt = ({"atomicMarker": marker, "sourceSha256": generated_sha,
                            "compileFlags": mutant_flags, "linkFlags": mutant_links, "argv": command,
                            "compilationLog": str(output / "compile.log"), "stale": False}
                           if per_case else None)
        try:
            compile_exit = (mutation_compile_phase(lambda: run_phase(command, "compile", environment),
                                                   generated_c, generated_sha, provider, compile_receipt,
                                                   output / "mutation-receipt.json")
                            if per_case else run_phase(command, "compile", environment))
        except (ValueError, OSError, KeyError) as error:
            sys.exit(str(error))
        if compile_exit:
            sys.exit("The mutation did not compile")
        mutant_environment = {**environment, **case["environment"], "LMX_KERNEL_TEST_ROOT": str(fixture_root)}
        provider_receipt = compile_receipt
        if provider_receipt is not None:
            provider_receipt["executableSha256"] = sha(executable)
        if (per_case and marker is not None and report["target"]["targetOs"] == "linux"
                and report["target"]["dataModel"] == "lp64"):
            soname = provider["soname"] if provider else "libatomic.so.1"
            provider_receipt["elf"] = atomic_provider.inspect_elf(executable, soname, marker)
            if marker:
                mutant_environment, before = atomic_provider.loader_preflight(
                    executable, provider, output, mutant_environment)
                provider_receipt["providerBefore"] = before
        exit_code = (mutation_execution_phase(lambda: run_phase([str(executable)], "mutated-lower",
                                                               mutant_environment),
                                             generated_c, generated_sha, executable, provider, marker,
                                             output, mutant_environment, provider_receipt,
                                             output / "mutation-receipt.json")
                     if per_case else run_phase([str(executable)], "mutated-lower", mutant_environment))
        try:
            report_compiler(report)
        except (ValueError, KeyError) as error:
            sys.exit(str(error))
        check_report()

    log = (output / "mutated-lower.log").read_text(encoding="utf-8", errors="replace")
    failures = re.findall(r"^failed case:\n([^\n]+)", log, re.MULTILINE)
    expected = {"refuse_reference_signature_" + name for name in
                ("count", "type", "result", "default", "write", "actual", "array_extent", "nested")}
    if exit_code != 3 or len(failures) != len(expected) or set(failures) != expected:
        sys.exit(f"Expected eight failed signature checks, got exit {exit_code} and {failures}")
    print("All eight signature cases detected the disabled comparison", flush=True)


if __name__ == "__main__":
    main()

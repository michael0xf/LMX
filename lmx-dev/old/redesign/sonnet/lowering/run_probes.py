r"""Compile and run every C probe printed by lower_run.

Usage: run_probes.py LOWER_RUN_OUT WORKDIR [COMPILER [COMPILER_ARG ...]]
       run_probes.py LOWER_RUN_OUT WORKDIR --compiler-report REPORT.json

The positional compiler form keeps its historical flags. A structured report
reuses the recorded compiler prefix, compile flags and link flags. Older reports
retain the historical probe flags. No form chooses a different compiler on error.
The caller owns the machine lock, including when this is called by the mutation
verifier. Each generated TinyCC unit receives its own atomic policy and receipt.
"""

import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "lmx-dev/bootstrap"))
import atomic_provider


LEGACY_FLAGS = ["-std=c99", "-Wall", "-Wextra", "-O0"]


def file_sha256(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as source:
        for chunk in iter(lambda: source.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify_binary(path, expected, label):
    if not isinstance(path, str) or not path or not isinstance(expected, str) or len(expected) != 64:
        raise ValueError(f"Missing {label} path or SHA-256 in report")
    try:
        actual = file_sha256(path)
    except OSError as error:
        raise ValueError(f"Recorded {label} is unavailable: {error}") from error
    if actual.lower() != expected.lower():
        raise ValueError(f"{label.capitalize()} differs from the recorded SHA-256")


def report_compiler(report):
    """Validate the recorded driver identity and return its prefix and flags."""
    compiler = report["compiler"]
    path = compiler["path"]
    prefix = compiler.get("prefix", [path])
    if not isinstance(prefix, (list, tuple)) or not prefix or prefix[0] != path or not all(
            isinstance(value, str) for value in prefix):
        raise ValueError("Invalid compiler prefix in report")
    verify_binary(path, compiler.get("sha256"), "compiler driver")
    if "underlying" in compiler:
        underlying = compiler["underlying"]
        if not isinstance(underlying, dict):
            raise ValueError("Invalid underlying compiler in report")
        index = underlying.get("prefixIndex")
        if type(index) is not int or index < 0 or index >= len(prefix) or prefix[index] != underlying.get("path"):
            raise ValueError("Underlying compiler path does not match its prefix index")
        verify_binary(underlying["path"], underlying.get("sha256"), "underlying compiler")
    if "compileFlags" not in compiler:
        if "linkFlags" in compiler:
            raise ValueError("Incomplete structured compiler flags in report")
        return list(prefix), None, None
    if "underlying" not in compiler:
        raise ValueError("Missing underlying compiler identity in structured report")
    compile_flags = compiler["compileFlags"]
    link_flags = compiler.get("linkFlags")
    if not isinstance(compile_flags, list) or not isinstance(link_flags, list) or not all(
            isinstance(value, str) for value in compile_flags + link_flags):
        raise ValueError("Invalid structured compiler flags in report")
    return list(prefix), list(compile_flags), list(link_flags)


def probe_compiler(arguments, environment=None):
    """Keep the old positional CLI and add a report-based form."""
    if arguments and arguments[0] == "--compiler-report":
        if len(arguments) != 2:
            raise ValueError("--compiler-report requires exactly one report path")
        report = json.loads(Path(arguments[1]).read_text(encoding="utf-8"))
        prefix, compile_flags, link_flags = report_compiler(report)
        if compile_flags is None:
            return prefix, list(LEGACY_FLAGS), []
        return prefix, compile_flags, link_flags
    env = os.environ if environment is None else environment
    return list(arguments) or [env.get("LMX_GCC", "gcc")], list(LEGACY_FLAGS), []


def atomic_policy(report, source, compile_flags, link_flags, expected_sha=None):
    """Compute this C unit's flags independently, including its immutable source hash."""
    identity = atomic_provider.inspect_c(Path(source), expected_sha)
    provider = report.get("atomicProvider")
    compiler = report["compiler"]
    target = report.get("target", {})
    tinycc_linux = (compiler.get("family") == "tcc" and target.get("targetOs") == "linux"
                    and target.get("dataModel") == "lp64")
    if compiler.get("family") == "tcc" and (target.get("targetOs") not in ("linux", "win") or
                                               target.get("dataModel") not in ("lp64", "llp64", "ilp32")):
        raise ValueError("TinyCC report lacks a valid target")
    if provider is not None:
        if not tinycc_linux:
            raise ValueError("The atomic provider requires TinyCC on Linux LP64")
        atomic_provider.check_provider(provider)
    if compiler.get("family") != "tcc":
        return None, identity["sha256"], list(compile_flags), list(link_flags)
    options = list(compiler.get("prefix", [])) + list(compile_flags) + list(link_flags)
    for index, value in enumerate(options):
        if value == "-DLMX_USE_LIBATOMIC" or value.startswith("-DLMX_USE_LIBATOMIC=") or (
                value == "-D" and index + 1 < len(options) and
                (options[index + 1] == "LMX_USE_LIBATOMIC" or
                 options[index + 1].startswith("LMX_USE_LIBATOMIC="))):
            raise ValueError("LMX_USE_LIBATOMIC is reserved for the atomic provider policy")
        if value == "-latomic" or value.startswith("-l:libatomic.") or "libatomic.so" in value:
            raise ValueError("Manual libatomic linkage is reserved for the atomic provider policy")
        if value == "-l" and index + 1 < len(options) and options[index + 1] == "atomic":
            raise ValueError("Manual libatomic linkage is reserved for the atomic provider policy")
        if value.startswith("-Wl,"):
            parts = value[4:].split(",")
            if any(part == "-latomic" or part.startswith("-l:libatomic.") or "libatomic.so" in part or
                   (part == "-l" and i + 1 < len(parts) and parts[i + 1] == "atomic")
                   for i, part in enumerate(parts)):
                raise ValueError("Manual libatomic linkage is reserved for the atomic provider policy")
    if identity["marker"]:
        if provider is None:
            raise ValueError("TinyCC C unit needs an explicit pinned atomic provider")
        return True, identity["sha256"], [*compile_flags, "-DLMX_USE_LIBATOMIC=1"], [*link_flags, provider["path"]]
    return False, identity["sha256"], list(compile_flags), list(link_flags)


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if len(args) < 2:
        raise SystemExit("Usage: run_probes.py LOWER_RUN_OUT WORKDIR [COMPILER ... | --compiler-report REPORT]")
    out = Path(args[0]).read_text(encoding="utf-8", errors="replace")
    work = Path(args[1])
    work.mkdir(parents=True, exist_ok=True)
    try:
        compiler_report, report_digest = None, None
        if args[2:3] == ["--compiler-report"]:
            if len(args) != 4:
                raise ValueError("--compiler-report requires exactly one report path")
            report_bytes = Path(args[3]).read_bytes()
            report_digest = hashlib.sha256(report_bytes).hexdigest()
            compiler_report = json.loads(report_bytes)
            compiler, compile_flags, link_flags = report_compiler(compiler_report)
            if compile_flags is None:
                compile_flags, link_flags = list(LEGACY_FLAGS), []
        else:
            compiler, compile_flags, link_flags = probe_compiler(args[2:])
        if compiler_report is not None and compiler_report.get("atomicProvider") is not None:
            target = compiler_report.get("target", {})
            if (compiler_report["compiler"].get("family") != "tcc" or target.get("targetOs") != "linux"
                    or target.get("dataModel") != "lp64"):
                raise ValueError("The atomic provider requires TinyCC on Linux LP64")
    except (ValueError, OSError, KeyError) as error:
        raise SystemExit(str(error)) from error
    results = []
    for block in out.split("=== run\n")[1:]:
        lines = block.split("\n")
        name = lines[0]
        expected = None
        for line in lines[1:3]:
            if line.startswith("expected "):
                expected = int(line.split()[1])
        body = "\n".join(lines[1:])
        if "=== c\n" not in body:
            print(f"{name}: NOT PRINTED\n" + body[:600])
            results.append(False)
            continue
        code = body.split("=== c\n", 1)[1].split("=== run")[0].split("=== end")[0]
        c_file = work / f"{name}.c"
        # Reference probes need the small registry stubs that accompany their unit.
        prelude = ""
        if name.startswith("ref_"):
            prelude = (
                "#include <stddef.h>\n#include <stdlib.h>\n"
                "typedef struct Lmx Lmx;\nstruct Lmx { Lmx * parent; size_t length; void ** storage; };\n"
                "static void * lm_stub_keys[8];\nstatic void * lm_stub_codes[8];\nstatic int lm_stub_count;\n"
                "static void lm_stub_put(void * key, void * code) { lm_stub_keys[lm_stub_count] = key; lm_stub_codes[lm_stub_count] = code; lm_stub_count++; }\n"
                "static void * lm_stub_get(void * key) { for (int i = 0; i < lm_stub_count; i++) { if (lm_stub_keys[i] == key) { return lm_stub_codes[i]; } } return 0; }\n")
        c_file.write_text(prelude + code + "\n#include <stdio.h>\nint main(void) {\n    printf(\"%d\\n\", lmx_probe());\n    return 0;\n}\n", encoding="utf-8")
        exe = work / f"{name}.exe"
        unit_flags, unit_links = compile_flags, link_flags
        unit_marker, source_sha = None, None
        provider = compiler_report.get("atomicProvider") if compiler_report else None
        if compiler_report is not None and compiler_report["compiler"].get("family") == "tcc":
            try:
                unit_marker, source_sha, unit_flags, unit_links = atomic_policy(
                    compiler_report, c_file, compile_flags, link_flags)
            except (ValueError, OSError, KeyError) as error:
                raise SystemExit(f"{name}: {error}") from error
        argv = [*compiler, *unit_flags, str(c_file), "-o", str(exe), *unit_links]
        receipt = {"source": str(c_file), "sourceSha256": source_sha, "atomicMarker": unit_marker,
                   "compileFlags": unit_flags, "linkFlags": unit_links, "argv": argv,
                   "compilationExit": None, "stale": False}
        compiled, compile_error, post_errors = None, None, []
        try:
            compiled = subprocess.run(argv, capture_output=True, text=True)
        except Exception as error:
            compile_error = error
        finally:
            if provider is not None:
                try:
                    atomic_provider.check_provider(provider)
                except (ValueError, OSError, KeyError) as error:
                    post_errors.append(str(error))
            if source_sha is not None:
                try:
                    atomic_provider.inspect_c(c_file, source_sha)
                except (ValueError, OSError, KeyError) as error:
                    post_errors.append(str(error))
                receipt["compilationExit"] = compiled.returncode if compiled is not None else None
                if compile_error is not None:
                    receipt["compilationError"] = f"{type(compile_error).__name__}: {compile_error}"
                elif compiled is not None and compiled.returncode != 0:
                    receipt["compilationStderr"] = compiled.stderr[:1500]
                if post_errors:
                    receipt["stale"] = True
                    receipt["compilePostflightErrors"] = post_errors
                try:
                    (work / f"{name}.receipt.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
                except OSError as error:
                    if compile_error is None:
                        raise
                    print(f"{name}: could not save compilation receipt: {error}", file=sys.stderr)
        if compile_error is not None:
            details = f"; postflight: {'; '.join(post_errors)}" if post_errors else ""
            raise SystemExit(f"{name}: compiler failed: {compile_error}{details}") from compile_error
        if post_errors:
            primary = f"C compilation failed ({compiled.returncode}); " if compiled.returncode else ""
            raise SystemExit(f"{name}: {primary}postflight: {'; '.join(post_errors)}")
        warnings = compiled.stderr.count("warning:")
        if compiled.returncode != 0:
            print(f"{name}: C COMPILATION FAILED ({warnings} warnings)\n" + compiled.stderr[:1500])
            results.append(False)
            continue
        environment = None
        if source_sha is not None:
            receipt["executableSha256"] = file_sha256(exe)
        if (unit_marker is not None and compiler_report["target"]["targetOs"] == "linux"
                and compiler_report["target"]["dataModel"] == "lp64"):
            soname = provider["soname"] if provider else "libatomic.so.1"
            receipt["elf"] = atomic_provider.inspect_elf(exe, soname, unit_marker)
            if unit_marker:
                case_dir = work / f"{name}.provider"
                case_dir.mkdir(parents=True, exist_ok=True)
                environment, receipt["providerBefore"] = atomic_provider.loader_preflight(
                    exe, provider, case_dir, dict(os.environ))
        run, run_error, errors = None, None, []
        try:
            run = subprocess.run([str(exe)], capture_output=True, text=True, timeout=30, **(
                {"env": environment} if environment is not None else {}))
        except BaseException as error:
            run_error = error
        finally:
            if provider is not None:
                try:
                    atomic_provider.check_provider(provider)
                except (ValueError, OSError, KeyError) as error:
                    errors.append(str(error))
            if source_sha is not None:
                try:
                    atomic_provider.inspect_c(c_file, source_sha)
                except (ValueError, OSError, KeyError) as error:
                    errors.append(str(error))
                try:
                    if file_sha256(exe) != receipt["executableSha256"]:
                        errors.append("executable changed during execution")
                except (ValueError, OSError, KeyError) as error:
                    errors.append(str(error))
                if unit_marker:
                    try:
                        _, receipt["providerAfter"] = atomic_provider.loader_preflight(
                            exe, provider, case_dir, dict(os.environ))
                        if receipt["providerAfter"] != receipt["providerBefore"]:
                            errors.append("atomic loader receipt changed during execution")
                    except (ValueError, OSError, KeyError) as error:
                        errors.append(str(error))
                receipt["executionExit"] = run.returncode if run is not None else None
                if run_error is not None:
                    receipt["executionError"] = f"{type(run_error).__name__}: {run_error}"
                if errors:
                    receipt["stale"] = True
                    receipt["postflightErrors"] = errors
                try:
                    (work / f"{name}.receipt.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
                except OSError as error:
                    if run_error is None:
                        raise
                    print(f"{name}: could not save execution receipt: {error}", file=sys.stderr)
        if run_error is not None:
            raise run_error
        if errors:
            raise SystemExit(f"{name}: {'; '.join(errors)}")
        got = run.stdout.strip()
        good = got == str(expected) and run.returncode == 0
        print(f"{name}: expected {expected}, got {got!r}, compiler warnings {warnings}, {'OK' if good else 'FAIL'}")
        results.append(good)
    print(f"{sum(results)}/{len(results)} probes agree with the norm")
    if args[2:3] == ["--compiler-report"]:
        try:
            if hashlib.sha256(Path(args[3]).read_bytes()).hexdigest() != report_digest:
                raise ValueError("Compiler report changed during the probes")
            if probe_compiler(args[2:]) != (compiler, compile_flags, link_flags):
                raise ValueError("Compiler configuration changed during the probes")
        except (ValueError, OSError, KeyError) as error:
            raise SystemExit(str(error)) from error
    return 0 if results and all(results) else 1


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Check a rebuilt, relocatable Linux C kit by translating and running real L2.

This is separate from build.py: the builder invokes only the host C compiler;
this explicit check invokes the rebuilt hosted frontend, rebuilt L1 backend,
host compiler and the resulting native test. No repository/stage is consulted.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import platform
import re
import runpy
import shutil
import signal
import stat
import subprocess
import sys
import time


FORMAT = "lmx-c-kit-check-1"
TARGET = {"os": "linux", "arch": "x86_64"}
FIXTURES = ("smoke.lm2", "smoke_main.c", "convert.lm2", "primitive.lm2")
EXPORTS = ("lmx_kit_smoke_add", "lmx_kit_smoke_choose")
EXPECTED_STDOUT = b"LMX_KIT_NATIVE_SMOKE_PASS cases=8 calls=16\n"
FLAGS = ["-std=c99", "-O2", "-fstrict-aliasing", "-Wall", "-Wextra", "-Wpedantic",
         "-Werror=implicit-function-declaration", "-Werror=implicit-int",
         "-Werror=incompatible-pointer-types", "-Werror=discarded-qualifiers",
         "-Werror=return-type", "-fno-common", "-H"]


class CheckError(Exception):
    pass


def require(condition, message):
    if not condition:
        raise CheckError(message)


def stamp():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def digest(path):
    value = hashlib.sha256()
    with path.open("rb") as source:
        for block in iter(lambda: source.read(1024 * 1024), b""):
            value.update(block)
    return value.hexdigest()


def no_duplicates(pairs):
    value = {}
    for key, item in pairs:
        require(key not in value, "duplicate JSON key: " + key)
        value[key] = item
    return value


def read_json(path):
    with path.open(encoding="utf-8") as source:
        return json.load(source, object_pairs_hook=no_duplicates)


def local_path(value, label):
    path = Path(value)
    require(".." not in path.parts, label + " cannot contain a '..' component")
    path = Path(os.path.abspath(path))
    for parent in (path, *path.parents):
        require(not parent.is_symlink(), label + " has a symlink component: " + str(parent))
    return path


def regular(path):
    require(stat.S_ISREG(path.lstat().st_mode), "not a regular file: " + str(path))
    return path


def save(out, receipt):
    temporary = out / "receipt.tmp"
    temporary.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.replace(out / "receipt.json")


def load_contract(kit):
    # Verify the two scripts before executing the builder's read-only helpers.
    # These hashes establish consistency with this local kit, not authenticity.
    manifest = regular(kit / "manifest.json")
    preliminary = read_json(manifest)
    require(isinstance(preliminary, dict) and isinstance(preliminary.get("files"), dict),
            "manifest has no pinned payload")
    for name, actual in (("build.py", kit / "build.py"), ("check.py", Path(__file__).absolute())):
        expected = preliminary["files"].get(name)
        require(isinstance(expected, str) and re.fullmatch(r"[0-9a-f]{64}", expected),
                "manifest does not pin " + name)
        require(digest(regular(actual)) == expected, "executing script differs from pinned " + name)
    old_setting = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        api = runpy.run_path(str(kit / "build.py"), run_name="kit_check_contract_only")
    finally:
        sys.dont_write_bytecode = old_setting
    data, manifest = api["read_manifest"](kit, "manifest.json")
    api["verify_payload"](kit, "manifest.json", data)
    needed = {"check.py", "check_inputs/README.md"} | {"check_inputs/" + name for name in FIXTURES}
    require(needed <= set(data["files"]), "kit is missing the pinned native smoke inputs")
    return api, data, manifest


def check_bundle(api, data, manifest, bundle):
    path = api["output_file"](bundle, "_kit/receipt.json")
    result = read_json(path)
    require(isinstance(result, dict) and result.get("format") == "lmx-c-kit-receipt-1",
            "bundle has no supported C-kit build receipt")
    require(result.get("status") == "passed" and result.get("target") == TARGET,
            "bundle build did not pass for Linux/x86_64")
    require(result.get("manifest_sha256") == digest(manifest), "bundle was built from a different manifest")
    require(result.get("verified_files") == data["files"], "bundle receipt names different kit inputs")
    expected = {name for step in data["steps"] for name in step["outputs"]}
    expected.update(copy["target"] for copy in data["copies"])
    artifacts = result.get("artifacts")
    require(isinstance(artifacts, dict) and set(artifacts) == expected,
            "bundle receipt has an incomplete or different output inventory")
    for name in sorted(expected):
        actual = api["output_file"](bundle, name)
        require(digest(actual) == artifacts[name], "rebuilt artifact changed: " + name)
    commands = result.get("commands")
    require(isinstance(commands, list) and all(isinstance(step, dict) for step in commands),
            "bundle receipt has no command list")
    names = ["compiler-version", "compiler-target"] + ["step-" + step["name"] for step in data["steps"]]
    require([step.get("name") for step in commands] == names and all(step.get("exit") == 0 for step in commands),
            "bundle receipt does not contain all successful compiler steps")
    frontend = "frontend/l2trans.exe"
    backend = "frontend/l1trans.exe"
    for name in (frontend, backend):
        require(name in data["executables"], "manifest does not declare the rebuilt " + name)
        api["elf_executable"](api["output_file"](bundle, name))
    launch = api["output_file"](bundle, "frontend/launch.txt")
    require("frontend/launch.txt" in artifacts and launch.read_bytes() == b"0 entry 0 --\n",
            "bundle does not declare the normal hosted frontend launch")
    # Recorded absolute source/output paths are provenance only. All current
    # artifact locations above are derived from --bundle, permitting relocation.
    return result, path, artifacts


def select_compiler(explicit):
    source, requested = "--cc", explicit
    if requested is None:
        source, requested = "default", "gcc"
        for name in ("LM_CC", "CC"):
            if os.environ.get(name):
                source, requested = name, os.environ[name]
                break
    found = shutil.which(requested)
    require(found is not None, source + " must name one executable, without flags: " + repr(requested))
    path = Path(os.path.abspath(found))
    require(path.is_file() and os.access(path, os.X_OK), "compiler is not executable: " + str(path))
    return {"selection": source, "requested": requested, "path": str(path),
            "realpath": str(path.resolve()), "sha256": digest(path)}


def stop_group(process):
    try:
        os.killpg(process.pid, signal.SIGKILL)
    except ProcessLookupError:
        pass
    return process.wait()


def command(out, receipt, name, argv, cwd, environment, timeout=120, outputs=()):
    stdout = out / "logs" / (name + ".stdout.log")
    stderr = out / "logs" / (name + ".stderr.log")
    for path in outputs:
        require(not path.exists() and not path.is_symlink(), "output already exists before " + name + ": " + str(path))
    step = {"name": name, "argv": argv, "cwd": str(cwd), "started_at": stamp(),
            "timeout_seconds": timeout, "exit": None, "inputs": {}, "outputs": {}}
    for word in argv:
        path = Path(word)
        if not path.is_absolute():
            path = cwd / path
        if path.is_file():
            step["inputs"][str(path)] = digest(path)
    receipt["commands"].append(step)
    save(out, receipt)
    print("CHECK " + name, flush=True)
    began = time.monotonic()
    process = None
    try:
        with stdout.open("wb") as output, stderr.open("wb") as errors:
            process = subprocess.Popen(argv, cwd=cwd, env=environment, stdin=subprocess.DEVNULL,
                                       stdout=output, stderr=errors, shell=False, start_new_session=True)
            step["pid"] = process.pid
            step["process_group"] = process.pid
            save(out, receipt)
            step["exit"] = process.wait(timeout=timeout)
    except subprocess.TimeoutExpired:
        step["timed_out"] = True
        step["exit"] = stop_group(process)
        raise CheckError(name + " timed out; its child process group was stopped")
    except BaseException:
        # Include receipt writes immediately after Popen in the cleanup scope;
        # a new session cannot rely on the parent's Ctrl-C reaching the child.
        if process is not None:
            step["exit"] = stop_group(process)
        raise
    finally:
        step["elapsed_seconds"] = round(time.monotonic() - began, 6)
        step["child_reaped"] = process is None or process.poll() is not None
        for channel, path in (("stdout", stdout), ("stderr", stderr)):
            if path.is_file():
                step[channel] = {"path": path.relative_to(out).as_posix(), "sha256": digest(path)}
        save(out, receipt)
    require(step["exit"] == 0, name + " failed; see " + str(stderr))
    for path, before in step["inputs"].items():
        require(digest(Path(path)) == before, "command input changed during " + name + ": " + path)
    step["inputs_unchanged"] = True
    for path in outputs:
        regular(path)
        require(path.stat().st_size > 0, "empty generated output: " + str(path))
        step["outputs"][path.relative_to(out).as_posix()] = digest(path)
    save(out, receipt)
    return step, stdout, stderr


def l1_dependencies(body, header):
    observed = {}
    for path in (body, header):
        imports = []
        for line in path.read_text(encoding="utf-8").splitlines():
            match = re.match(r"^\s*(include|predef|import)\s*:\s*(.*)$", line)
            if match is None:
                continue
            kind, words = match.groups()
            names = re.findall(r'"([^"\n]*)"', words)
            require(names and not re.sub(r'"[^"\n]*"', "", words).strip(),
                    "nonliteral generated L1 dependency in " + path.name)
            if kind == "include":
                require(all(re.fullmatch(r"<[A-Za-z0-9_.]+>", name) for name in names),
                        "unexpected non-system L1 include in " + path.name)
            else:
                require(kind == "predef" and path == body and names == [header.name],
                        "unexpected external L1 dependency in " + path.name)
                imports.extend(names)
        require(imports == ([header.name] if path == body else []),
                "machine module did not use its own generated header")
        observed[path.name] = imports
    return observed


def c_dependencies(paths):
    observed = {}
    for path in paths:
        names = []
        for line in path.read_text(encoding="utf-8").splitlines():
            if not re.match(r"^\s*#\s*include", line):
                continue
            match = re.fullmatch(r'\s*#\s*include\s+("[^"]+"|<[^>]+>)\s*', line)
            require(match is not None, "nonliteral generated C include in " + path.name)
            name = match.group(1)
            require(name == '"smoke.lm1.h"' or re.fullmatch(r"<[A-Za-z0-9_.]+>", name),
                    "unexpected external C dependency in " + path.name + ": " + name)
            names.append(name)
        observed[path.name] = names
    return observed


def check(args):
    kit = local_path(args.kit, "--kit")
    bundle = local_path(args.bundle, "--bundle")
    out = local_path(args.out, "--out")
    require(kit.is_dir() and bundle.is_dir(), "--kit and --bundle must be existing directories")
    for source in (kit, bundle):
        require(out != source and out not in source.parents and source not in out.parents,
                "--out must be separate from kit and bundle")
    require(not out.exists(), "--out must be a new directory; failed attempts are retained")
    require(platform.system() == "Linux" and platform.machine().lower() in ("x86_64", "amd64"),
            "this check supports Linux/x86_64 only")
    out.mkdir(parents=True)
    (out / "logs").mkdir()
    work = out / "work"
    work.mkdir()
    (out / "tmp").mkdir()
    receipt = {"format": FORMAT, "status": "not-run", "started_at": stamp(), "target": TARGET,
               "kit": str(kit), "bundle": str(bundle), "output": str(out),
               "scope": "rebuilt hosted frontend -> native L2 machine library -> rebuilt L1 backend -> strict C -> real arithmetic assertions; no full graph/runtime/tool suite",
               "python": sys.version, "commands": [], "copies": {}, "artifacts": {}}
    save(out, receipt)
    try:
        api, data, manifest = load_contract(kit)
        build_receipt, build_path, artifacts = check_bundle(api, data, manifest, bundle)
        manifest_hash = digest(manifest)
        build_hash = digest(build_path)
        compiler = select_compiler(args.cc)
        receipt.update(manifest_sha256=manifest_hash,
                       build_receipt={"path": str(build_path), "sha256": build_hash,
                                      "original_output_provenance_only": build_receipt.get("output")},
                       verified_kit_files=data["files"], verified_bundle_artifacts=artifacts,
                       compiler=compiler)
        for name in FIXTURES:
            source = kit / "check_inputs" / name
            target = work / name
            shutil.copyfile(source, target)
            target.chmod(0o644)
            require(digest(target) == data["files"]["check_inputs/" + name], "copied fixture differs: " + name)
            receipt["copies"][name] = {"source": "check_inputs/" + name, "path": "work/" + name,
                                       "sha256": digest(target)}
        environment = {"PATH": os.environ.get("PATH", os.defpath), "LC_ALL": "C", "LANG": "C",
                       "TZ": "UTC", "SOURCE_DATE_EPOCH": "0", "TMPDIR": str(out / "tmp")}
        receipt.update(status="running", environment=environment)
        save(out, receipt)
        cc = compiler["path"]
        _, version, _ = command(out, receipt, "compiler-version", [cc, "--version"], work, environment, 30)
        compiler["version_text"] = version.read_text(encoding="utf-8", errors="replace")
        _, target, _ = command(out, receipt, "compiler-target", [cc, "-dumpmachine"], work, environment, 30)
        compiler["target"] = target.read_text(encoding="utf-8").strip()
        require(re.fullmatch(r"x86_64-(?:[a-z0-9_]+-)?linux(?:-[a-z0-9_]+)*", compiler["target"]),
                "compiler does not target Linux/x86_64: " + compiler["target"])
        body, header = work / "smoke.lm1", work / "smoke.h.lm1"
        argv = [str(bundle / "frontend/l2trans.exe"), "0", "entry", "0", "--", "--library"]
        for name in EXPORTS:
            argv.extend(("--machine", name))
        argv.extend(("--header", str(header), str(work / "smoke.lm2"),
                     str(work / "convert.lm2"), str(work / "primitive.lm2"), str(body)))
        command(out, receipt, "frontend", argv, work, environment, 300, (body, header))
        marker = "# Generated by l2trans from smoke.lm2, a machine module (L2 section 20):"
        require(body.read_text(encoding="utf-8").startswith(marker), "frontend did not emit the requested native machine module")
        receipt["l1_dependencies"] = l1_dependencies(body, header)
        backend = str(bundle / "frontend/l1trans.exe")
        c_header, c_body = work / "smoke.lm1.h", work / "smoke.c"
        command(out, receipt, "backend-header", [backend, str(header), str(c_header)], work, environment, 60, (c_header,))
        command(out, receipt, "backend-body", [backend, str(body), str(c_body)], work, environment, 60, (c_body,))
        receipt["c_dependencies"] = c_dependencies((c_header, c_body, work / "smoke_main.c"))
        obj, main_obj, executable = work / "smoke.o", work / "smoke_main.o", work / "smoke"
        command(out, receipt, "compile-library", [cc, *FLAGS, "-c", str(c_body), "-o", str(obj)], work, environment, 120, (obj,))
        command(out, receipt, "compile-consumer", [cc, *FLAGS, "-c", str(work / "smoke_main.c"), "-o", str(main_obj)], work, environment, 120, (main_obj,))
        command(out, receipt, "link", [cc, str(obj), str(main_obj), "-o", str(executable)], work, environment, 60, (executable,))
        api["elf_executable"](executable)
        _, stdout, stderr = command(out, receipt, "execute", [str(executable)], work, environment, 15)
        require(stdout.read_bytes() == EXPECTED_STDOUT and stderr.read_bytes() == b"",
                "native smoke did not report exactly the expected arithmetic checks")
        for name, copied in receipt["copies"].items():
            require(digest(work / name) == copied["sha256"], "fixture changed during the check: " + name)
        api["verify_payload"](kit, "manifest.json", data)
        check_bundle(api, data, manifest, bundle)
        require(digest(manifest) == manifest_hash and digest(build_path) == build_hash,
                "manifest or bundle build receipt changed during the check")
        require(digest(Path(cc)) == compiler["sha256"], "compiler changed during the check")
        receipt.update(status="passed", assertions={"cases": 8, "native_calls": 16,
                                                    "expected_stdout": EXPECTED_STDOUT.decode("ascii")})
        return 0
    except KeyboardInterrupt:
        receipt.update(status="interrupted", error="KeyboardInterrupt")
        return 130
    except Exception as error:
        receipt.update(status="failed" if receipt["commands"] else "refused",
                       error=type(error).__name__ + ": " + str(error))
        return 1
    finally:
        receipt["finished_at"] = stamp()
        receipt["artifacts"] = {path.relative_to(out).as_posix(): digest(path)
                                for path in sorted(work.iterdir()) if path.is_file()}
        save(out, receipt)
        print(receipt["status"].upper() + " " + str(out / "receipt.json"), flush=True)
        if "error" in receipt:
            print(receipt["error"], file=sys.stderr)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kit", default=str(Path(__file__).absolute().parent), help="verified kit root")
    parser.add_argument("--bundle", required=True, help="completed build.py output, possibly relocated")
    parser.add_argument("--out", required=True, help="new output directory, separate from kit and bundle")
    parser.add_argument("--cc", help="one compiler executable; default LM_CC, CC, then gcc")
    args = parser.parse_args()
    try:
        return check(args)
    except (CheckError, OSError, ValueError) as error:
        print("REFUSED: " + str(error), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

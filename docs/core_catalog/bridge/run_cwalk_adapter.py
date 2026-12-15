#!/usr/bin/env python3
"""Compile the reviewed generated cwalk adapter against the pinned C source."""
from __future__ import annotations
import argparse
import hashlib
import json
import os
from pathlib import Path
import shlex
import subprocess
import sys
import tempfile


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project", type=Path, required=True)
    ap.add_argument("--report", type=Path, required=True)
    ap.add_argument("--compiler", default=os.environ.get("CC", "cc"))
    ap.add_argument("--sanitize", action="store_true")
    args = ap.parse_args()
    project = args.project.resolve()
    catalog = project / "docs/core_catalog"
    bridge = catalog / "bridge"
    vendor = project / "third_party/lmx_c99_compact/vendor/cwalk"
    report = {"scope": "native C99 cwk_path_normalize adapter, not LMX execution", "status": "FAIL",
              "source_entry": "capi_1470bbef0221734d", "sanitized": args.sanitize,
              "lmx_runtime": "NOT_RUN", "other_platforms": "NOT_RUN", "commands": []}
    if args.sanitize:
        report["sanitizer_environment"] = {k: os.environ[k] for k in ("ASAN_OPTIONS", "UBSAN_OPTIONS", "LSAN_OPTIONS") if k in os.environ}
        report["leak_sanitizer"] = "DISABLED_BY_HOST_ENVIRONMENT" if "detect_leaks=0" in os.environ.get("ASAN_OPTIONS", "") else "ENABLED"

    def run(command):
        result = subprocess.run([str(x) for x in command], text=True, capture_output=True)
        report["commands"].append({"command": [str(x) for x in command], "returncode": result.returncode,
                                  "stdout": result.stdout, "stderr": result.stderr})
        if result.returncode:
            raise RuntimeError("Command failed: " + str(command[0]))
        return result.stdout

    try:
        cc = shlex.split(args.compiler)
        report["compiler"] = run(cc + ["--version"]).splitlines()[0]
        with tempfile.TemporaryDirectory(prefix="lmx-cwalk-adapter-") as directory:
            build = Path(directory)
            generated = build / "generated_cwalk_normalize.c"
            run([sys.executable, catalog / "tools/build_c_catalog.py", "--catalog-root", catalog,
                 "--component", "text_paths:cwalk", "--emit-shim", "capi_1470bbef0221734d", "--shim-output", generated])
            command = cc + ["-std=c99", "-O1", "-g", "-Wall", "-Wextra", "-Werror", "-pedantic", "-DLMX_CWALK_NORMALIZE_TEST",
                            "-I", bridge, "-I", vendor / "include", "-I", build,
                            bridge / "cwalk_normalize_example.c", bridge / "lmx_catalog_bridge.c", vendor / "src/cwalk.c", "-o", build / "probe"]
            if args.sanitize:
                command += ["-fsanitize=address,undefined", "-fno-omit-frame-pointer"]
            run(command)
            report["result"] = json.loads(run([build / "probe"]))
            if report["result"]["failures"]:
                raise RuntimeError("Adapter assertions failed")
            report["inputs"] = [{"path": str(path.relative_to(project)), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
                                for path in (bridge / "cwalk_normalize_example.c", bridge / "lmx_catalog_bridge.c",
                                             bridge / "lmx_catalog_bridge.h", vendor / "include/cwalk.h", vendor / "src/cwalk.c")]
            report["generated_shim_sha256"] = hashlib.sha256(generated.read_bytes()).hexdigest()
            report["status"] = "NATIVE_C99_ADAPTER_PASS"
    finally:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({k: report[k] for k in ("status", "result", "lmx_runtime")}, ensure_ascii=False))


if __name__ == "__main__":
    main()

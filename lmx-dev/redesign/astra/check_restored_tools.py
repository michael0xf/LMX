#!/usr/bin/env python3
"""Inventory active tools, check their source, and optionally run bounded service checks.

No archived script is executed. A source check is never reported as a program
or kernel acceptance. The report belongs beside the restoration plan.
"""
from __future__ import annotations

import argparse
import ast
from collections import Counter
import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import warnings

ROOT = Path(__file__).resolve().parents[3]
REPORT = ROOT / "lmx-dev/redesign/astra/script_inventory.json"
EXTENSIONS = {".py", ".sh", ".mjs", ".json", ".ps1"}
PENDING_NAME_SUITES = {
    "lmx-dev/bootstrap/tests/test_typed_slot_names.py",
    "lmx-dev/bootstrap/tests/test_m1_nested_fixed_array_fixture.py",
    "lmx-dev/bootstrap/tests/test_m1_square_name_plan.py",
}


def files():
    for folder in ("lmx-dev", "tools/lmx_dev", "tools/astra_mcp"):
        for path in sorted((ROOT / folder).rglob("*")):
            if not path.is_file() or path.suffix not in EXTENSIONS or "__pycache__" in path.parts:
                continue
            if path == REPORT or "previous-lmx-implementation" in path.parts:
                continue
            if folder == "lmx-dev" and path.relative_to(ROOT / folder).parts[0] in {"old", "kernel-3", "kernel-draft"}:
                continue
            yield path


def checked(path):
    raw = path.read_bytes()
    row = {"path": path.relative_to(ROOT).as_posix(), "sha256": hashlib.sha256(raw).hexdigest(),
           "sourceCheck": "NOT_RUN", "execution": "NOT_RUN"}
    if row["path"] in PENDING_NAME_SUITES:
        row.update(execution="PENDING_KERNEL3",
                   reason="unittest.skip: removed structure_names/slot-name native driver must use value-address-to-name")
    try:
        if path.suffix == ".py":
            with warnings.catch_warnings(record=True) as notes:
                warnings.simplefilter("always")
                ast.parse(raw.decode("utf-8-sig"), filename=row["path"])
            row["sourceCheck"] = "PYTHON_AST_PASS"
            if notes:
                row["warnings"] = sorted({str(note.message) for note in notes})
        elif path.suffix == ".json":
            json.loads(raw.decode("utf-8-sig"))
            row["sourceCheck"] = "JSON_PARSE_PASS"
        elif path.suffix in {".mjs", ".sh"}:
            executable = "node" if path.suffix == ".mjs" else "bash"
            if not shutil.which(executable):
                row.update(sourceCheck="UNAVAILABLE", reason=f"{executable} is not installed")
            else:
                result = subprocess.run([executable, "--check" if executable == "node" else "-n", str(path)],
                                        capture_output=True, text=True, timeout=15)
                row["sourceCheck"] = "SOURCE_SYNTAX_PASS" if result.returncode == 0 else "SOURCE_SYNTAX_FAIL"
                if result.returncode:
                    row["diagnostic"] = result.stderr[-1600:]
        else:
            row.update(sourceCheck="UNAVAILABLE", reason="PowerShell syntax is not executed on this host")
    except (SyntaxError, ValueError, UnicodeError, subprocess.TimeoutExpired) as error:
        row.update(sourceCheck="SOURCE_SYNTAX_FAIL", diagnostic=str(error))
    return row


CHECKS = [
    ("bootstrap_current_subset", [sys.executable, "-B", "lmx-dev/bootstrap/tests/test_repair_20261214.py"]),
    ("shared_transport", [sys.executable, "-B", "-m", "unittest", "tools.astra_mcp.test_protocol",
                          "tools.astra_mcp.test_documentation", "tools.astra_mcp.test_documentation_migration"]),
    ("tree_profiles_locks", [sys.executable, "-B", "-m", "unittest", "tools.lmx_dev.tests.test_kernel_tree_selection",
                             "tools.lmx_dev.tests.test_kernel_tree_sql_and_ledger_isolation",
                             "tools.lmx_dev.tests.test_machine_lock", "tools.lmx_dev.tests.test_source_profile_isolation"]),
    ("js_repair", ["node", "--test", "lmx-dev/js-parser/tests/repair.test.mjs"]),
    ("native_stdio_rule_hashes", [sys.executable, "-B", "tools/lmx_dev/verify.py"]),
    ("c99_driver_unit", [sys.executable, "-B", "lmx-dev/test_c99.py"]),
    ("output_samples_pending", [sys.executable, "-B", "lmx-dev/redesign/sonnet/parser-port/parser_output_samples.py",
                                 "--output", "lmx-dev/redesign/astra/parser_output_samples.pending.json"]),
    ("stream_samples_pending", [sys.executable, "-B", "lmx-dev/redesign/sonnet/parser-port/parser_stream_samples.py",
                                 "--output", "lmx-dev/redesign/astra/parser_stream_samples.pending.json"]),
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--smoke", action="store_true")
    parser.add_argument("--output", type=Path, default=REPORT)
    args = parser.parse_args()
    rows = [checked(path) for path in files()]
    checks = []
    if args.smoke:
        for name, command in CHECKS:
            try:
                result = subprocess.run(command, cwd=ROOT, text=True, capture_output=True, timeout=50)
                checks.append({"name": name, "command": command, "result": "PASS" if result.returncode == 0 else "FAIL",
                               "exitCode": result.returncode, "output": (result.stdout + result.stderr)[-2600:]})
            except (OSError, subprocess.TimeoutExpired) as error:
                checks.append({"name": name, "command": command, "result": "UNAVAILABLE", "reason": str(error)})
    inventory = {"format": "astra-restored-tools-1", "baseRevision": "c2ae59ed5577b1efef62b5d1340e9891d4e80a65",
                 "scope": "active tool sources; old and top-level kernel drafts are excluded",
                 "sourceCounts": dict(Counter(row["sourceCheck"] for row in rows)),
                 "files": rows, "checks": checks,
                 "dependencies": {name: shutil.which(name) for name in ("python3", "node", "cc", "bash", "pwsh", "tcc")},
                 "fullKernelAcceptance": "NOT_RUN",
                 "pendingSuites": sorted(PENDING_NAME_SUITES),
                 "remaining": ["dense grouped primitive graph storage", "current operator/path graph lowering",
                               "computed local TYPE descriptors and repeated occurrence binding",
                               "legacy graph snapshot expectations require regeneration and review"]}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"files": len(rows), "sourceCounts": inventory["sourceCounts"],
                      "checks": [{"name": row["name"], "result": row["result"]} for row in checks]}, ensure_ascii=False))
    return int(any(row["sourceCheck"] == "SOURCE_SYNTAX_FAIL" for row in rows)
               or any(row["result"] != "PASS" for row in checks))


if __name__ == "__main__":
    raise SystemExit(main())

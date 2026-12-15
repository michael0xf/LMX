"""Patched `check_scope` provider: the Graph binary is called DIRECTLY (CODER-HELPER-CORPUS-MIGRATION-20261204-13).

The module loads the original dev/pointer_forms/codex/p2911/check_scope.py unchanged -- its case
lists, its parsing regexes and its verdicts -- and replaces only observe(): the lmx-dev
sandbox-build driver round trip becomes one direct call of the stage Graph binary, so the controls
run while the lmx-dev window and machine.lock.d belong to another run. It registers itself in
sys.modules as `check_scope`, so the other original codex scripts (`from check_scope import
observe`) execute their own unchanged logic on the direct calls.

Differences from the original observe, all mechanical: no sandbox-build indirection (the tool's
own stdout+stderr is the log; no `sandbox-build log:` lookup, no utf-8-sig), cwd=folder given to
the subprocess directly, and the hang guard is 300 s against the original 120 s. The phase names,
the duplicate detection and the printed-line extraction are byte for byte the original's.
"""
import importlib.util
import re
import subprocess
import sys
from pathlib import Path

REAL = Path(__file__).resolve().parents[3] / "codex" / "p2911" / "check_scope.py"

DIAGNOSTIC = re.compile(r"^graph: (build|run|emit) answered (\d+)$", re.MULTILINE)
DUPLICATE = re.compile(r"^graph: a second declaration of the variable '([^']+)' on one level$", re.MULTILINE)
AFTER = re.compile(r"^GRAPH-AFTER-BEGIN\n(.*?)^GRAPH-AFTER-END$", re.MULTILINE | re.DOTALL)


def observe(graph, folder, source, entry, operation):
    """The original check_scope.observe on a direct call: (phase, duplicate names, printed lines, has L1)."""
    parts = entry.split("\\") if entry and operation != "check" else []
    name = "-".join([source.stem, *parts, operation])
    emitted = folder / (name + ".lm1")
    args = [operation, str(source)]
    if operation in ("native", "forced"):
        args = ["emit", str(source), str(emitted), operation, "1"]
    if operation == "run":
        args.append("1")
    if entry and operation != "check":
        args.append(entry)
    command = [str(graph), "0", "entry", "0", "--", *args]
    result = subprocess.run(command, capture_output=True, encoding="utf-8", errors="replace",
                            timeout=300, cwd=str(folder))
    log = result.stdout + result.stderr
    (folder / (name + ".log")).write_text(log, encoding="utf-8")
    diagnosis = DIAGNOSTIC.search(log)
    if diagnosis and result.returncode:
        phase = "-".join(diagnosis.groups())
    elif result.returncode == 0 and not diagnosis and "42 checks, 0 roots" in log:
        phase = "ok"
    elif not diagnosis and result.returncode:
        phase = f"exit-{result.returncode}"
    else:
        raise RuntimeError(f"{source.name} {operation}: inconsistent Graph exit or missing driver verdict")
    after = AFTER.search(log)
    lines = [line.strip() for line in after[1].splitlines()] if after else []
    return phase, DUPLICATE.findall(log), lines, emitted.is_file()


spec = importlib.util.spec_from_file_location("check_scope", REAL)
SCOPE = importlib.util.module_from_spec(spec)
sys.modules["check_scope"] = SCOPE
spec.loader.exec_module(SCOPE)
SCOPE.observe = observe

if __name__ == "__main__":
    sys.argv = [str(REAL)] + sys.argv[1:]
    sys.exit(SCOPE.main())

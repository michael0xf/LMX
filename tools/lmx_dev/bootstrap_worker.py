"""Isolated, cancellable source checker; it never executes an LMX method."""
from __future__ import annotations

import contextlib
import io
import json
import os
from pathlib import Path
import re
import sys


def main() -> int:
    request = json.loads(Path(sys.argv[1]).read_bytes())
    sys.path.insert(0, str(Path(request["root"]) / "lmx-dev/bootstrap"))
    import bootstrap
    from syntax import BootstrapError, parse_source

    report = {"format": "lmx-bootstrap-validation-1", "result": "passed", "diagnostics": [],
              "diagnosticCount": 0, "diagnosticsOmitted": 0, "executesProgram": False}
    phase = request["phase"]
    code = 0
    try:
        if phase == "translate":
            # The real driver performs parsing, entry selection, flow and
            # lowering once. A preliminary analysis would duplicate that work.
            errors = io.StringIO()
            with contextlib.redirect_stderr(errors):
                code = bootstrap.main([*request["sources"], f"--entry={request['entry']}",
                                       "--data-model", request["data_model"], "-o", request["output"],
                                       "--manifest", request["output_manifest"]])
            if code:
                message = errors.getvalue().strip()
                entry_errors = {
                    f"bootstrap: entry is not a supported method body: {request['entry']}",
                    f"bootstrap: entry is ambiguous; name its package explicitly: {request['entry']}",
                }
                located = re.fullmatch(r"bootstrap: (.+):(\d+):(\d+): (.+)", message)
                if message in entry_errors:
                    code = 3
                    report.update(result="notRun", message=message)
                elif located:
                    report.update(result="rejected", message=message, diagnosticCount=1,
                                  diagnostics=[{"file": located[1], "line": int(located[2]),
                                                "column": int(located[3]), "message": located[4],
                                                "phase": phase, "severity": "error", "code": None,
                                                "coordinateUnit": "bootstrap source coordinates"}])
                else:
                    # The driver also reports filesystem/driver errors. Without
                    # its located refusal this is not a source verdict.
                    code = 2
                    report.update(result="indeterminate", message=message)
                print(errors.getvalue(), file=sys.stderr, end="")
            report["coverage"] = "The actual bootstrap.py entry emits C and its closure manifest. " \
                                 "No C compilation, test or application execution; not a kernel generation."
        else:
            paths = [Path(path) for path in request["sources"]]
            common = Path(os.path.commonpath([path.parent for path in paths]))
            sources = [(path.relative_to(common).as_posix(), path.read_text(encoding="utf-8-sig")) for path in paths]
            if phase == "syntax":
                for name, text in sources:
                    parse_source(text, name)
                report["coverage"] = "The bootstrap parser only. No name/type analysis, C generation or execution. " \
                                     "A syntax pass does not establish support by the semantic subset."
            else:
                code = check_static(request, sources, report)
    except BootstrapError as error:
        code = 1
        report.update(result="rejected", message=str(error), diagnosticCount=1,
                      diagnostics=[{"file": error.source, "line": error.line, "column": error.column,
                                    "message": error.message, "phase": phase, "severity": "error",
                                    "code": None, "coordinateUnit": "bootstrap source coordinates"}])
        print(str(error), file=sys.stderr)
    Path(request["report"]).write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return code


def check_static(request, sources, report):
    from compiler import Backend
    from flow import validate_entry
    from model import Scope, analyze, resolve
    from numeric import NumericABI
    from syntax import BootstrapError

    program = analyze(sources, entry=request["entry"])
    entries = []
    for root in program.roots:
        try:
            found = resolve(root, request["entry"], program)
            if isinstance(found, Scope) and found.is_method and found not in entries:
                entries.append(found)
        except (BootstrapError, KeyError, ValueError):
            continue
    if len(entries) != 1:
        report.update(result="notRun", message="The explicit entry must identify exactly one supported method body")
        return 3
    validate_entry(program, entries[0])
    # Some subset/admission checks live in lowering. Exercise them without
    # publishing C, invoking a compiler or running the body.
    Backend(program, NumericABI.for_model(request["data_model"])).compile(entries[0], [])
    report["coverage"] = "Complete bootstrap subset analysis and C lowering in memory, including " \
                         "selected-entry initialization flow. C is discarded; no C file, compiler, " \
                         "test or application execution. Not the complete language sys\\check."
    return 0


if __name__ == "__main__":
    sys.exit(main())

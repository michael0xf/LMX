"""Isolated, cancellable source checker; it never executes an LMX method."""
from __future__ import annotations

import contextlib
import io
import json
import os
from pathlib import Path
import re
import sys
import tempfile



def unsupported_message(message):
    """A valid form outside a lowering subset is not a source-language rejection."""
    lowered = message.lower()
    # GraphEmitter does not yet bind a single declaration under a control-flow
    # frame through nested_places. Analysis accepts that declaration; the missing
    # physical slot is an emitter limitation, not a source-level type error.
    # Keep this exact: unknown names, incompatible types and other invariants
    # must not be hidden by a broad "not bound"/"physical" substring.
    if lowered == "physical type-head field place is not bound":
        return True
    return any(word in lowered for word in ("outside the bootstrap", "not supported", "unsupported", "outside this graph slice"))


def main() -> int:
    request = json.loads(Path(sys.argv[1]).read_bytes())
    sys.path.insert(0, str(Path(request["root"]) / "lmx-dev/bootstrap"))
    import bootstrap
    from syntax import BootstrapError, parse_source

    report = {"format": "lmx-bootstrap-validation-1",
              "modelStatus": "partial-bootstrap-lowering; not kernel-3 runtime acceptance", "result": "passed", "diagnostics": [],
              "diagnosticCount": 0, "diagnosticsOmitted": 0, "executesProgram": False}
    phase = request["phase"]
    paths = [Path(path) for path in request["sources"]]
    common = Path(os.path.commonpath([path.parent for path in paths]))
    named_paths = [(path.relative_to(common).as_posix(), path) for path in paths]
    # Translation's real driver reads the consumed bytes, without a second
    # preliminary snapshot that could be mistaken for producer evidence.
    sources, raw_hashes = bootstrap.read_source_files(named_paths) if phase != "translate" else ([], None)
    code = 0
    try:
        if phase == "translate" and request.get("batch"):
            # One analysis for all entries of the run (bootstrap.py --batch). The event lines go to their own file;
            # stderr stays in the run's output log. Exit: 0 all written, 1 a case refused, 3 unsupported.
            with open(request["events"], "w", encoding="utf-8") as events:
                with contextlib.redirect_stdout(events):
                    code = bootstrap.main([*request["sources"], "--batch", request["batch_file"],
                                           "--data-model", request["data_model"], "--target-os", request["target_os"],
                                           "--jobs", str(request.get("jobs", 1))])
            report["result"] = {0: "passed", 1: "rejected", 3: "notRun"}.get(code, "indeterminate")
            report["coverage"] = "The batch translation: one analysis, every entry of the run. No C compilation or execution."
        elif phase == "translate":
            # The real driver performs parsing, entry selection, flow and
            # lowering once. A preliminary analysis would duplicate that work.
            errors = io.StringIO()
            with contextlib.redirect_stderr(errors):
                code = bootstrap.main([*request["sources"], f"--entry={request['entry']}",
                                       "--data-model", request["data_model"], "--target-os", request["target_os"],
                                       "-o", request["output"],
                                       "--manifest", request["output_manifest"],
                                       *(["--catalogue-output", request["catalogue_output"]]
                                         if request.get("catalogue_output") else []),
                                       *(["--timings", request["timings_output"]] if request.get("timings_output") else [])],
                                      graph_evidence_callback=lambda evidence: report.update(targetCoverage=evidence))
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
                    unsupported = unsupported_message(located[4])
                    if unsupported:
                        code = 3
                    report.update(result="notRun" if unsupported else "rejected", message=message, diagnosticCount=1,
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
            if phase == "syntax":
                trees = {}
                for name, text in sources:
                    trees[name] = parse_source(text, name)
                save_catalogue(request, sources, trees=trees)
                report["coverage"] = "The bootstrap parser only. No name/type analysis, C generation or execution. " \
                                     "A syntax pass does not establish support by the semantic subset."
            else:
                code = check_static(request, sources, report, raw_hashes)
    except BootstrapError as error:
        unsupported = unsupported_message(error.message)
        code = 3 if unsupported else 1
        report.update(result="notRun" if unsupported else "rejected", message=str(error), diagnosticCount=1,
                      diagnostics=[{"file": error.source, "line": error.line, "column": error.column,
                                    "message": error.message, "phase": phase, "severity": "error",
                                    "code": None, "coordinateUnit": "bootstrap source coordinates"}])
        print(str(error), file=sys.stderr)
    if code == 1 and request.get("catalogue_output") and not Path(request["catalogue_output"]).is_file():
        # A refused semantic phase still contributes the exact syntax facts it
        # can establish. This uses the same parser, never another grammar.
        if not sources:
            sources, raw_hashes = bootstrap.read_source_files(named_paths)
        trees = {}
        for name, text in sources:
            try:
                trees[name] = parse_source(text, name)
            except BootstrapError:
                pass
        save_catalogue(request, sources, trees=trees, diagnostics=report["diagnostics"], phase="syntax")
    Path(request["report"]).write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return code


def save_catalogue(request, sources, **kwargs):
    if not request.get("catalogue_output"):
        return
    from catalogue import export_graph
    data = export_graph(sources, phase=kwargs.pop("phase", request["phase"]), **kwargs)
    data["producer"] = request.get("producer")
    target = Path(request["catalogue_output"]).resolve()
    target.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", newline="\n",
                                         dir=target.parent, prefix="." + target.name + ".",
                                         suffix=".tmp", delete=False) as stream:
            temporary = Path(stream.name)
            json.dump(data, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
        os.replace(temporary, target)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def check_static(request, sources, report, raw_hashes=None):
    from compiler import Backend
    from flow import validate_entry
    from model import Scope, analyze, resolve
    from numeric import NumericABI
    from syntax import BootstrapError

    abi = NumericABI.for_model(request["data_model"])
    program = analyze(sources, abi=abi, entry=request["entry"], target_os=request["target_os"],
                      source_raw_hashes=raw_hashes)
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
    backend = Backend(program, abi)
    backend.compile(entries[0], [], capture_graph=bool(request.get("catalogue_output")))
    save_catalogue(request, sources, program=program, backend=backend)
    from graph_provenance import target_coverage
    report["targetCoverage"] = target_coverage(backend.graph_result, 'static')
    report["coverage"] = "Complete bootstrap subset analysis and C lowering in memory, including " \
                         "selected-entry initialization flow. C is discarded; no C file, compiler, " \
                         "test or application execution. Not the complete language sys\\check."
    return 0


if __name__ == "__main__":
    sys.exit(main())

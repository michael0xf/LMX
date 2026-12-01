"""lmx-dev: the optional check:static phase -- the hosted L2 CHECK of a source through the frontend's `--check-only`.

    python patch_static_service.py <package-root>

Changes under out/tools/lmx_dev (the base is commit 9ac4ae598):
  closures.py      check:static is a check phase of the fe producer; a bundle declares the phase itself ("static": true),
                   the declaration is part of its effective hash, and a registered closure inherits nothing;
  diagnostics.py   hosted-check-v1: the strict evidence of a pass and of a rejection, and what is missing otherwise;
  runner.py        the guard that a check writes nothing (run folder, stage src, folder of the source) and the verdict;
  server.py, __main__.py, configure.py  the honest description of the phase;
  tests/fixture_process.py   the protocol fixture modes of the hosted frontend.
"""
import io
import sys
from pathlib import Path


def patch(path: Path, edits, guard):
    text = io.open(path, "r", encoding="utf-8", newline="").read()
    if guard in text:
        raise SystemExit("already patched: " + path.name)
    for old, new in edits:
        if text.count(old) != 1:
            raise SystemExit("%s: anchor found %d times: %r" % (path.name, text.count(old), old[:80]))
        text = text.replace(old, new)
    io.open(path, "w", encoding="utf-8", newline="").write(text)
    print("patched", path.name)


def main():
    dev = Path(sys.argv[1]) / "out/tools/lmx_dev"

    patch(dev / "closures.py", [
        (r'''PRODUCERS = {"check:syntax": "graph", "check:translate": "fe"}
''', r'''PRODUCERS = {"check:syntax": "graph", "check:translate": "fe", "check:static": "fe"}
# The optional phase a bundle declares itself: its fe producer offers the --check-only word (hosted-check-v1).
STATIC = "check:static"
'''),
        (r'''HASHED = ("closureName", "closureRole", "acceptedRevision", "description", "variables", "pins", "stage",
          "stageManifest", "pinsManifest", "environment", "operations")
''', r'''HASHED = ("closureName", "closureRole", "acceptedRevision", "description", "variables", "pins", "stage",
          "stageManifest", "pinsManifest", "environment", "operations", "static")
'''),
        (r'''def validate(config: dict) -> None:
    """The shape of ``closures``; what a single closure needs is asked when it is selected."""
    registered = config.get("closures")
    if registered is None:
        return
''', r'''def validate(config: dict) -> None:
    """The shape of ``closures``; what a single closure needs is asked when it is selected."""
    if "static" in config and not isinstance(config["static"], bool):
        raise Malformed("static must be true or false: it declares that the accepted fe producer offers --check-only")
    registered = config.get("closures")
    if registered is None:
        return
'''),
        (r'''        if not isinstance(closure, dict):
            raise Malformed(f"closures.{name}: a closure is an object")
''', r'''        if not isinstance(closure, dict):
            raise Malformed(f"closures.{name}: a closure is an object")
        if "static" in closure and not isinstance(closure["static"], bool):
            raise Malformed(f"closures.{name}: static must be true or false")
'''),
        (r'''    for name in HASHED:
        value = effective.get(name)
        if name == "operations":
            value = {op: spec for op, spec in (value or {}).items() if op.startswith(CHECK_PREFIX)}
''', r'''    for name in HASHED:
        value = effective.get(name)
        if name == "operations":
            value = {op: spec for op, spec in (value or {}).items() if op.startswith(CHECK_PREFIX)}
        if name == "static" and value is None:
            continue  # a bundle that declares no static phase keeps the hash it had before the phase existed
'''),
        (r'''    for field in ("description", "acceptedRevision", "variables", "stage"):
        if field in closure:
            effective[field] = closure[field]
''', r'''    for field in ("description", "acceptedRevision", "variables", "stage"):
        if field in closure:
            effective[field] = closure[field]
    # Nor the static phase: the closure declares it for its own fe producer; undeclared, none is inherited and its
    # content hashes as it did before the phase existed.
    if closure.get("static") is True:
        effective["static"] = True
    else:
        effective.pop("static", None)
'''),
        (r'''    if effective["closureName"] != DEFAULT_CLOSURE and not operation.startswith(CHECK_PREFIX):
        raise Refused(f"Operation {operation} runs on the accepted closure only, not on {effective['closureName']!r}.")
''', r'''    if effective["closureName"] != DEFAULT_CLOSURE and not operation.startswith(CHECK_PREFIX):
        raise Refused(f"Operation {operation} runs on the accepted closure only, not on {effective['closureName']!r}.")
    if operation == STATIC and effective.get("static") is not True:
        raise Refused(f"Operation {operation} is not declared for closure {effective['closureName']!r}: a bundle offers it "
                      "only by declaring \"static\": true for an fe producer that has the --check-only word.")
'''),
        (r'''            item = {"role": effective["closureRole"], "default": name == DEFAULT_CLOSURE,
                    "effectiveHash": effective["effectiveHash"],
                    "operations": [op for op in config.get("operations", {}) if op.startswith(CHECK_PREFIX)]}
''', r'''            item = {"role": effective["closureRole"], "default": name == DEFAULT_CLOSURE,
                    "effectiveHash": effective["effectiveHash"],
                    "operations": [op for op in config.get("operations", {}) if op.startswith(CHECK_PREFIX)],
                    "static": effective.get("static") is True}
'''),
    ], "STATIC = ")

    patch(dev / "diagnostics.py", [
        (r'''import re
from pathlib import Path

PARSER = re.compile(r"^(?:P0|l2trans) parse error (\d+) at (\d+):(\d+): (.*)$")
FRONTEND = re.compile(r"^l2trans error: (.+):(\d+):(\d+): (.*)$")
''', r'''import os
import re
from pathlib import Path

PARSER = re.compile(r"^(?:P0|l2trans) parse error (\d+) at (\d+):(\d+): (.*)$")
FRONTEND = re.compile(r"^l2trans error: (.+):(\d+):(\d+): (.*)$")
HOST_DONE = re.compile(r"^l2_eternal_driver: (\d+) checks, (\d+) roots$")
# A located line of the hosted frontend that is a failure of the producer, not a verdict on the source: an invariant of
# the translator, its memory, a size it cannot hold, or a source it could not read.
PRODUCER_FAILURE = re.compile(r"internal:|out of memory|size overflow|cannot read the source|expected a \.lm2 source$", re.I)
'''),
        (r'''def collect(log: Path, source: str | None, limit: int = 6) -> dict:
    count, unparsed, selected = 0, 0, []
    exits, summaries, failures = [], [], []
''', r'''def same_file(spelled: str, source: str | None) -> bool:
    """One file by two spellings; with no source to compare against every located line is taken as outside."""
    if not source:
        return False
    return os.path.normcase(os.path.abspath(spelled)) == os.path.normcase(os.path.abspath(source))


def collect(log: Path, source: str | None, limit: int = 6, phase: str = "translate") -> dict:
    count, unparsed, selected = 0, 0, []
    exits, summaries, failures, dones = [], [], [], []
    outside, producer = 0, 0
'''),
        (r'''            if host_summary:
                summaries.append((int(host_summary[1]), int(host_summary[2])))
''', r'''            if host_summary:
                summaries.append((int(host_summary[1]), int(host_summary[2])))
            done = HOST_DONE.match(line)
            if done:
                dones.append((int(done[1]), int(done[2])))
'''),
        (r'''                if match:
                    item = {"code": None, "file": match[1], "line": int(match[2]),
                            "column": int(match[3]), "message": match[4], "phase": "translate"}
''', r'''                if match:
                    item = {"code": None, "file": match[1], "line": int(match[2]),
                            "column": int(match[3]), "message": match[4], "phase": phase}
                    if not same_file(match[1], source):
                        outside += 1
                    if PRODUCER_FAILURE.search(match[4]):
                        producer += 1
'''),
        (r'''    if len(exits) == 1:
        result["logicalExitCode"] = exits[0][0]
''', r'''    if source is not None:
        result.update(driverDone={"checks": dones[0][0], "roots": dones[0][1]} if len(dones) == 1 else None,
                      failedCheckLines=len(failures), diagnosticsOutsideSource=outside, producerFailures=producer)
    if len(exits) == 1:
        result["logicalExitCode"] = exits[0][0]
'''),
        (r'''            and driver.get("expectedExitCode") == 0 and driver.get("onlyExpectedExitFailure") is True
            and any(d["phase"] == "syntax" for d in result.get("diagnostics", [])))
''', r'''            and driver.get("expectedExitCode") == 0 and driver.get("onlyExpectedExitFailure") is True
            and any(d["phase"] == "syntax" for d in result.get("diagnostics", [])))


def check_evidence(result: dict, passed: bool) -> list[str]:
    """What the log of a completed hosted check lacks to be a verdict (hosted-check-v1); empty when it is one.

    A pass: the driver's single done line, no failed check, no diagnostic, no unparsed line. A rejection: the hosted
    frontend's own exit is its refusal code 1, the expected-exit check is the one failed check of one driver summary,
    at least one diagnostic -- each located on the checked source, or a P0 parse refusal --, none an internal, memory
    or read failure of the producer, no unparsed line.
    """
    driver = result.get("hostedDriver", {})
    gaps = []
    if passed:
        if result.get("driverDone") is None:
            gaps.append("no single driver done line")
        if result.get("logicalExitCode") is not None or result.get("failedCheckLines", 0):
            gaps.append("a failed check")
        if result.get("diagnosticCount", 0):
            gaps.append("diagnostic lines were said")
    else:
        if driver.get("expectedExitCode") != 0:
            gaps.append("no single driver summary that expected exit 0")
        if not driver.get("onlyExpectedExitFailure"):
            gaps.append("the failed checks are not exactly the expected-exit check")
        if result.get("logicalExitCode") != 1:
            gaps.append("the hosted frontend's own exit is %s, not its refusal code 1" % result.get("logicalExitCode"))
        if result.get("diagnosticCount", 0) < 1:
            gaps.append("no diagnostic line")
        if result.get("diagnosticsOutsideSource", 0):
            gaps.append("%d diagnostic line(s) name another file than the checked source "
                        "(a frontend without --check-only names the word as its source)" % result["diagnosticsOutsideSource"])
        if result.get("producerFailures", 0):
            gaps.append("an internal, memory or read failure of the producer")
    if result.get("unparsedDiagnosticLines", 0):
        gaps.append("unparsed error lines")
    return gaps
'''),
    ], "HOST_DONE")

    patch(dev / "runner.py", [
        (r'''from .diagnostics import collect, is_hosted_p0_rejection
''', r'''from .diagnostics import check_evidence, collect, is_hosted_p0_rejection
'''),
        (r'''from .closures import (Refused, admit, listing, require, select, stage_inventory, validate, verify_pins,
                       verify_producer)
''', r'''from .closures import (Refused, admit, key as same_path, listing, require, select, stage_inventory, validate,
                       verify_pins, verify_producer)
'''),
        (r'''class Unavailable(Exception):
    pass
''', r'''class Unavailable(Exception):
    pass


CHECK_ADAPTER = "hosted-check-v1"
# What the frontend's environment can ask it for besides a translation: trace and dump files, a fault at an allocation.
OUTPUT_ENV = ("L2_ALLOC_TRACE", "L2_ALLOC_LOG", "L2_COLON_WRITES", "L2_EXPR_PLACES_OUT", "L2_PATH_FACTS", "L2_FAIL_MALLOC")
OWN_RUN_FILES = ("receipt.json", "inputs-before.json", "inputs-after.json", "output.log", "output-guard-before.json")
COVERAGE = ("The common semantic analysis of one .lm2 source in program context by the accepted frontend, before the "
            "backend's COUNT and emission: its P0 parse and its CHECK of names, types, calls and providers, with the "
            "rules of a machine module. The backend's COUNT and emission do not run: no L1 is written, no C is compiled, "
            "nothing is executed. It is not the normative language sys\\check or sys\\checkL3, "
            "and it takes no library, machine or construct context: a module the build translates with --library is "
            "checked as the program's code here.")


def tree_state(path: Path, deep: bool = True) -> dict:
    """The files of a folder by relative name with their size and time of change; the shallow form reads the folder alone."""
    if not path.is_dir():
        return {}
    entries = sorted(path.rglob("*") if deep else path.iterdir())
    return {str(entry.relative_to(path)): [entry.stat().st_size, entry.stat().st_mtime_ns]
            for entry in entries if entry.is_file()}


def left_behind(run_dir: Path, guard: dict) -> list[str]:
    """What the process left behind: a file of its run folder that is not the service's own, a file added, changed or
    removed under a guarded folder (the working stage source tree, the folder of the checked source)."""
    found = ["run: " + name for name in tree_state(run_dir) if name not in OWN_RUN_FILES]
    for label, item in guard.items():
        after = tree_state(Path(label), item["deep"])
        found += [label + ": " + name + " (removed)" for name in sorted(set(item["state"]) - set(after))]
        found += [label + ": " + name for name in sorted(set(after) - set(item["state"]))]
        found += [label + ": " + name + " (changed)" for name in sorted(set(after) & set(item["state"]))
                  if after[name] != item["state"][name]]
    return found


def hosted_check(result: dict, op: dict, run_dir: Path, guard: dict) -> dict:
    """hosted-check-v1: a verdict only from the complete evidence of the hosted frontend and a tree it left as it was.

    The process exit is the host driver's; the logical one is the frontend's own. A pass is process 0 with the driver's
    single done line and a clean log. A rejection is process 1 with the frontend's refusal code 1, the expected-exit
    check as the one failed check and nothing but located refusals of the checked source. Anything else -- another code,
    a line naming another file, an internal or memory failure, a file left behind -- is no verdict on the source.
    """
    written = left_behind(run_dir, guard)
    no_phase = dict(achievedPhase=None)
    if written:
        return dict(no_phase, execution="protocolError", result="indeterminate", writtenFiles=written[:10],
                    message="The check left a file behind, which is not its contract: " + "; ".join(written[:5]))
    code = result.get("exitCode")
    if code == 0:
        gaps = check_evidence(result, True)
        if not gaps:
            return dict(result="passed", achievedPhase=op["achieved_phase"], coverage=COVERAGE)
        return dict(no_phase, execution="protocolError", result="indeterminate", coverage=COVERAGE,
                    message="Process exit 0 without the evidence of a completed check: " + "; ".join(gaps))
    gaps = check_evidence(result, False)
    if code == 1 and not gaps:
        return dict(no_phase, execution="completed", result="rejected", coverage=COVERAGE,
                    message="The hosted frontend refused the source (its own exit 1): a hosted L2 CHECK rejection.")
    if result.get("execution") == "crash":
        return dict(no_phase, result="indeterminate", coverage=COVERAGE,
                    message="The hosted frontend crashed (process exit %s); not a verdict on the source." % code)
    return dict(no_phase, execution="protocolError", result="indeterminate", coverage=COVERAGE,
                message="Process exit %s is not a verdict on the source: %s" % (code, "; ".join(gaps) or "outside the contract"))
'''),
        (r'''    keys = ("operation", "execution", "result", "achievedPhase", "stale", "message",
            "runId", "exitCode", "logicalExitCode", "durationSeconds", "log", "receipt", "diagnostics",
            "diagnosticCount", "unparsedDiagnosticLines", "diagnosticsOmitted", "closure")
''', r'''    keys = ("operation", "execution", "result", "achievedPhase", "stale", "message",
            "runId", "exitCode", "logicalExitCode", "durationSeconds", "log", "receipt", "diagnostics",
            "diagnosticCount", "unparsedDiagnosticLines", "diagnosticsOmitted", "closure", "coverage", "writtenFiles")
'''),
        (r'''                write_json(run_dir / "receipt.json", dict(result, execution="running", result="indeterminate"))
                self.gate(config, effective)
''', r'''                guard = {}
                if op.get("hosted_exit_adapter") == CHECK_ADAPTER:
                    if any(name in env for name in OUTPUT_ENV):
                        raise Unavailable("The environment carries " + ", ".join(name for name in OUTPUT_ENV if name in env)
                                          + ": it asks the frontend for a file or for a fault; a check writes nothing and "
                                          "injects nothing. Unset them.")
                    # A check writes nothing: the trees a file could appear in are listed before the process starts. The
                    # stage source tree is read deep, the folder of the source alone; one path by two spellings (a source
                    # checked inside the stage) is one tree, read as deep as either asked.
                    for label, deep in ((str(Path(effective["stage"]) / "src"), True), (str(source.parent), False)):
                        same = next((name for name in guard if same_path(name) == same_path(label)), None)
                        if same is None:
                            guard[label] = {"deep": deep}
                        else:
                            guard[same]["deep"] = guard[same]["deep"] or deep
                    guard = {label: dict(item, state=tree_state(Path(label), item["deep"])) for label, item in guard.items()}
                    write_json(run_dir / "output-guard-before.json", guard)
                write_json(run_dir / "receipt.json", dict(result, execution="running", result="indeterminate"))
                self.gate(config, effective)
'''),
        (r'''                result.update(collect(run_dir / "output.log", str(source) if source else None))
                if state == "completed" and op.get("hosted_exit_adapter") == "p0-v1" and is_hosted_p0_rejection(result):
''', r'''                result.update(collect(run_dir / "output.log", str(source) if source else None,
                                      phase="static" if op.get("hosted_exit_adapter") == CHECK_ADAPTER else "translate"))
                if state == "completed" and op.get("hosted_exit_adapter") == CHECK_ADAPTER:
                    result.update(hosted_check(result, op, run_dir, guard))
                if state == "completed" and op.get("hosted_exit_adapter") == "p0-v1" and is_hosted_p0_rejection(result):
'''),
    ], "CHECK_ADAPTER")

    patch(dev / "server.py", [
        (r'''        """Check one project file without running its body/tests. Needs an open compiler window.

        Static is unavailable until a real static CLI exists. Logs/receipts go to a fresh run directory.
        `closure` selects a registered producer closure for syntax/translate by NAME only (never a path or a
        command); empty is the accepted bundle. An unknown, unadmitted or changed closure is refused before any
        process starts. This tool never opens the window.
        """''', r'''        """Check one project file without running its body/tests. Needs an open compiler window.

        syntax: P0 parse only. translate: .lm2 to L1 by the accepted frontend.
        static: the common semantic analysis of one .lm2 source in program context, before the backend's COUNT and
        emission: no L1, no C, nothing executed;
        not the normative sys\\check; no library or machine context. Only where the selected bundle declares it, else
        unavailable/notRun. Logs/receipts go to a fresh run directory. `closure` selects a registered producer closure by
        NAME only (never a path or a command); empty is the accepted bundle. An unknown, unadmitted, undeclared or
        changed closure is refused before any process starts. This tool never opens the window.
        """'''),
    ], "static: the hosted")

    patch(dev / "__main__.py", [
        (r'''    check.add_argument("--closure", default="",
                       help="Registered producer closure for syntax/translate (name only); default: the accepted bundle")
''', r'''    check.add_argument("--closure", default="",
                       help="Registered producer closure for syntax/translate/static (name only); default: the accepted bundle")
'''),
    ], "syntax/translate/static")

    patch(dev / "configure.py", [
        (r'''            "check:static": {
                "unavailable": "The accepted frontend has no standalone normative sys-check/static CLI. Graph check is build/preflight only; translate is a different phase."
            },''', r'''            "check:static": {
                "unavailable": "This accepted W3 frontend has no --check-only word (it predates the hosted L2 CHECK phase). check:static is wired only for a bundle that declares \"static\": true for a frontend that has the word; it is not the normative sys-check."
            },'''),
    ], "--check-only word")

    patch(dev / "tests" / "fixture_process.py", [
        (r'''elif mode == "sleep":
    time.sleep(.5)
    Path(output).write_text("fresh artifact", encoding="utf-8")
    print("FIXTURE complete")
''', r'''elif mode == "sleep":
    time.sleep(.5)
    Path(output).write_text("fresh artifact", encoding="utf-8")
    print("FIXTURE complete")
# The hosted frontend's check-only contract (hosted-check-v1): the driver's lines and the frontend's own exit. The
# template is `fixture MODE OUTPUT SOURCE`; OUTPUT is a file inside the run folder, cwd is the stage source tree.
elif mode.startswith("check_"):
    source = sys.argv[3]
    say = lambda *lines: [print(line, file=sys.stderr) for line in lines]
    refused = lambda where, message: say(f"l2trans error: {where}: {message}")
    driver = lambda code, failed: say("FAIL [exit] the launch's exit code is the expected one: R0's exit letter, or its success",
                                      f"l2_eternal_driver: exit {code}, expected 0", f"l2_eternal_driver: {failed} failed of 42")
    if mode == "check_ok":
        print("l2_eternal_driver: 42 checks, 0 roots")
    elif mode == "check_reject":
        refused(f"{source}:3:5", "a reference where a number is asked")
        driver(1, 1)
        sys.exit(1)
    elif mode == "check_parse":
        say("l2trans parse error 19 at 1:33: unescaped newline in string literal")
        driver(1, 1)
        sys.exit(1)
    elif mode == "check_old":
        # A frontend without the word takes --check-only for its source.
        refused("--check-only:1:1", "expected a .lm2 source")
        driver(1, 1)
        sys.exit(1)
    elif mode == "check_internal":
        refused(f"{source}:1:1", "internal: missing unit")
        driver(1, 1)
        sys.exit(1)
    elif mode == "check_memory":
        refused(f"{source}:0:0", "out of memory")
        driver(1, 1)
        sys.exit(1)
    elif mode == "check_invariant":
        refused(source, "internal: a refusal said nothing (a step failed without a located diagnostic)")
        driver(3, 1)
        sys.exit(1)
    elif mode == "check_two":
        refused(f"{source}:3:5", "a reference where a number is asked")
        driver(1, 2)
        sys.exit(1)
    elif mode == "check_silent":
        driver(1, 1)
        sys.exit(1)
    elif mode == "check_unparsed":
        refused(f"{source}:3:5", "a reference where a number is asked")
        say("unrecognized fatal diagnostic")
        driver(1, 1)
        sys.exit(1)
    elif mode == "check_read":
        say(f"l2trans parse error: {source}: cannot read the source")
        driver(1, 1)
        sys.exit(1)
    elif mode == "check_write_l1":
        Path(output).with_suffix(".lm1").write_text("L1 that a check never writes\n", encoding="utf-8")
        print("l2_eternal_driver: 42 checks, 0 roots")
    elif mode == "check_write_stage":
        Path("lmx_dev_static_left_behind.lm1").write_text("written into the stage source tree\n", encoding="utf-8")
        print("l2_eternal_driver: 42 checks, 0 roots")
    elif mode == "check_write_source":
        (Path(source).parent / "lmx_dev_static_left_behind.txt").write_text("written beside the source\n", encoding="utf-8")
        print("l2_eternal_driver: 42 checks, 0 roots")
    elif mode == "check_write_stage_deep":
        (Path("l2src") / "lmx_dev_static_left_behind.lm1").write_text("written into a folder of the stage source tree\n",
                                                                      encoding="utf-8")
        print("l2_eternal_driver: 42 checks, 0 roots")
    elif mode == "check_remove":
        Path("l2src/a.h.lm1").unlink()
        print("l2_eternal_driver: 42 checks, 0 roots")
    elif mode == "check_talk":
        # The done line and a refusal said: what says an error cannot answer a pass.
        refused(f"{source}:1:1", "a reference where a number is asked")
        print("l2_eternal_driver: 42 checks, 0 roots")
    elif mode == "check_no_summary":
        print("nothing of the driver")
    elif mode == "check_exit":
        sys.exit(17)
    else:
        raise SystemExit("unknown fixture mode " + mode)
'''),
    ], "check_reject")


if __name__ == "__main__":
    main()

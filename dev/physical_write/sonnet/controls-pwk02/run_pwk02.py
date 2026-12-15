"""Run the 16 controls and 27 twins of the physical write on the candidate pwk02 and compare them with the expected
values of pwk01 (../controls-pwk01/EXPECTED.tsv, f092e5ef2; Fable 9.14: nothing changes with contract 0).

    python -I -B dev/physical_write/sonnet/controls-pwk02/run_pwk02.py

A copy of ../controls-pwk01/run_pwk01.py with the graph tool of pwk02: the same run in the lmx-dev sandbox-build slot
(interp; no main lock). Writes logs/<set>/<name>.log and RESULTS.md next to this file.
"""
from pathlib import Path
import hashlib
import re
import subprocess
import sys
import time

ROOT = Path("C:/Nyasha_Planet/LMX")
DRIVER = ROOT / "build2/lmx_dev/native/lmx-dev.exe"
TOOL = ROOT / "build2/opus-pw/stage-pwk02/opus-pwk02-graph02/graph_trans-prod.exe"
HERE = Path(__file__).resolve().parent
PROGRAMS = HERE.parent
WORK = ROOT / "build2/sonnet-physw/pwk02"
EXPECTED = PROGRAMS / "controls-pwk01/EXPECTED.tsv"


def element(printed, holder, number):
    """The first line of element NUMBER of the Structure HOLDER in a printed graph, or None."""
    lines = printed.split("\n")
    for i, line in enumerate(lines):
        if line.strip() != holder + ":":
            continue
        deeper = len(line) - len(line.lstrip()) + 4
        found = []
        for inner in lines[i + 1:]:
            depth = len(inner) - len(inner.lstrip())
            if depth < deeper:
                break
            if depth == deeper and not inner.strip().startswith(("end:", ")")):
                found.append(inner.strip())
        return found[number] if number < len(found) else None
    return None


def block(said, marker):
    found = re.search(r"GRAPH-%s-BEGIN\n(.*?)GRAPH-%s-END" % (marker, marker), said, re.S)
    return found.group(1) if found else None


def graph_verdict(source, said, wanted_kind):
    """The after-line verdict of a program with GRAPH-AFTER lines, or the comparison of the two printed graphs."""
    wanted = re.findall(r"(?m)^# GRAPH-AFTER (\S+) element (\d+): (.+)$", source.read_text(encoding="utf-8"))
    after = block(said, "AFTER")
    if wanted:
        verdicts = []
        for holder, number, text in wanted:
            got = element(after, holder, int(number)) if after else None
            verdicts.append("after ok" if got == text
                            else "after differs: %s element %s is %r" % (holder, number, got))
        return "; ".join(verdicts)
    if wanted_kind == "graph unchanged":
        before = block(said, "BEFORE")
        return "graph unchanged" if before is not None and before == after else "graph differs or not printed"
    return ""


def run(source, work):
    command = [str(DRIVER).replace("\\", "/"), "--root", "C:/Nyasha_Planet/LMX", "sandbox-build", "--cwd",
               str(work).replace("\\", "/"), "--", str(TOOL).replace("\\", "/"), "0", "entry", "0", "--", "run",
               str(source).replace("\\", "/")]
    for attempt in range(720):
        done = subprocess.run(command, capture_output=True, timeout=3600, stdin=subprocess.DEVNULL)
        said = (done.stdout + done.stderr).decode("utf-8", "replace")
        if "Pipeline busy" not in said and '"execution":"unavailable"' not in said:
            break
        time.sleep(5)
    else:
        return command, None, "NO RESULT (slot unavailable)"
    log = re.search(r"sandbox-build log: (.*)", said)
    if log:
        said = Path(log.group(1).strip()).read_text(encoding="utf-8", errors="replace")
    said = said.replace("\r\n", "\n")
    build = re.search(r"graph: build answered (\d+)", said)
    answered = re.search(r"graph: run answered (\d+)", said)
    exited = re.search(r"l2_eternal_driver: exit (-?\d+), expected 0", said)
    if build:
        result = "build answered " + build.group(1)
    elif answered:
        result = "run " + answered.group(1)
    elif exited:
        result = "exit " + exited.group(1)
    elif "l2_eternal_driver:" in said:
        result = "exit 0"
    else:
        result = "NO RESULT (no driver line)"
    if "the graph does not print" in said:
        result += " (the graph does not print)"
    return command, said, result


def main():
    if not TOOL.is_file():
        sys.exit("no candidate tool: " + str(TOOL))
    digest = hashlib.sha256(TOOL.read_bytes()).hexdigest()
    rows = [line.split("\t") for line in EXPECTED.read_text(encoding="utf-8").split("\n")[1:] if line]
    table = []
    for kind, name, expected, wanted_graph, source_of in rows:
        source = PROGRAMS / kind / (name + ".lm2")
        work = WORK / kind
        work.mkdir(parents=True, exist_ok=True)
        command, said, result = run(source, work)
        verdict = graph_verdict(source, said, wanted_graph) if said is not None else ""
        if said is not None:
            logs = HERE / "logs" / kind
            logs.mkdir(parents=True, exist_ok=True)
            (logs / (name + ".log")).write_text(" ".join(command) + "\n" + said, encoding="utf-8", newline="\n")
        same = result == expected and (wanted_graph == "" or verdict == wanted_graph)
        table.append((kind, name, expected, wanted_graph, result, verdict, same))
        print(kind, name, "|", result, "|", verdict, "|", "as expected" if same else "DIFFERS", flush=True)
    different = [row for row in table if not row[6]]
    lines = ["# Controls of the physical write on the candidate pwk02", "",
             "Graph tool `%s`, sha256 `%s`." % (str(TOOL.relative_to(ROOT)).replace("\\", "/"), digest),
             "Command: `python -I -B dev/physical_write/sonnet/controls-pwk02/run_pwk02.py`. Interp, sandbox slot.",
             "Expected values: `../controls-pwk01/EXPECTED.tsv` (`f092e5ef2`), unchanged (Fable 9.14).", "",
             "**Result: %d of %d as expected, %d differ.**" % (len(table) - len(different), len(table), len(different)),
             "", "| set | name | expected | actual | graph verdict | |", "| --- | --- | --- | --- | --- | --- |"]
    for kind, name, expected, wanted_graph, result, verdict, same in table:
        both = expected + (", " + wanted_graph if wanted_graph else "")
        lines.append("| %s | %s | %s | %s | %s | %s |" % (kind, name, both, result, verdict.replace("|", "/"),
                                                          "ok" if same else "**differs**"))
    (HERE / "RESULTS.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print("as expected", len(table) - len(different), "of", len(table), "; differ:",
          [row[1] for row in different])


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# probe_interp.py (mac-haiku, 27 December 2026): the interpreter's answer for each catalogue variant of one library snapshot, done the way
# docs/spec/patterns/LMX_Fn_Receivers/tools/kernel_status.py does its interpreted part: the graph of the variant's group, and the call of the
# path with the synthetic actuals of the variant, read by the LM3 runner from its standard input. A control program (`return: 7`) is run first;
# if the runner does not answer 7, nothing is probed. The translator is not run here (probe_translate.py does that).
#   python3 -B probe_interp.py SNAPSHOT_LIBRARY_FOLDER RUNNER WORK_FOLDER > rows.tsv
import pathlib
import sys

LIB = pathlib.Path(sys.argv[1]).resolve()
RUNNER = pathlib.Path(sys.argv[2]).resolve()
WORK = pathlib.Path(sys.argv[3]).resolve()
sys.path.insert(0, str(LIB / "tools"))
import kernel_status as ks  # noqa: E402  (its assemble import reads ROOT = LIB)

assert ks.ROOT == LIB, (ks.ROOT, LIB)
WORK.mkdir(parents=True, exist_ok=True)


def interpret(folder, graph, body):
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "examples").mkdir(exist_ok=True)
    (folder / "product").mkdir(exist_ok=True)
    script = folder / "case.lm3"
    script.write_text(graph + "\n" + ks.PROBE.format(body=body), encoding="utf-8")
    code, reply = ks.run([str(RUNNER)], folder, 120, f"{script}\n")
    return code, ks.first_refusal(reply)


control = interpret(WORK / "control", "", "        return: 7")
if control != ("0", "7"):
    sys.exit(f"the runner does not answer the control: {control}; nothing probed")
groups, dependencies = ks.declarations()
rows = ["index\tname\tfamily\tpath\tinterpreter status\tinterpreter result"]
for index, (name, variant) in enumerate(ks.catalogue()):
    path = variant["api"]
    group, _ = path.split("\\", 1)
    graph, _ = ks.closure(groups, dependencies, group)
    actuals = ks.arguments(variant)
    call = f"        fixture :[3]int [1 2 3]\n        {path}({actuals})\n        return: 1"
    code, result = interpret(WORK / f"{index:03d}", graph, call)
    rows.append("\t".join([str(index), name, variant["family"], path, code, result.replace("\t", " ")]))
    print(rows[-1], flush=True)
(WORK / "rows-interp.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")

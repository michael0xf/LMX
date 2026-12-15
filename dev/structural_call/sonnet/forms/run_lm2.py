"""The graph rows on `.lm2` copies (the builder adds the L2 record), and probes of a Structure with parent = 0.

Run after make_forms.py and make_parent.py. Writes the `.lm2` copies and the z probes into the run folder.
"""
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
SOURCE = (HERE / "run_forms.py").read_text(encoding="utf-8")
# The common part of the first runner: pins, the private stage, run(), after(), answer(), value().
exec(SOURCE.split("sys.path.insert(0, str(HERE))")[0])

OBSERVED = ["Observed:", "    int: seen 0", "end: Observed"]


def lone(mark):
    body = ["Lone:", "    int: a 2", "    int: b 3", "    out := a + b", "end: Lone"]
    return [mark + ":"] + ["    " + line for line in body] if mark else body


Z = {
    # name -> (declarations, launch)
    "z1_independent_call": (lone("independent"), "call(Lone)"),
    "z2_independent_empty": (lone("independent"), "Lone()"),
    "z3_parented_call": (lone(""), "call(Lone)"),
    "z4_parented_empty": (lone(""), "Lone()"),
}

rows = RUN / "rows"
rows.mkdir()
for folder in ("graph", "parent-graph"):
    for source in sorted((HERE / folder).glob("*.lm3")):
        (rows / (source.stem + ".lm2")).write_bytes(source.read_bytes())
hosted = RUN / "hosted-src"
hosted.mkdir()
listing = []
for name, (declarations, launch) in Z.items():
    head = ["# " + name + ": Observed\\seen is 5 by the norm."]
    graph = head + OBSERVED + declarations + ["Main:", "    int: out 0", "    int: a 9", "    " + launch,
                                              "    Observed\\seen := out"]
    (rows / (name + ".lm2")).write_text("\n".join(graph) + "\n", encoding="utf-8", newline="\n")
    program = head + declarations + ["int: out 0", "int: a 9", launch,
                                     'send: exit(exit_code: out + 20; stdout: ""; stderr: "")', "return"]
    (hosted / (name + ".lm2")).write_text("\n".join(program) + "\n", encoding="utf-8", newline="\n")
    listing.append("runs\t" + (hosted / (name + ".lm2")).as_posix() + "\t25\tnf0")
(hosted / "rows.tsv").write_text("# parent = 0 probes\n" + "\n".join(listing) + "\n", encoding="utf-8", newline="\n")

report = {}
for source in sorted(rows.glob("*.lm2")):
    name = source.stem
    head = source.read_text(encoding="utf-8").splitlines()[0]
    place = head.split(": ", 1)[1].split(" is ")[0]
    expected_value = int(head.split(" is ")[1].split()[0])
    _, text = run([GRAPH, "0", "entry", "0", "--", "run", source, "1", "Main"], STAGE, RUN / (name + ".interp0.log"), 120)
    expected = RUN / (name + ".expected")
    expected.write_text(after(text), encoding="utf-8", newline="\n")
    row = RUN / "graph-rows" / name
    row.parent.mkdir(exist_ok=True)
    status, out = run([TOOL, "0", "entry", "0", "--", "graph-check", ROOT, STAGE, BASE, FE, RT, GRAPH, row, source,
                       expected, "0", "1", "0", "Main"], STAGE, RUN / (name + ".check.log"), 900)
    routes = {}
    for route, log in (("interp", "interp.log"), ("native", "native/run.log"), ("forced", "forced/run.log")):
        path = row / log
        said = path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n") if path.exists() else ""
        if not said and route != "interp":
            emit = row / route / "emit.log"
            said = emit.read_text(encoding="utf-8", errors="replace") if emit.exists() else ""
        block = after(said)
        exits = re.findall(r"l2_eternal_driver: exit (\d+), expected", said)
        routes[route] = {"answer": answer(said), "value": value(block, place) if block else None,
                         "exit": exits[-1] if exits else None}
    checks = [line.split()[1] + "=" + line.split()[3] for line in out.splitlines()
              if line.startswith("GRAPH-CHECK") and len(line.split()) > 3]
    report[name] = {"norm": expected_value, "checks": checks, "routes": routes}
    print("graph", name, expected_value, " ".join(checks),
          " ".join("%s:%s/%s/exit=%s" % (k, v["answer"], v["value"], v["exit"]) for k, v in routes.items()), flush=True)

status, out = run([TOOL, "0", "entry", "0", "--", "suite", hosted / "rows.tsv", ROOT, STAGE, BASE, FE, RT / "driver.o",
                   RUN / "hosted", RT / "driver-observe.o"], STAGE, RUN / "hosted.log", 3000)
for case in sorted((RUN / "hosted").iterdir()):
    if not case.is_dir():
        continue
    said = []
    for log_name in ("p.L2.log", "run-root0.log"):
        log = case / log_name
        if log.exists():
            said += [l for l in log.read_text(encoding="utf-8", errors="replace").splitlines()
                     if l.startswith("l2trans") or l.startswith("lmx:") or ("l2_eternal_driver: exit" in l)]
    print("hosted", case.name, " | ".join(said)[-300:] or "completed with the expected code 25", flush=True)
(RUN / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")

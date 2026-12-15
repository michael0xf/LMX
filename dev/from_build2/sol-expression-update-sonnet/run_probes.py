"""check (build only) of each probe in expected.tsv on a Graph; SAME or DIFF against the predicted Case line.

    python -I -B run_probes.py [graph_trans-prod.exe]
"""
import re
import sys
from pathlib import Path

ns = {"__name__": "p"}
exec(compile(Path(__file__).with_name("probe.py").read_text(encoding="utf-8"), "probe.py", "exec"), ns)
run, HERE, posix = ns["run"], ns["HERE"], ns["posix"]
if len(sys.argv) > 1:
    ns["GRAPH"] = Path(sys.argv[1])
for line in (HERE / "expected.tsv").read_text(encoding="utf-8").splitlines()[1:]:
    name, want = line.split("\t")
    phase, log = run("x-" + name, ["check", posix(HERE / ("f-%s.lm3" % name))])
    got = re.findall(r"^Case: .*$", log, re.M)[:1]
    if phase != "ok" or not got:
        print(name, phase)
    else:
        print(name, "SAME" if got[0] == want else "DIFF " + got[0])

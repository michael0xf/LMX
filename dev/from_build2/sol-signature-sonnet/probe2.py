from pathlib import Path
import re
ns = {"__name__": "p"}
src = Path(__file__).with_name("probe.py").read_text(encoding="utf-8")
exec(compile(src[:src.index('source = str(')], "probe.py", "exec"), ns)
run, B, HERE = ns["run"], ns["B"], ns["HERE"]
posix = lambda p: str(p).replace(B, "/")
run("compact-p0", ["p0", posix(HERE / "compact.lm3"), "nodes"])
run("compact-check", ["check", posix(HERE / "compact.lm3")])
run("e2e-check", ["check", posix(HERE / "e2e.lm3")])
for entry in ("Direct", "ThroughModel", "Through", "Refuse"):
    log = run("e2e-" + entry, ["run", posix(HERE / "e2e.lm3"), "1", entry + B + "run"])
    after = log[log.find("GRAPH-AFTER-BEGIN"):]
    print("   seen", re.findall(r"int: seen (-?\d+)", after))

from pathlib import Path
import re
ns = {"__name__": "p"}
src = Path(__file__).with_name("probe.py").read_text(encoding="utf-8")
exec(compile(src[:src.index('source = str(')], "probe.py", "exec"), ns)
run, B, HERE = ns["run"], ns["B"], ns["HERE"]
posix = lambda p: str(p).replace(B, "/")
for entry in ("Positional", "Public", "Own", "Swapped"):
    log = run("labels-" + entry, ["run", posix(HERE / "labels.lm3"), "1", entry + B + "run"])
    after = log[log.find("GRAPH-AFTER-BEGIN"):]
    print("   seen", re.findall(r"int: seen (-?\d+)", after))

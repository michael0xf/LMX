"""emit-check (L1 emission, no C compiler) for the user and system calls of operands.lm3, same sandbox as run_operands.py."""
from pathlib import Path

B = chr(92)
ns = {"__name__": "r"}
source = (Path(__file__).with_name("run_operands.py")).read_text(encoding="utf-8").replace(chr(10) + "main()" + chr(10), chr(10))
exec(compile(source, "run_operands.py", "exec"), ns)
out = ns["HERE"] / "logs"
rows = []
for name in ("Probe", "Trial"):
    for leaf in ("at", "pointer"):
        entry = name + B + leaf
        for mode in ("native", "forced"):
            tag = name + "-" + leaf + "." + mode
            emitted = out / (tag + ".lm1")
            code, log = ns["sandbox"](out, ns["GRAPH"], ["0", "entry", "0", "--", "emit-check", ns["posix"](ns["HERE"] / "operands.lm3"),
                                      ns["posix"](emitted), mode, "1", entry], tag + ".emit.log")
            rows.append("%s %s %s L1=%s" % (entry, mode, ns["phase"](code, log), emitted.is_file()))
(out / "emit-summary.txt").write_text(chr(10).join(rows) + chr(10), encoding="utf-8")
print(chr(10).join(rows))

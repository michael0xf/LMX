"""Runs the row 13/14 probes in the sandbox-build slot: the interpreter run, the graph print and the gdb trace.

    python -I -B run_row13.py
"""
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX")
S0 = ROOT / "dev/structural_call/sonnet/s0"
exec((S0 / "run_s0.py").read_text(encoding="utf-8").split("report = {")[0].replace(
    "HERE = Path(__file__).resolve().parent", ""))
ROW = ROOT / "dev/structural_call/sonnet/row13"
work = OUT / ("row13-%02d" % (1 + len(list(OUT.glob("row13-[0-9][0-9]")))))
work.mkdir()
gdb = Path("C:/Qt/Tools/mingw1310_64/bin/gdb.exe")
sources = [ROW / "d_row13d.lm2", ROW / "d_row14d.lm2", ROW / "d_group.lm2", S0 / "d_row13.lm2", S0 / "d_row13c.lm2",
           S0 / "d_row14b.lm2"]
for source in sources:
    name = source.stem
    code, text = sandbox(work, [GRAPH, "0", "entry", "0", "--", "run", source, "1", "Main"], work / (name + ".run.log"))
    print(name, "run exit", code, lines(text)[-1:], fields(block(text, "AFTER")))
    code, text = sandbox(work, [GRAPH, "0", "entry", "0", "--", "check", source], work / (name + ".check.log"))
    print(block(text, "BEFORE").split("end: Counter\n")[-1].rstrip())
    command = work / (name + ".gdb")
    trace = work / (name + ".trace.txt")
    command.write_text('python TRACE_OUT = r"%s"\nsource %s\n' % (fwd(trace), fwd(ROW / "row13_trace.py")),
                       encoding="utf-8", newline="\n")
    code, text = sandbox(work, [gdb, "-nx", "-batch", "-x", command, "--args", GRAPH, "0", "entry", "0", "--", "run",
                                source, "1", "Main"], work / (name + ".gdb.log"))
    print("gdb exit", code)
    print(trace.read_text(encoding="utf-8") if trace.is_file() else text[-3000:])

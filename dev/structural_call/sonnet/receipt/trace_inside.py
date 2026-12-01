"""The answers of the calls made by named functions inside one launch of `wrong`, under gdb in the sandbox-build
slot; nothing is built. A breakpoint stands only after every call instruction of the expanded functions (and on the
indirect ones, to name the target), so the run stays short.

    python -I -B trace_inside.py FUNCTION[,FUNCTION...] LABEL=BINARY [LABEL=BINARY ...]

The traced launch is lmx_graph_invoke_data_value of the code `wrong`; the environment variables TRACE_GATE (a function
whose second argument is the code) and TRACE_NAME (the code's name) choose another one.

BINARY is a graph-set program (p-prod.exe, run with `0 entry 1`). lmx_graph_invoke_data_value is always expanded.
Writes build2/sonnet-s1base/inside-NN/: LABEL.trace.txt, one line per returned call in execution order:
`function+offset call target = low32`, then the answer of the launch.
"""
from pathlib import Path
import hashlib
import os
import re
import subprocess
import sys
import time

ROOT = Path("C:/Nyasha_Planet/LMX")
DRIVER = ROOT / "build2/lmx_dev/native/lmx-dev.exe"
GDB = Path("C:/Qt/Tools/mingw1310_64/bin/gdb.exe")
SCRIPT = r'''
import gdb
import re

OUT = open(TRACE_OUT, "w", encoding="utf-8", newline="\n")


def number(expression):
    return int(gdb.parse_and_eval(expression)) & 0xFFFFFFFFFFFFFFFF


def word64(address):
    return number("*(unsigned long long*)%d" % address)


def text(address):
    if address == 0:
        return "-"
    memory, found = gdb.selected_inferior(), b""
    while len(found) < 60:
        byte = bytes(memory.read_memory(address + len(found), 1))
        if byte == b"\0":
            break
        found += byte
    return found.decode("utf-8", errors="backslashreplace")


def symbol_at(address):
    return gdb.execute("info symbol 0x%x" % address, to_string=True).split(" in ")[0].strip()


class Point(gdb.Breakpoint):
    def __init__(self, address):
        super().__init__("*0x%x" % address, internal=True)

    def stop(self):
        return True


gdb.execute("set pagination off")
gdb.execute("set confirm off")
gdb.execute("starti", to_string=True)
invoke = number("(long long)&" + GATE)
after, indirect, targets = {}, {}, {}
for name in EXPAND:
    listing = gdb.execute("disassemble %s" % name, to_string=True)
    rows = []
    for line in listing.split("\n"):
        match = re.match(r"^\s*0x([0-9a-f]+) <\+(\d+)>:\s+(\S+)\s*(.*)$", line)
        if match:
            rows.append((int(match.group(1), 16), int(match.group(2)), match.group(3), match.group(4)))
    calls = 0
    for index, (address, offset, mnemonic, operand) in enumerate(rows[:-1]):
        if not mnemonic.startswith("call"):
            continue
        calls += 1
        back = rows[index + 1][0]
        label = re.search(r"<([^>+]+)(?:\+\d+)?>", operand)
        after[back] = (name, offset, label.group(1) if label else None, address)
        if not label:
            indirect[address] = (name, offset, operand)
    OUT.write("expanded %s: %d instructions, %d calls\n" % (name, len(rows), calls))
gate = gdb.Breakpoint("*0x%x" % invoke)
points, outer, active = [], None, False
while True:
    gdb.execute("continue", to_string=True)
    if gdb.selected_inferior().pid == 0:
        break
    pc, rsp = number("$pc"), number("$rsp")
    if not active:
        if pc != invoke:
            continue
        g, code = number("$rcx"), number("$rdx")
        gate.enabled = False
        name = text(number("((char*(*)(void*,void*))lmx_graph_name_of)((void*)%d,(void*)%d)" % (g, code)))
        gate.enabled = True
        OUT.write("%s code %s\n" % (GATE, name))
        if name != NAME:
            continue
        active, gate.enabled = True, False
        back = word64(rsp)
        outer = (back, rsp)
        points = [Point(address) for address in set(after) | set(indirect) | {back}]
        continue
    value = number("$rax") & 0xFFFFFFFF
    if pc == outer[0] and rsp == outer[1] + 8:
        OUT.write("%s answers %d\n" % (GATE, value))
        active = False
        for each in points:
            each.delete()
        continue
    if pc in indirect:
        name, offset, operand = indirect[pc]
        register = re.search(r"\*%(\w+)", operand)
        targets[pc] = symbol_at(number("$%s" % register.group(1))) if register else operand
    if pc in after:
        name, offset, target, address = after[pc]
        said = target or targets.get(address, "indirect")
        OUT.write("%s+%d call %s = %d\n" % (name, offset, said, value))
        OUT.flush()
OUT.write("exit %s\n" % gdb.parse_and_eval("$_exitcode"))
'''


def fwd(path):
    return str(path).replace("\\", "/")


def main():
    gate = os.environ.get("TRACE_GATE", "lmx_graph_invoke_data_value")
    launched = os.environ.get("TRACE_NAME", "wrong")
    expand = [gate] + [n for n in sys.argv[1].split(",") if n and n != "-"]
    out = ROOT / "build2/sonnet-s1base"
    number = 1
    while (out / ("inside-%02d" % number)).exists():
        number += 1
    work = out / ("inside-%02d" % number)
    work.mkdir(parents=True)
    script = work / "inside.py"
    script.write_text(SCRIPT, encoding="utf-8", newline="\n")
    for pair in sys.argv[2:]:
        label, binary = pair.split("=", 1)
        binary = Path(binary).resolve()
        command, trace = work / (label + ".gdb"), work / (label + ".trace.txt")
        command.write_text('python TRACE_OUT = r"%s"\npython EXPAND = %r\npython GATE = %r\npython NAME = %r\nsource %s\n'
                           % (fwd(trace), expand, gate, launched, fwd(script)), encoding="utf-8", newline="\n")
        argv = [fwd(DRIVER), "--root", fwd(ROOT), "sandbox-build", "--cwd", fwd(work), "--", fwd(GDB), "-nx", "-batch",
                "-x", fwd(command), "--args", fwd(binary)] + os.environ.get("TRACE_ARGS", "0 entry 1").split(" ")
        for attempt in range(120):
            # No short timeout: killing the driver leaves the sandbox slot locked.
            done = subprocess.run(argv, capture_output=True, timeout=7200, stdin=subprocess.DEVNULL)
            said = (done.stdout + done.stderr).decode("utf-8", "replace")
            if "Pipeline busy" not in said and '"execution":"unavailable"' not in said:
                break
            time.sleep(5)
        found = re.search(r"sandbox-build log: (.*)", said)
        log = Path(found.group(1).strip()).read_text(encoding="utf-8", errors="replace") if found else said
        (work / (label + ".gdb.log")).write_text(log, encoding="utf-8", newline="\n")
        lines = trace.read_text(encoding="utf-8").split("\n") if trace.is_file() else []
        print(label, hashlib.sha256(binary.read_bytes()).hexdigest()[:16], "lines", len(lines),
              [line for line in lines if "answers" in line or line.startswith("exit ")])
    print(work)


main()

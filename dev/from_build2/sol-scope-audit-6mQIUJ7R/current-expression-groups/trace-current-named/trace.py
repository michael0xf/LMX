"""gdb -batch -nx -x trace.py graph_trans-prod.exe : run prog.lm3 at one entry, print each traced entry and return in order.

Names from names.txt beside the cwd. For lmx_graph_ref_of the argument (rdx, the target) and the full result (rax) are
printed; for lmx_graph_sys_member the returned word's text; otherwise (int)eax."""
import gdb

NAMES = [x.strip() for x in open("names.txt").read().split("\n") if x.strip()]
gdb.execute(r"starti 0 entry 0 -- run prog.lm3 1 Trial\run > run.out 2>&1")
entry = {}
for n in NAMES:
    try:
        a = int(gdb.parse_and_eval("(unsigned long long)&%s" % n)) & 0xFFFFFFFFFFFFFFFF
    except gdb.error:
        print("NOSYM", n)
        continue
    entry[a] = n
    gdb.Breakpoint("*%s" % n, internal=True)
pending = {}
log = []
inferior = gdb.selected_inferior()


def reg(name):
    return int(gdb.parse_and_eval("(unsigned long long)$%s" % name)) & 0xFFFFFFFFFFFFFFFF


for step in range(200000):
    try:
        gdb.execute("continue", to_string=True)
        pc = reg("pc")
    except gdb.error:
        break
    depth = sum(len(v) for v in pending.values())
    if pc in entry:
        ret = int.from_bytes(bytes(inferior.read_memory(reg("rsp"), 8)), "little")
        extra = " target=0x%x" % reg("rdx") if entry[pc] == "lmx_graph_ref_of" else ""
        log.append("%s> %s%s" % ("  " * min(depth, 12), entry[pc], extra))
        if ret not in pending:
            pending[ret] = []
            gdb.Breakpoint("*%d" % ret, internal=True)
        pending[ret].append(entry[pc])
    elif pc in pending and pending[pc]:
        name = pending[pc].pop()
        depth = sum(len(v) for v in pending.values())
        value = "= %d" % int(gdb.parse_and_eval("(int)$eax"))
        if name in ("lmx_graph_ref_of", "lmx_graph_resolve_binding_context"):
            value = "= 0x%x" % reg("rax")
        if name == "lmx_graph_sys_member":
            value = '= "%s"' % gdb.parse_and_eval("(char*)$rax").string() if reg("rax") else "= 0"
        log.append("%s< %s %s" % ("  " * min(depth, 12), name, value))
print("TRACE-BEGIN")
for line in log:
    print(line)
print("TRACE-END")


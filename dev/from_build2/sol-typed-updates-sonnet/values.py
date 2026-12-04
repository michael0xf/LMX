"""gdb: at each entry of lmx_walk_value_bin print kind/type/number/natural/scalar_abi of both operands (struct LmxWalkValue
offsets: kind 4, type 8, number 24, natural 40, scalar_abi 80)."""
import gdb

gdb.execute(r"starti 0 entry 0 -- run prog.lm3 1 Trial\run > run.out 2>&1")
gdb.Breakpoint("*lmx_walk_value_bin", internal=True)
inferior = gdb.selected_inferior()


def reg(name):
    return int(gdb.parse_and_eval("(unsigned long long)$%s" % name)) & 0xFFFFFFFFFFFFFFFF


def read(address, size):
    return int.from_bytes(bytes(inferior.read_memory(address, size)), "little", signed=True)


print("TRACE-BEGIN")
for step in range(200):
    try:
        gdb.execute("continue", to_string=True)
        op, left, right = reg("rcx") & 0xFFFFFFFF, reg("rdx"), reg("r8")
    except gdb.error:
        break
    for name, at in (("left", left), ("right", right)):
        print("op=%d %s kind=%d type=%d number=%d natural=%d scalar_abi=%s" % (
            op, name, read(at + 4, 4), read(at + 8, 4), read(at + 24, 4), read(at + 40, 4), "yes" if read(at + 80, 8) else "no"))
print("TRACE-END")

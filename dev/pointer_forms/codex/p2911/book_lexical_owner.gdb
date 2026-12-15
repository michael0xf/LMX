# Win64, LmxGraphWork and LmxGraphFrame in headers/l2src/lmx_arena.lm1.h.
set pagination off
set confirm off
python
import gdb
def reg(name):
    return int(gdb.parse_and_eval("$" + name))
def u64(address):
    return int.from_bytes(gdb.selected_inferior().read_memory(address, 8).tobytes(), "little")
def inspect_owner(frame, row):
    data = u64(frame + 8)
    ancestors = {}
    while data and data not in ancestors:
        ancestors[data] = len(ancestors)
        data = u64(data)
    active = u64(frame + 40)
    depth = 0
    while active:
        caller = u64(active + 48)
        while caller:
            first = u64(caller + 16)
            count = u64(caller + 24)
            if first <= row < first + 184 * count and (row - first) % 184 == 0:
                return depth, ancestors.get(u64(caller + 8), -1)
            caller = u64(caller + 48)
        active = u64(active)
        depth += 1
    return -1, -1
class Return(gdb.FinishBreakpoint):
    def __init__(self, info):
        super().__init__(gdb.newest_frame(), internal=True)
        self.info = info
    def stop(self):
        print("DATA-OWNER %s transparent=%d" % (self.info, reg("rax") != 0))
        return False
class Capture(gdb.Breakpoint):
    def stop(self):
        name = reg("r8")
        if not name or gdb.selected_inferior().read_memory(name, 6).tobytes() != b"score\0":
            return False
        row = reg("r9")
        depth, lexical = inspect_owner(reg("rdx"), row) if row else (-1, -1)
        slot = u64(row + 16) if row else -1
        Return("selected=%d owner-depth=%d lexical-steps=%d data-slot=%s" %
               (row != 0, depth, lexical, slot if slot < 2**63 else "none"))
        return False
Capture("*lmx_graph_caller_place", internal=True)
end
run

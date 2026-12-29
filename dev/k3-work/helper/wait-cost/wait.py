# wait.py (helper, 29 December 2026): gdb Python walk of the waiting cells on the start of fifth's 233D tool (a copy built with -g and the switches of lmx.build).
# The chain: arena->waiting_cells points at a node; slot [1] of a node is the link to the next node (the write in lmx.c:36969-36970 is
# waiting[1] = arena->waiting_cells; arena->waiting_cells = waiting). The owing function is l_Builder_arena_root_from_owing_31c8f1a3d87e73b3 (lmx.c:36673).
# At each call of owing: the chain length before the call, and after it when the call returns (the difference is the cells owing closed).
# At each write of a waiting cell (lmx.c:36970, before the assignment runs): the chain length before the write.
import gdb

VOIDP = gdb.lookup_type("void").pointer()
VOIDPP = VOIDP.pointer()
LIMIT = 10000000


def chain_len(head):
    n = 0
    p = head
    while int(p) != 0 and n < LIMIT:
        n += 1
        p = p.cast(VOIDPP)[1]
    return n


class WriteHit(gdb.Breakpoint):
    def __init__(self):
        super().__init__("lmx.c:36970", internal=False)
        self.hits = 0

    def stop(self):
        frame = gdb.selected_frame()
        arena = frame.read_var("arena").dereference()
        before = chain_len(arena["waiting_cells"])
        self.hits += 1
        gdb.write("WRITE hit=%d before=%d\n" % (self.hits, before))
        return False


class FinishOwing(gdb.FinishBreakpoint):
    def __init__(self, frame, call, arena_ptr, before, from_value):
        super().__init__(frame, internal=True)
        self.call = call
        self.arena_ptr = arena_ptr
        self.before = before
        self.from_value = from_value

    def stop(self):
        after = chain_len(self.arena_ptr.dereference()["waiting_cells"])
        rv = self.return_value
        gdb.write("OWING call=%d from=%d before=%d after=%d closed=%d returned=%s\n" % (
            self.call, self.from_value, self.before, after, self.before - after, rv))
        return False

    def out_of_scope(self):
        gdb.write("OWING call=%d out of scope\n" % self.call)


class OwingHit(gdb.Breakpoint):
    def __init__(self):
        super().__init__("l_Builder_arena_root_from_owing_31c8f1a3d87e73b3", internal=False)
        self.calls = 0

    def stop(self):
        frame = gdb.selected_frame()
        arena_ptr = frame.read_var("arena")
        from_value = int(frame.read_var("from"))
        before = chain_len(arena_ptr.dereference()["waiting_cells"])
        self.calls += 1
        FinishOwing(gdb.newest_frame(), self.calls, arena_ptr, before, from_value)
        return False


WRITE_BP = WriteHit()
OWING_BP = OwingHit()
gdb.write("WAIT-WALK armed\n")

# The counters of the entries of the executor of the kernel while the Graph tool builds or runs the graph of one file
# (the control 2.4 of the slice P0/MIX A4: with `check FILE` no entry of the executor is met; the same counters under
# `run FILE` on a program that calls a supplier are the positive control). A production tool has no debug information:
# the breakpoints stand at the FIRST instruction of each function (`*name`, before the prologue) and are installed when
# the tool's own main is entered; a stop that answers False goes on at once, so the run costs one stop per entry.
# Source this file from a gdb command file instead of `run`: the script runs the inferior itself and prints
# `EXEC name calls N` lines and a last line `EXEC-END`.
import gdb

EXECUTOR = ["lmx_graph_call", "lmx_graph_run", "lmx_graph_call_data", "lmx_graph_launch", "lmx_graph_launch_value",
            "lmx_graph_eval", "lmx_graph_eval_value", "lmx_graph_eval_tree", "lmx_graph_invoke"]
BUILDER = ["lm_graph_build_root", "lm_graph_build_field", "lm_graph_build_node"]
LIMIT = 2000000

counts = dict()
markers = []
events = [0]


def say(text):
    gdb.write(text + "\n")


class Entry(gdb.Breakpoint):
    def __init__(self, address, name):
        super().__init__("*%d" % address, internal=True)
        self.silent = True
        self.name = name

    def stop(self):
        counts[self.name] = counts.get(self.name, 0) + 1
        events[0] += 1
        if events[0] >= LIMIT:
            say("LIMIT reached")
            return True
        return False


class Start(gdb.Breakpoint):
    """The first instruction of the tool's main: the counters are installed here, after the program is loaded."""

    def __init__(self):
        super().__init__("*lm_graph_main", internal=True)
        self.silent = True

    def stop(self):
        for name in EXECUTOR + BUILDER:
            try:
                address = int(gdb.parse_and_eval("(unsigned long long) " + name))
            except gdb.error:
                address = 0
            if address == 0:
                say("MISSING %s" % name)
                continue
            markers.append(Entry(address, name))
        self.delete()
        return False


Start()
gdb.execute("run")
for name in EXECUTOR + BUILDER:
    say("EXEC %s calls %d" % (name, counts.get(name, 0)))
say("EXEC-END events %d" % events[0])

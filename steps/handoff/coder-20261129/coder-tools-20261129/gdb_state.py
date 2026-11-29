# The state the stream of the common P0 returns at `need more` (the control 5.4 of the slice P0/MIX A2), read in a
# production tool that has no debug information: at the entry of lm_p0_parse_stream_step the two arguments of the x64
# call (document in rcx, state in rdx) are kept; when the step answers 3, the fields named in the file of offsets
# (made by a2_offsets.c from the C header of the candidate's build) are printed on one line. The breakpoints stand at
# the first instruction of the function. Source this file from a gdb command file instead of `run`.
#   A2_OFFSETS=offsets.txt gdb -batch -x state.txt --args GRAPH 0 entry 0 -- p0 FILE parts HOW
import gdb
import os

LIMIT = 400000


def say(text):
    gdb.write(text + "\n")


def reg(name):
    return int(gdb.parse_and_eval("$" + name)) & 0xFFFFFFFFFFFFFFFF


def memory(address, size):
    return int.from_bytes(gdb.selected_inferior().read_memory(address, size).tobytes(), "little")


OFFSETS = {}
with open(os.environ["A2_OFFSETS"], encoding="ascii") as handle:
    for line in handle:
        cells = line.split()
        if len(cells) == 2 and "." in cells[0]:
            OFFSETS[cells[0]] = int(cells[1])


class Back(gdb.Breakpoint):
    def __init__(self, address, caller_sp):
        super().__init__("*%d" % address, internal=True)
        self.silent = True
        self.caller_sp = caller_sp

    def stop(self):
        return reg("sp") == self.caller_sp


def field(record, name, size=8, signed=False):
    value = memory(record + OFFSETS[name], size)
    if signed and value >= 1 << (8 * size - 1):
        value -= 1 << (8 * size)
    return value


def describe(document, state):
    parts = ["STATE offset %d line %d phase %d need %d" % (
        field(state, "LmP0StreamState.offset"), field(state, "LmP0StreamState.line"),
        field(state, "LmP0StreamState.phase", 4, True), field(state, "LmP0StreamState.need_offset"))]
    parts.append("arrived %d capacity %d open %d" % (
        field(document, "LmP0Document.source_length"), field(document, "LmP0Document.source_capacity"),
        field(document, "LmP0Document.source_incomplete", 4, True)))
    layout = field(state, "LmP0StreamState.layout")
    if layout:
        parts.append("layout(index %d depth %d region %d mark %d token %d stage %d)" % (
            field(layout, "LmP0LayoutScan.scan_index"), field(layout, "LmP0LayoutScan.depth"),
            field(layout, "LmP0LayoutScan.region", 4, True), field(layout, "LmP0LayoutScan.mark_depth"),
            field(layout, "LmP0LayoutScan.token", 4, True), field(layout, "LmP0LayoutScan.token_stage", 4, True)))
    fence = field(state, "LmP0StreamState.fence")
    if fence:
        parts.append("fence(kind %d stage %d start %d examined %d line %d)" % (
            field(fence, "LmP0FenceScan.kind", 4, True), field(fence, "LmP0FenceScan.stage", 4, True),
            field(fence, "LmP0FenceScan.scan_start"), field(fence, "LmP0FenceScan.scan_index"), field(fence, "LmP0FenceScan.scan_line")))
    return " | ".join(parts)


marker = gdb.Breakpoint("*lm_p0_parse_stream_step", internal=True)
marker.silent = True
pending = {}
where = None
gdb.execute("run")
events = 0
while gdb.selected_inferior().pid != 0 and events < LIMIT:
    frame = gdb.newest_frame()
    if frame is None or frame.pc() is None:
        break
    key = (int(frame.pc()), reg("sp"))
    try:
        # The address of the first instruction is read once the tool is relocated.
        if where is None:
            where = int(gdb.parse_and_eval("(unsigned long long) lm_p0_parse_stream_step"))
        if key in pending:
            # A step of the stream is nested in the step of another stream (a mark, a group): every frame has its own.
            entry = pending.pop(key)
            answer = int(gdb.parse_and_eval("$eax")) & 0xFFFFFFFF
            if answer == 3:
                say(describe(entry["document"], entry["state"]))
            if entry["back"].is_valid():
                entry["back"].delete()
            events += 1
        elif key[0] == where:
            key_back = (memory(reg("sp"), 8), reg("sp") + 8)
            pending[key_back] = {"back": Back(key_back[0], key_back[1]), "document": reg("rcx"), "state": reg("rdx")}
        else:
            say("STOP at %s pc=%x" % (frame.name(), key[0]))
            break
    except Exception as error:
        import traceback
        say("EVENT ERROR at %s: %s" % (frame.name(), error))
        say(traceback.format_exc()[-600:])
        break
    try:
        gdb.execute("continue", to_string=True)
    except gdb.error as error:
        say("CONTINUE END: %s" % str(error)[:160])
        break
say("STATE-END steps %d" % events)

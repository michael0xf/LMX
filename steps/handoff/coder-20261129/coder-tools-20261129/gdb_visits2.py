# The byte visits of the scanners of the common P0 while the Graph tool reads one source (the controls of the slice
# P0/MIX A2, 5.5): how many times each function named in FUNCTIONS is called, and how many bytes the three that
# walk the source advance: the scan of the layout line (the position of its record at the return against its
# position at the entry: every byte of the line, the protected tokens among them, is a step of that scan), the
# lookahead of the indent (lm_p0_scan_layout_prefix: the content offset it answers against its start) and the end
# of a physical line (lm_p0_find_physical_line_end: its answer against its start). A production tool has no debug
# information: the breakpoints stand at the FIRST instruction of each function (before its prologue), where the
# arguments of the x64 call are still in rcx, rdx, r8 and r9 and the address to go back to is on the top of the
# stack; a frame's return is a breakpoint at that address that stops only when the stack pointer is the caller's.
# Source this file from a gdb command file instead of `run`: the script runs the inferior itself and prints
# `VISITS name calls bytes` lines and a last line `VISITS-END`.
import gdb
import os

FUNCTIONS = ["lm_p0_layout_scan_run", "lm_p0_prefix_scan_step", "lm_p0_scan_layout_prefix", "lm_p0_find_physical_line_end",
             "lm_p0_fence_scan_run", "lm_p0_disabled_scan_next", "lm_p0_parse_stream_step",
             "lm_p0_parse_fields_until_with_layout", "lm_p0_parse_group", "lm_p0_parse_nested"]
LIMIT = 400000
# The offsets of the fields of the P0 records in a production tool that has no debug information: read from the file
# written by a2_offsets.c, compiled against the header the CANDIDATE's build wrote (A2_OFFSETS=offsets.txt).
OFFSETS = {}
if os.environ.get("A2_OFFSETS"):
    with open(os.environ["A2_OFFSETS"], encoding="ascii") as handle:
        for line in handle:
            cells = line.split()
            if len(cells) == 2 and cells[1].isdigit():
                OFFSETS[cells[0]] = int(cells[1])


def say(text):
    gdb.write(text + "\n")


def reg(name):
    return int(gdb.parse_and_eval("$" + name)) & 0xFFFFFFFFFFFFFFFF


def memory(address):
    return int.from_bytes(gdb.selected_inferior().read_memory(address, 8).tobytes(), "little")


class Back(gdb.Breakpoint):
    """The place a traced frame goes back to: it stops only when the stack pointer is the caller's."""

    def __init__(self, address, caller_sp):
        super().__init__("*%d" % address, internal=True)
        self.silent = True
        self.caller_sp = caller_sp

    def stop(self):
        return reg("sp") == self.caller_sp


class Visits:
    def __init__(self):
        self.calls = dict((name, 0) for name in FUNCTIONS)
        self.bytes = dict((name, 0) for name in FUNCTIONS)
        self.answers = {}
        self.back = {}
        self.pending = {}
        self.entries = None
        self.backward = 0
        self.events = 0
        self.missing = []
        for name in FUNCTIONS:
            # By name, so that the tool is relocated before the address is taken; the star keeps the first instruction.
            # A function the tool does not hold (the step of the prefix in a tool before the follow-up) is said and skipped.
            try:
                marker = gdb.Breakpoint("*" + name, internal=True)
                marker.silent = True
            except gdb.error as error:
                self.missing.append(name)
                say("MISSING %s: %s" % (name, str(error)[:90]))

    def locate(self):
        """After the start of the program: the address of the first instruction of every function."""
        self.entries = {}
        for name in FUNCTIONS:
            # `long` is 32 bits on this target: the address is read as a long long.
            if name in self.missing:
                continue
            try:
                address = int(gdb.parse_and_eval("(unsigned long long) " + name))
            except gdb.error as error:
                self.missing.append(name)
                say("MISSING %s: %s" % (name, str(error)[:90]))
                continue
            if address == 0:
                self.missing.append(name)
                say("MISSING %s" % name)
                continue
            self.entries[address] = name

    def enter(self, name):
        self.calls[name] += 1
        start = pointer = 0
        if name == "lm_p0_layout_scan_run":
            pointer = reg("r9")
            start = memory(pointer)
        elif name == "lm_p0_prefix_scan_step":
            # (source, byte_count, incomplete, scan): the record is the fourth argument; its prefix_offset is the
            # next unread byte, read from the record at the entry and at the return.
            pointer = reg("r9")
            start = memory(pointer + OFFSETS.get("LmP0LayoutScan.prefix_offset", 0))
        elif name == "lm_p0_scan_layout_prefix":
            # (source, byte_count, start, out_offset, ...): the one-shot scan of the base, the wrapper of the step in
            # the follow-up; the content offset it answers (the fourth argument) against its start (the third).
            pointer = reg("r9")
            start = reg("r8")
        elif name == "lm_p0_find_physical_line_end":
            start = reg("r8")
        else:
            return
        key = (memory(reg("sp")), reg("sp") + 8)
        self.back[key] = Back(key[0], key[1])
        self.pending[key] = (name, start, pointer)

    def returned(self, key):
        self.events += 1
        name, start, pointer = self.pending.pop(key)
        item = self.back.pop(key)
        if item.is_valid():
            item.delete()
        if name == "lm_p0_layout_scan_run":
            end = memory(pointer)
            answer = int(gdb.parse_and_eval("$eax")) & 0xFFFFFFFF
            self.answers[answer] = self.answers.get(answer, 0) + 1
        elif name == "lm_p0_prefix_scan_step":
            end = memory(pointer + OFFSETS.get("LmP0LayoutScan.prefix_offset", 0))
        elif name == "lm_p0_scan_layout_prefix":
            end = memory(pointer)
        else:
            end = reg("rax")
        if end >= start:
            self.bytes[name] += end - start
        else:
            self.backward += 1

    def report(self):
        for name in FUNCTIONS:
            say("VISITS %s calls %d bytes %d" % (name, self.calls[name], self.bytes[name]))
        say("VISITS answers of the layout scan %s | a scan that went back %d" % (sorted(self.answers.items()), self.backward))
        say("VISITS functions the tool does not hold: %s" % (", ".join(self.missing) if self.missing else "none"))


visits = Visits()
gdb.execute("run")
while gdb.selected_inferior().pid != 0 and visits.events < LIMIT:
    frame = gdb.newest_frame()
    if frame is None or frame.pc() is None:
        break
    key = (int(frame.pc()), reg("sp"))
    if os.environ.get("VISITS_VERBOSE"):
        say("STOP pc=%x sp=%x" % key)
    if visits.entries is None:
        visits.locate()
        if os.environ.get("VISITS_VERBOSE"):
            say("ENTRIES %s" % " ".join("%s=%x" % (name, address) for address, name in visits.entries.items()))
    try:
        if key in visits.pending:
            visits.returned(key)
        elif key[0] in visits.entries:
            visits.enter(visits.entries[key[0]])
        else:
            say("STOP at %s pc=%x" % (frame.name(), key[0]))
            break
    except Exception as error:
        import traceback
        say("EVENT ERROR at %s: %s" % (frame.name(), error))
        say(traceback.format_exc()[-600:])
        break
    try:
        text = gdb.execute("continue", to_string=True)
        if "exited" in text:
            say("RUN: " + text.strip().replace("\n", " | ")[:200])
    except gdb.error as error:
        say("CONTINUE END: %s" % str(error)[:160])
        break
visits.report()
say("VISITS-END events %d" % visits.events)

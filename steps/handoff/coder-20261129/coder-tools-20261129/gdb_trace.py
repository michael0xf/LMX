# A trace of calls and returned statuses for interpreter kernel functions, driven from gdb's Python (source this file
# from a gdb command file instead of `run`): one line per call, `  depth function(args)` on entry and `<- status` on
# return. Breakpoints on the entries; for each entered frame a breakpoint at its return address that stops only when
# the stack pointer is the caller's (recursive functions share return addresses). The script runs the inferior itself.
# The names of Structures are read through an inferior call of lmx_graph_name_of; a failed call prints '?'.
import os
import re

import gdb

FUNCTIONS = [
    "lmx_graph_work_open_parts", "lmx_graph_block_body", "lmx_graph_eval_assignment",
    "lmx_graph_place_name", "lmx_graph_place_site", "lmx_graph_work_site", "lmx_graph_work_require",
    "lmx_graph_block_declaration", "lmx_graph_call_data", "lmx_graph_launch_value", "lmx_graph_launch_structure_value",
    "lmx_graph_invoke_data_value", "lmx_graph_method_run_value", "lmx_graph_place_store_int",
    "lmx_graph_place_store_scalar", "lmx_graph_work_open_row", "lmx_graph_work_scope",
    "lmx_graph_eval_explicit_call_value", "lmx_graph_application_head", "lmx_graph_launch_formals", "lmx_graph_work_finish",
    "lmx_graph_path_field", "lmx_graph_eval_number", "lmx_graph_store_path_int", "lmx_graph_path_int_store",
    "lmx_graph_visible_slot", "lmx_graph_work_data_find", "lmx_graph_return_value", "lmx_graph_block",
    "lmx_graph_launch_operand", "lmx_graph_read_received_value", "lmx_graph_eval_selected", "lmx_graph_call_data",
    "lmx_graph_step_place", "lmx_graph_work_bind_slot", "lmx_graph_admit_value", "lmx_graph_place_supplied",
    "lmx_graph_space_declare", "lmx_graph_space_declarations_part", "lmx_graph_receiver_bind", "lmx_graph_receiver_form_of",
    "lmx_graph_bind_formals", "lmx_graph_receiver_admit", "lmx_graph_receiver_make", "lmx_graph_fn_apply", "lmx_graph_fn_make",
    "lmx_graph_eval_fncall_value", "lmx_graph_eval_call_value", "lmx_graph_work_method", "lmx_graph_block_marked",
]
if len(gdb.string_to_argv(gdb.parameter("args"))) > 1 and gdb.string_to_argv(gdb.parameter("args"))[1].startswith("ONLY="):
    FUNCTIONS = gdb.string_to_argv(gdb.parameter("args"))[1][5:].split(",")
if os.environ.get("TRACE_ONLY"):
    # the environment names the functions to trace (comma separated) instead of the list above
    FUNCTIONS = os.environ["TRACE_ONLY"].split(",")
POINTER_ARGS = ("code", "data", "body", "scope", "holder", "statement", "raw", "expression", "given_code",
                "given_data", "structure", "application", "given_args", "declared", "args", "header", "nested", "owner")
TRACE = set(FUNCTIONS)
LIMIT = 900
count = [0]
rets = []
stack = []


def say(text):
    gdb.write(text + "\n")


def alive():
    return gdb.selected_inferior().pid != 0


def graph_name(graph, value):
    try:
        text = gdb.parse_and_eval("(char *) lmx_graph_name_of((LmxGraph *) %s, (void *) %s)" % (graph, value))
        if int(text) == 0:
            return "-"
        return text.string()
    except gdb.error:
        return "?"


def word(text):
    # the text at a char pointer, read from the inferior's memory (x/s and a cast fail on some values and charsets)
    try:
        address = int(text, 16)
        if address == 0:
            return "0"
        data = gdb.selected_inferior().read_memory(address, 96).tobytes()
        return "'" + data.split(b"\0", 1)[0].decode("utf-8", "replace") + "'"
    except Exception:
        return "?"


def describe(frame):
    args = {}
    for line in gdb.execute("info args", to_string=True).splitlines():
        match = re.match(r"l2_p\d+_\d+_(\w+) = (.*)", line.strip())
        if match:
            # an address may be followed by `<error reading variable>` or a symbol: the address alone is the expression
            text = match.group(2)
            if re.match(r"0x[0-9a-f]+[ <]", text + " "):
                text = text.split(" ", 1)[0]
            args[match.group(1)] = text
    graph = args.get("g")
    shown = []
    for key, value in args.items():
        if key == "g":
            continue
        if key in POINTER_ARGS and re.match(r"0x[0-9a-f]+|\(nil\)", value):
            address = "0" if value == "(nil)" else value
            shown.append("%s=%s" % (key, graph_name(graph, address) if address != "0" else "0"))
        elif key in ("name", "head_name", "declared", "head", "key", "field", "label", "word") and re.match(r"0x[0-9a-f]+", value):
            try:
                shown.append("%s=%s" % (key, word(value)))
            except Exception as error:  # a value gdb cannot read as a string
                shown.append("%s=%s" % (key, value[:22]))
        else:
            shown.append("%s=%s" % (key, value[:22]))
    return ", ".join(shown)


class Ret(gdb.Breakpoint):
    def __init__(self, address, caller_sp, level, label):
        super().__init__("*%d" % address, internal=True)
        self.silent = True
        self.address = address
        self.caller_sp = caller_sp
        self.level = level
        self.label = label

    def stop(self):
        return int(gdb.parse_and_eval("$sp")) == self.caller_sp


def drop_above(level):
    # the frame at `level` returned: every breakpoint of the frames above it is gone with them
    global rets, stack
    for item in rets:
        if item.level >= level and item.is_valid():
            item.delete()
    rets = [item for item in rets if item.level < level]
    stack = stack[:level]


for name in FUNCTIONS:
    marker = gdb.Breakpoint(name, internal=True)
    marker.silent = True

gdb.execute("run")
while alive() and count[0] < LIMIT:
    frame = gdb.newest_frame()
    if frame is None or frame.pc() is None:
        break
    pc = int(frame.pc())
    sp = int(frame.read_register("sp"))
    hit = [item for item in rets if item.is_valid() and item.address == pc and item.caller_sp == sp]
    if hit:
        count[0] += 1
        value = int(gdb.parse_and_eval("(unsigned)$eax")) & 0xFFFFFFFF
        if value >= 0x80000000:
            value -= 0x100000000
        say("%s<- %s %s" % ("  " * min(hit[0].level, 16), hit[0].label, value))
        level = hit[0].level
        drop_above(level)
        if rets and rets[-1].is_valid():
            # the caller may have returned through this address too: nothing to do, the loop goes on
            pass
        try:
            gdb.execute("continue", to_string=True)
        except gdb.error as error:
            say("CONTINUE END: %s" % str(error)[:120])
            break
        continue
    name = frame.name()
    if name not in TRACE:
        say("STOP at %s pc=%d" % (name, pc))
        break
    count[0] += 1
    level = len(stack)
    say("%s%s(%s)" % ("  " * min(level, 16), name, describe(frame)))
    stack.append(name)
    older = frame.older()
    if older is not None and older.pc() is not None:
        rets.append(Ret(int(older.pc()), int(older.read_register("sp")), level, name))
    try:
        gdb.execute("continue", to_string=True)
    except gdb.error as error:
        say("CONTINUE END: %s" % str(error)[:120])
        break
say("TRACE END events %d stack %d" % (count[0], len(stack)))

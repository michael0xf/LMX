# gdb (Python) trace of name preparation and name lookup in an accepted graph tool without debug information.
# Loaded by a command file that sets TRACE_NAME (the name followed) and TRACE_OUT (the trace file) first.
# Arguments are read by the x64 Windows convention at the first instruction of a function: rcx, rdx, r8, r9,
# then [rsp+0x28], [rsp+0x30], ... ; the result is rax at the return address. The offsets of the structures are
# those of the stage headers (lmx_arena.lm1.h, lmx.lm1.h); sizeof(LmxGraphWork) = 0xa8 is also seen in the code
# of lmx_graph_work_open_row (imul $0xa8).
import re
import struct

import gdb

NAME = TRACE_NAME  # noqa: F821 -- set by the command file
OUT = open(TRACE_OUT, "w", encoding="utf-8", newline="\n")  # noqa: F821

FUNCTIONS = ["lmx_graph_work_open_row", "lmx_graph_input_next", "lmx_graph_input_row", "lmx_graph_select_binding",
             "lmx_graph_space_declare", "lmx_graph_space_declarations_part", "lmx_graph_space_find",
             "lmx_graph_space_binding", "lmx_graph_lexical_binding"]


def say(text):
    OUT.write(text + "\n")
    OUT.flush()


def number(expression):
    return int(gdb.parse_and_eval(expression)) & 0xFFFFFFFFFFFFFFFF


def word(address):
    return struct.unpack("<Q", bytes(gdb.selected_inferior().read_memory(address, 8)))[0]


def text(address):
    if address == 0:
        return "0"
    memory = gdb.selected_inferior()
    found = b""
    while len(found) < 80:
        byte = bytes(memory.read_memory(address + len(found), 1))
        if byte == b"\0":
            break
        found += byte
    return '"' + found.decode("utf-8", errors="backslashreplace") + '"'


def hexa(value):
    return "0x%x" % value


def kind(g, address):
    if address == 0:
        return "-"
    return str(int(gdb.parse_and_eval("((int(*)(void*,void*))lmx_graph_kind)((void*)%d,(void*)%d)" % (g, address))))


def head(g, address):
    if address == 0:
        return "0"
    return text(number("((char*(*)(void*,void*))lmx_graph_name_of)((void*)%d,(void*)%d)" % (g, address)))


def arguments(count):
    rsp = number("$rsp")
    values = [number("$rcx"), number("$rdx"), number("$r8"), number("$r9")]
    while len(values) < count:
        values.append(word(rsp + 0x28 + 8 * (len(values) - 4)))
    return values[:count]


def backtrace(limit=14):
    lines = gdb.execute("backtrace %d" % limit, to_string=True).splitlines()
    return [re.sub(r"\s+", " ", line.strip()) for line in lines if line.startswith("#")]


gdb.execute("set pagination off")
gdb.execute("set confirm off")
gdb.execute("set print thread-events off")
gdb.execute("starti", to_string=True)
entries = {}
for name in FUNCTIONS:
    address = number("(long long)&" + name)
    entries[address] = name
    gdb.Breakpoint("*0x%x" % address)
returns = set()
pending = []
count = {}


def on_return(call):
    name, given = call["name"], call["args"]
    result = number("$rax")
    if name == "lmx_graph_work_open_row":
        g, frame, data, body, index, raw, supply, ordinal = given
        after = word(frame + 24)
        if after == call["rows_before"]:
            say("open_row #%d returns %d: no row (data %s index %d raw %s kind %s head %s)"
                % (call["seq"], result & 0xFFFFFFFF, hexa(data), index, hexa(raw), kind(g, raw), head(g, raw)))
        else:
            row = word(frame + 16) + (after - 1) * 0xA8
            say("open_row #%d returns %d: ROW name %s | value (raw) %s kind %s head %s | row\\cell %s row\\declared %s"
                " | frame %s data %s body %s index %d supply %d ordinal %d"
                % (call["seq"], result & 0xFFFFFFFF, text(word(row)), hexa(raw), kind(g, raw), head(g, raw),
                   hexa(word(row + 8)), hexa(word(row + 160)), hexa(frame), hexa(data), hexa(body), index,
                   supply & 0xFFFFFFFF, ordinal))
    elif name == "lmx_graph_input_next":
        g, data, cursor, item = given
        if result & 0xFFFFFFFF == 1:
            ordinal, slot, holder, at, declared, label, formal = [word(item + 8 * i) for i in range(7)]
            say("input_next #%d returns 1: data %s | holder %s at %d slot %d ordinal %d formal %d name %s |"
                " declared %s kind %s head %s" % (call["seq"], hexa(data), hexa(holder), at, slot, ordinal, formal,
                                                  text(label), hexa(declared), kind(g, declared), head(g, declared)))
        else:
            say("input_next #%d returns %d: data %s" % (call["seq"], result & 0xFFFFFFFF, hexa(data)))
    else:
        line = "%s #%d returns %s" % (name, call["seq"], hexa(result))
        if name == "lmx_graph_select_binding":
            selected = word(given[3]) if given[3] else 0
            line += " selected row %s" % hexa(selected)
            if selected:
                line += " (row name %s)" % text(word(selected))
        if name == "lmx_graph_input_row" and result:
            line += " (row name %s, row\\cell %s)" % (text(word(result)), hexa(word(result + 8)))
        if name in ("lmx_graph_select_binding", "lmx_graph_space_find", "lmx_graph_space_binding",
                    "lmx_graph_lexical_binding") and result:
            line += " kind %s head %s" % (kind(call["g"], result), head(call["g"], result))
        say(line)


def on_entry(name):
    count[name] = count.get(name, 0) + 1
    seq = count[name]
    widths = {"lmx_graph_work_open_row": 8, "lmx_graph_input_next": 4, "lmx_graph_input_row": 4,
              "lmx_graph_select_binding": 8, "lmx_graph_space_declare": 4, "lmx_graph_space_declarations_part": 4,
              "lmx_graph_space_find": 3, "lmx_graph_space_binding": 5, "lmx_graph_lexical_binding": 8}
    given = arguments(widths[name])
    follow = True
    call = {"name": name, "args": given, "seq": seq, "g": given[0]}
    if name == "lmx_graph_work_open_row":
        call["rows_before"] = word(given[1] + 24)
        say("open_row #%d entry: from %s" % (seq, " <- ".join(l.split(" in ")[-1].split(" ")[0] for l in backtrace(4)[1:])))
    elif name == "lmx_graph_input_next":
        pass
    elif name == "lmx_graph_space_declarations_part":
        say("space_declarations_part #%d entry: block %s kind %s head %s fields %d..%d"
            % (seq, hexa(given[1]), kind(given[0], given[1]), head(given[0], given[1]), given[2], given[3]))
        say("    " + "\n    ".join(backtrace(8)))
        follow = False
    elif name == "lmx_graph_space_declare":
        written = number("((char*(*)(void*,void*))lmx_graph_fn_decl_name)((void*)%d,(void*)%d)" % (given[0], given[2]))
        say("space_declare #%d entry: scope %s decl %s kind %s head %s written name %s"
            % (seq, hexa(given[1]), hexa(given[2]), kind(given[0], given[2]), head(given[0], given[2]), text(written)))
        say("    " + "\n    ".join(backtrace(8)))
        follow = False
    else:
        label = given[2] if name != "lmx_graph_input_row" else given[2]
        if text(label) != '"%s"' % NAME:
            return
        extra = ""
        if name == "lmx_graph_input_row":
            extra = " activation %s dynamic %d" % (hexa(given[1]), given[3] & 0xFFFFFFFF)
        else:
            extra = " scope %s kind %s head %s" % (hexa(given[1]), kind(given[0], given[1]), head(given[0], given[1]))
        say("%s #%d entry: name %s%s" % (name, seq, text(label), extra))
        say("    " + "\n    ".join(backtrace()))
    if follow:
        target = word(number("$rsp"))
        call["target"], call["rsp"] = target, number("$rsp") + 8
        pending.append(call)
        if target not in returns and target not in entries:
            returns.add(target)
            gdb.Breakpoint("*0x%x" % target)


while True:
    gdb.execute("continue", to_string=True)
    if gdb.selected_inferior().pid == 0:
        break
    pc, rsp = number("$pc"), number("$rsp")
    if pc in entries:
        on_entry(entries[pc])
        continue
    for call in reversed(pending):
        if call["target"] == pc and call["rsp"] == rsp:
            pending.remove(call)
            on_return(call)
            break
say("calls: " + ", ".join("%s %d" % (k, v) for k, v in sorted(count.items())))
say("exit code %s" % gdb.parse_and_eval("$_exitcode"))

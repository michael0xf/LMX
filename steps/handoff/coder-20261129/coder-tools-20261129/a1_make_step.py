# Working tool of coder for the slice P0/MIX A1 (the state and the step, buffer only; DESIGN-P0MIX.md, section 4):
# it splits lm_p0_parse_stream of a COPY of p0_parser.lm2 into the state record functions and one step function, without
# changing what the automaton does. The file given is not touched; the result is written to OUT (line ends kept).
#   python -I a1_make_step.py SRC OUT
# The shape: the record LmP0StreamState holds the ten locals of the stream. A step LOADS them, runs ONE iteration of
# the stream with the statements of the original body (not rewritten: one level less indented), and stores them back
# at every exit (lm_p0_parse_stream_leave, which also answers the exit). A member of the record is not passed as an
# argument directly: the translator answers «assignment value has unknown type» for it (the first attempt, 16:07).
# The exits: `status := 0` + `break` -> leave 0; a bare `break` -> leave 2 (the end of the source); `continue` -> leave 1;
# the end of the body -> leave 1.
import io
import re
import sys

LOCALS = [
    "    size_t: offset",
    "    size_t: line",
    "    c.LmP0IndentStack@: indent_stack",
    "    c.LmP0Stack@: stack",
    "    c.LmP0PendingDelimiter@: pending",
    "    c.LmP0PendingMix@: pending_mix",
    "    c.LmP0StreamEvent@: event",
    "    int: has_last_physical_level",
    "    int: group_base_set",
    "    size_t: last_physical_level",
]
ARGS = "offset, line, indent_stack, stack, pending, pending_mix, event, has_last_physical_level, group_base_set, last_physical_level"
OUTS = "@ offset, @ line, @ indent_stack, @ stack, @ pending, @ pending_mix, @ event, @ has_last_physical_level, @ group_base_set, @ last_physical_level"
PARAMS = ("c.LmP0StreamState@: state; size_t: offset; size_t: line; c.LmP0IndentStack@: indent_stack; c.LmP0Stack@: stack; "
          "c.LmP0PendingDelimiter@: pending; c.LmP0PendingMix@: pending_mix; c.LmP0StreamEvent@: event; "
          "int: has_last_physical_level; int: group_base_set; size_t: last_physical_level")
OUT_PARAMS = ("c.LmP0StreamState@: state; size_t@: offset; size_t@: line; c.LmP0IndentStack@@: indent_stack; c.LmP0Stack@@: stack; "
              "c.LmP0PendingDelimiter@@: pending; c.LmP0PendingMix@@: pending_mix; c.LmP0StreamEvent@@: event; "
              "int@: has_last_physical_level; int@: group_base_set; size_t@: last_physical_level")
NAMES = ARGS.split(", ")

POINTER = {"indent_stack": "c.LmP0IndentStack", "stack": "c.LmP0Stack", "pending": "c.LmP0PendingDelimiter",
           "pending_mix": "c.LmP0PendingMix", "event": "c.LmP0StreamEvent"}


def load_line(name):
    # a pointer member of the record is cast at the read, as the module casts such reads in its arguments
    value = "state\\%s" % name
    if name in POINTER:
        value = "(cast: (%s@) %s)" % (POINTER[name], value)
    return "    %s[0] := %s" % (name, value)


HEAD = [
    "# The state of the stream automaton at a returned boundary (the slice P0/MIX A1): what were the locals of",
    "# lm_p0_parse_stream. One step is one iteration of the stream (lm_p0_parse_stream_step); the record is",
    "# made and freed by the owner of the run. With the buffer input the automaton runs every step to the end, as",
    "# it did before the record existed. The ten values are loaded into the locals of a step at its start and stored",
    "# back at every exit; a member of the record is read and written by its name, never passed on as an argument.",
    "sub: lm_p0_parse_stream_load (" + OUT_PARAMS + ")",
] + [load_line(name) for name in NAMES] + [
    "end: lm_p0_parse_stream_load",
    "",
    "# Stores the ten values of a step into the state and answers the exit of the step.",
    "fn: lm_p0_parse_stream_leave (" + PARAMS + "; int: answer) int",
] + ["    state\\%s := %s" % (name, name) for name in NAMES] + [
    "    return: answer",
    "end: lm_p0_parse_stream_leave",
    "",
    "fn: lm_p0_stream_state_new (c.LmP0Document@: document) c.LmP0StreamState@",
    "    c.LmP0StreamState@: state 0",
] + LOCALS + [
    "    state := (cast: (c.LmP0StreamState@) c.lm_own_new_zero(c.sizeof(state[0])))",
    "    if: state = 0",
    "        lm_p0_set_diagnostic(document, 1, 0U, 0U, \"out of memory while creating the stream state\")",
    "        return: 0",
    "    ---",
    "@@INIT@@",
    "    document\\root := lm_p0_new_node(document, c.LM_P0_NODE_STRUCTURE)",
    "    if: (document\\root = 0)",
    "        c.lm_own_delete(state, 0)",
    "        return: 0",
    "    ---",
    "    document\\root\\span\\offset := 0U",
    "    document\\root\\span\\length := document\\source_length",
    "    indent_stack := lm_p0_indent_stack_new(document)",
    "    stack := lm_p0_stack_new()",
    "    pending := lm_p0_pending_delimiter_new()",
    "    pending_mix := lm_p0_pending_mix_new()",
    "    if: (((((indent_stack = 0) || (stack = 0)) || (pending = 0)) || (pending_mix = 0)) || (lm_p0_stack_ensure(document, stack, 0U) = 0))",
    "        if: ((pending = 0) || (pending_mix = 0))",
    "            lm_p0_set_diagnostic(document, 1, 0U, 0U, \"out of memory while creating pending stream state\")",
    "        ---",
    "        lm_p0_indent_stack_delete(indent_stack)",
    "        lm_p0_stack_delete(stack)",
    "        lm_p0_pending_delimiter_delete(pending)",
    "        lm_p0_pending_mix_delete(pending_mix)",
    "        c.lm_own_delete(state, 0)",
    "        return: 0",
    "    ---",
    "    stack\\parents[0] := document\\root\\as\\structure",
    "    stack\\owners[0] := document\\root",
    "    event := lm_p0_stream_event_new()",
    "    if: (event = 0)",
    "        lm_p0_set_diagnostic(document, 1, 0U, 0U, \"out of memory while creating stream event\")",
    "        lm_p0_indent_stack_delete(indent_stack)",
    "        lm_p0_stack_delete(stack)",
    "        lm_p0_pending_delimiter_delete(pending)",
    "        lm_p0_pending_mix_delete(pending_mix)",
    "        c.lm_own_delete(state, 0)",
    "        return: 0",
    "    ---",
] + ["    state\\%s := %s" % (name, name) for name in NAMES] + [
    "    return: state",
    "end: lm_p0_stream_state_new",
    "",
    "sub: lm_p0_stream_state_delete (c.LmP0StreamState@: state)",
] + LOCALS + [
    "    lm_p0_parse_stream_load(state, " + OUTS + ")",
    "    lm_p0_stream_event_delete(event)",
    "    lm_p0_indent_stack_delete(indent_stack)",
    "    lm_p0_stack_delete(stack)",
    "    lm_p0_pending_delimiter_delete(pending)",
    "    lm_p0_pending_mix_delete(pending_mix)",
    "    c.lm_own_delete(state, 0)",
    "end: lm_p0_stream_state_delete",
    "",
    "# One step of the stream: 1 to go on, 0 with the diagnostic set, 2 at the end of the source.",
    "fn: lm_p0_parse_stream_step (c.LmP0Document@: document; c.LmP0StreamState@: state) int",
    "    const: (char@: source)",
    "    size_t: byte_count",
] + LOCALS + [
    "    lm_p0_parse_stream_load(state, " + OUTS + ")",
    "    source := document\\source",
    "    byte_count := document\\source_length",
    "    if: offset > byte_count",
    "        return: lm_p0_parse_stream_leave(state, " + ARGS + ", 2)",
    "    ---",
]

TAIL_HEAD = [
    "    return: lm_p0_parse_stream_leave(state, " + ARGS + ", 1)",
    "end: lm_p0_parse_stream_step",
    "",
    "# The whole stream from its start, as before the record existed: the initial state, every step to the end of the",
    "# source, then what stands at the end (the pending MIX, the pending delimiter), and the state is freed.",
    "fn: lm_p0_parse_stream (c.LmP0Document@: document) int",
    "    c.LmP0StreamState@: state 0",
    "    int: step 1",
] + LOCALS + [
    "    state := lm_p0_stream_state_new(document)",
    "    if: state = 0",
    "        return: 0",
    "    ---",
    "    while: step = 1",
    "        step := lm_p0_parse_stream_step(document, state)",
    "    ---",
    "    lm_p0_parse_stream_load(state, " + OUTS + ")",
]


def strip_eol(line):
    return line[:-1] if line.endswith("\r") else line


def indent_of(text):
    return len(text) - len(text.lstrip(" "))


def shift(raw):
    return " " * (indent_of(raw) - 4) + raw.strip()


def main():
    source, out = sys.argv[1:3]
    text = io.open(source, encoding="utf-8", newline="").read()
    lines = text.split("\n")
    start = next(i for i, l in enumerate(lines) if l.startswith("fn: lm_p0_parse_stream ("))
    end = next(i for i in range(start, len(lines)) if strip_eol(lines[i]) == "end: lm_p0_parse_stream")
    loop = next(i for i in range(start, end) if strip_eol(lines[i]) == "    while: (offset <= byte_count)")
    close = next(i for i in range(loop + 1, end) if strip_eol(lines[i]) == "    ---")
    last = next(i for i in range(close, end) if strip_eol(lines[i]).startswith("    return: (status && (document"))
    frees = next(i for i in range(close, last) if strip_eol(lines[i]) == "    lm_p0_stream_event_delete(event)")
    # the locals of the original (after `source` and `byte_count`), compared with the list of this tool: `status`
    # stands between `event` and the three flags there and is not a part of the state
    declared = [strip_eol(l) for l in lines[start + 3:start + 14]]
    if declared != LOCALS[:7] + ["    int: status"] + LOCALS[7:]:
        raise SystemExit("the locals of the stream are not the ten this tool knows: %r" % (declared,))
    print("function %d..%d | loop %d | body %d..%d | end part %d..%d" % (start + 1, end + 1, loop + 1, loop + 2, close, close + 1, frees))
    leave = "return: lm_p0_parse_stream_leave(state, " + ARGS + ", %d)"
    new_body = []
    counts = {"continue": 0, "status-break": 0, "end": 0, "closers": 0}
    i = loop + 1
    while i < close:
        raw = strip_eol(lines[i])
        if raw.strip() == "":
            new_body.append("")
            i += 1
            continue
        if raw.strip() == "---":
            new_body.append(shift(raw))
            counts["closers"] += 1
            i += 1
            continue
        nxt = strip_eol(lines[i + 1]) if i + 1 < close else ""
        if re.match(r"^\s*status := 0\s*$", raw) and re.match(r"^\s*break\s*$", nxt):
            new_body.append(" " * (indent_of(raw) - 4) + leave % 0)
            counts["status-break"] += 1
            i += 2
            continue
        if re.match(r"^\s*break\s*$", raw):
            new_body.append(" " * (indent_of(raw) - 4) + leave % 2)
            counts["end"] += 1
            i += 1
            continue
        if re.match(r"^\s*continue\s*$", raw):
            new_body.append(" " * (indent_of(raw) - 4) + leave % 1)
            counts["continue"] += 1
            i += 1
            continue
        if re.search(r"(?<![A-Za-z0-9_\\.])status(?![A-Za-z0-9_])", raw):
            raise SystemExit("a status left in the body at line %d: %s" % (i + 1, raw))
        new_body.append(shift(raw))
        i += 1
    new_end = []
    for raw in lines[close + 1:frees]:
        if raw.strip() == "":
            continue
        line = raw.replace("(status && ", "(step != 0 && ")
        line = re.sub(r"(?<![A-Za-z0-9_\\.])status := 0", "step := 0", line)
        if "status" in line:
            raise SystemExit("a status left in the end part: %s" % line)
        new_end.append(" " * indent_of(line) + line.strip())
    # the initial values of the original, read from its own text: the lines between the length of the source and the
    # creation of the root -- the five values of the state (not its pointers, which are made after the root), and not
    # the status of the old function
    first_init = next(i for i in range(start, loop) if strip_eol(lines[i]) == "    byte_count := document\\source_length")
    last_init = next(i for i in range(start, loop) if strip_eol(lines[i]) == "    document\\root := lm_p0_new_node(document, c.LM_P0_NODE_STRUCTURE)")
    keep = ("offset", "line", "group_base_set", "has_last_physical_level", "last_physical_level")
    init = []
    for l in lines[first_init + 1:last_init]:
        name = strip_eol(l).strip().split(":=")[0].strip()
        if strip_eol(l) != "    status := 1" and not re.match(r"^\s+(indent_stack|stack|pending|pending_mix|event) := 0$", strip_eol(l)):
            if name not in keep:
                raise SystemExit("an initial value this tool does not know: %r" % (strip_eol(l),))
            init.append(strip_eol(l))
    if len(init) != 5:
        raise SystemExit("five initial values expected, %d read: %r" % (len(init), init))
    head = [line if line != "@@INIT@@" else "\x00" for line in HEAD]
    at = head.index("\x00")
    head = head[:at] + init + head[at + 1:]
    print("initial values taken from the original: %r" % (init,))
    result = head + new_body + list(TAIL_HEAD) + new_end + [
        "    lm_p0_stream_state_delete(state)",
        "    return: (step != 0 && (document\\diagnostic\\code = 0))",
        "end: lm_p0_parse_stream",
    ]
    out_lines = lines[:start] + result + lines[end + 1:]
    eol = "\r\n" if "\r\n" in text else "\n"
    io.open(out, "w", encoding="utf-8", newline="").write(eol.join(out_lines))
    print("counts: %s" % counts)
    print("wrote %s: %d lines (the source has %d)" % (out, len(out_lines), len(lines)))


if __name__ == "__main__":
    main()

# Working tool of coder for the slice P0/MIX A2 (the sequential input with `need more`; DESIGN-P0MIX-A2.md):
# it makes the candidate sources from the published ones (HEAD 700d288e5: the tree must be clean for these paths)
# and the parts of the slice. Nothing is typed twice: the statements the slice keeps are those of the published
# text; a part replaces a whole function, or an anchor found exactly once is rewritten.
#   python -I a2_make.py REPO PARTS
# REPO/selfbuild/src/l2src/p0_parser.lm2, p0_own.lm2, l2_graph_tool.lm2 and REPO/selfbuild/tools/build.lm2, suite.lm2
# are written in place (line ends kept: the files are LF).
import io
import os
import re
import sys

BS = chr(92)
EOL = BS + "n"


def read(path):
    with io.open(path, encoding="utf-8", newline="") as handle:
        return handle.read()


def write(path, text):
    if "\r" in text:
        raise SystemExit("a carriage return in " + path)
    with io.open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def once(text, old, new, what):
    count = text.count(old)
    if count != 1:
        raise SystemExit("%s: the anchor is found %d times: %r" % (what, count, old[:90]))
    return text.replace(old, new)


def once_re(text, pattern, new, what):
    found = re.findall(pattern, text, re.S)
    if len(found) != 1:
        raise SystemExit("%s: the pattern is found %d times" % (what, len(found)))
    return re.sub(pattern, lambda match: new, text, count=1, flags=re.S)

def block_range(lines, name):
    """[first, last) indexes of the lines of the function NAME, with the comment lines right above it."""
    head = re.compile(r"^(fn|sub): " + re.escape(name) + r" ")
    starts = [i for i, line in enumerate(lines) if head.match(line)]
    if len(starts) != 1:
        raise SystemExit("function %s: %d heads" % (name, len(starts)))
    start = starts[0]
    ends = [i for i in range(start, len(lines)) if lines[i] == "end: " + name]
    if ends:
        if len(ends) != 1:
            raise SystemExit("function %s: %d ends" % (name, len(ends)))
        last = ends[0] + 1
    else:
        # A file whose functions end with their return: the block ends at the first empty line.
        blanks = [i for i in range(start + 1, len(lines)) if lines[i] == ""]
        if not blanks:
            raise SystemExit("function %s: no end" % name)
        last = blanks[0]
    first = start
    while first > 0 and lines[first - 1].startswith("#"):
        first -= 1
    return first, last


LEAVE = "lm_p0_parse_stream_leave(state, offset, line, indent_stack, stack, pending, pending_mix, event, has_last_physical_level, group_base_set, last_physical_level, "
TEN = "offset, line, indent_stack, stack, pending, pending_mix, event, has_last_physical_level, group_base_set, last_physical_level"


def make_parser(repo, parts):
    path = os.path.join(repo, "selfbuild", "src", "l2src", "p0_parser.lm2")
    src = read(path)
    if "lm_p0_layout_scan_run" in src:
        raise SystemExit("p0_parser.lm2 is already made")
    lines = src.split("\n")

    # 1. The tail of the scan of the next event of a disabled block: the published statements, read from the record.
    first, last = block_range(lines, "lm_p0_disabled_scan_next_event")
    body = lines[first:last]
    marks = [i for i, line in enumerate(body) if line == "        line_end := lm_p0_find_layout_line_end(source, byte_count, line_start)"]
    if len(marks) != 1:
        raise SystemExit("the tail of the disabled scan: %d marks" % len(marks))
    if body[-1] != "end: lm_p0_disabled_scan_next_event":
        raise SystemExit("the block of the disabled scan does not end with its end line")
    tail = body[marks[0]:-1]
    if tail[-2:] != ["    ---", "    return: 1"]:
        raise SystemExit("the tail of the disabled scan does not end as expected: %r" % tail[-2:])
    tail_text = "\n".join(tail)
    tail_text = once(tail_text, "line_end := lm_p0_find_layout_line_end(source, byte_count, line_start)", "line_end := layout" + BS + "scan_index", "the disabled tail")
    line_count = tail_text.count("line[0]")
    if line_count == 0:
        raise SystemExit("the disabled tail: no line[0]")
    tail_text = tail_text.replace("line[0]", "m" + BS + "line")
    advance = "lm_p0_advance_layout_line(source, byte_count, line_start, line_end, offset, line)"
    advance_count = tail_text.count(advance)
    tail_text = tail_text.replace(
        advance,
        "lm_p0_advance_layout_line(source, byte_count, line_start, line_end, (cast: (size_t@) (@ m" + BS + "offset)), (cast: (size_t@) (@ m" + BS + "line)))")
    tail_text, offset_count = re.subn(r"(?<![\\A-Za-z0-9_])offset(?![A-Za-z0-9_])", lambda match: "m" + BS + "offset", tail_text)
    if offset_count != 0:
        raise SystemExit("the disabled tail: a bare offset the advance does not explain")
    tail_text, group_count = re.subn(r"(?<![\\A-Za-z0-9_])group_base_set(?![A-Za-z0-9_])", lambda match: "(cast: (int@) (@ m" + BS + "group_base_set))", tail_text)
    disabled_next = read(os.path.join(parts, "disabled_next.lm2")).rstrip("\n").replace("@@TAIL@@", tail_text) + "\n"
    print("the disabled tail: %d lines | line[0] %d | the advance of the line %d | group_base_set %d" % (len(tail), line_count, advance_count, group_count))

    # 2. Whole functions replaced by the parts.
    def span(first_name, last_name=None):
        a, b = block_range(lines, first_name)
        if last_name is not None:
            c, d = block_range(lines, last_name)
            if c != b and not (c == b + 1 and lines[b] == ""):
                raise SystemExit("%s and %s are not neighbours" % (first_name, last_name))
            b = d
        return a, b

    def part(name):
        return read(os.path.join(parts, name)).rstrip("\n").split("\n")

    changes = [
        span("lm_p0_find_layout_line_end_from"),
        span("lm_p0_scan_raw_comment_block", "lm_p0_scan_block_string_event"),
        span("lm_p0_disabled_scan_next_event"),
        span("lm_p0_validate_disabled_block"),
        span("lm_p0_parse_stream"),
        span("lm_p0_parse_bytes", "lm_p0_parse_bytes_observed"),
        span("lm_p0_document_destroy"),
    ]
    texts = [
        part("layout_scan.lm2"),
        part("fence_scan.lm2"),
        disabled_next.rstrip("\n").split("\n"),
        part("disabled_run.lm2"),
        part("stream_run.lm2"),
        part("entries.lm2"),
        part("entries_destroy.lm2"),
    ]
    step_first, step_last = block_range(lines, "lm_p0_parse_stream_step")
    out = []
    at = 0
    for (a, b), text_lines in sorted(zip(changes, texts), key=lambda item: item[0][0]):
        if a < at:
            raise SystemExit("the replaced blocks overlap")
        out.extend(lines[at:a])
        out.extend(text_lines)
        at = b
    out.extend(lines[at:])
    before = len(out)
    step_first, step_last = block_range(out, "lm_p0_parse_stream_step")
    out[step_first:step_first] = part("stream_finish.lm2") + [""]
    print("the stream helpers: %d lines before the step (the step was at %d)" % (len(out) - before, step_first))
    text = "\n".join(out)

    # 3. The record of the state: its two scan records, the phase and the place of the last `need more`.
    text = once(
        text,
        "    size_t: last_physical_level\n    state := (cast: (c.LmP0StreamState@) c.lm_own_new_zero(c.sizeof(state[0])))\n",
        "    size_t: last_physical_level\n    c.LmP0LayoutScan@: layout 0\n    c.LmP0FenceScan@: fence 0\n"
        "    state := (cast: (c.LmP0StreamState@) c.lm_own_new_zero(c.sizeof(state[0])))\n",
        "the creation of the state: the head")
    # The three failures of the creation that follow free the two records with the state.
    plain = "        c.lm_own_delete(state, 0)\n        return: 0\n"
    if text.count(plain) != 3:
        raise SystemExit("the creation of the state: %d plain failures" % text.count(plain))
    text = text.replace(plain, "        c.lm_own_delete(fence, 0)\n        c.lm_own_delete(layout, 0)\n" + plain)
    text = once(
        text,
        "        lm_p0_set_diagnostic(document, 1, 0U, 0U, \"out of memory while creating the stream state\")\n        return: 0\n    ---\n",
        "        lm_p0_set_diagnostic(document, 1, 0U, 0U, \"out of memory while creating the stream state\")\n        return: 0\n    ---\n"
        "    # The two scan records of the state (the slice P0/MIX A2): the layout line and a fence block are scanned through\n"
        "    # them; the record of a disabled block is made when the first one is met.\n"
        "    layout := (cast: (c.LmP0LayoutScan@) c.lm_own_new_zero(c.sizeof(c.LmP0LayoutScan)))\n"
        "    fence := (cast: (c.LmP0FenceScan@) c.lm_own_new_zero(c.sizeof(c.LmP0FenceScan)))\n"
        "    if: (layout = 0) || (fence = 0)\n"
        "        lm_p0_set_diagnostic(document, 1, 0U, 0U, \"out of memory while creating the scan records of the stream state\")\n"
        "        c.lm_own_delete(fence, 0)\n"
        "        c.lm_own_delete(layout, 0)\n"
        "        c.lm_own_delete(state, 0)\n"
        "        return: 0\n"
        "    ---\n",
        "the creation of the state: the records")
    text = once(
        text,
        "    state" + BS + "last_physical_level := last_physical_level\n    return: state\nend: lm_p0_stream_state_new\n",
        "    state" + BS + "last_physical_level := last_physical_level\n"
        "    state" + BS + "phase := c.LM_P0_STREAM_PHASE_TOP\n"
        "    state" + BS + "need_offset := 0U\n"
        "    state" + BS + "layout := layout\n"
        "    state" + BS + "fence := fence\n"
        "    return: state\nend: lm_p0_stream_state_new\n",
        "the creation of the state: the end")
    text = once(
        text,
        "    lm_p0_parse_stream_load(state, @ offset, @ line, @ indent_stack, @ stack, @ pending, @ pending_mix, @ event, @ has_last_physical_level, @ group_base_set, @ last_physical_level)\n"
        "    lm_p0_stream_event_delete(event)\n",
        "    lm_p0_parse_stream_load(state, @ offset, @ line, @ indent_stack, @ stack, @ pending, @ pending_mix, @ event, @ has_last_physical_level, @ group_base_set, @ last_physical_level)\n"
        "    # What a measurement in progress owns is freed with the state, then its records (the slice P0/MIX A2).\n"
        "    if: (state" + BS + "disabled != 0)\n"
        "        lm_p0_disabled_scan_close((cast: (c.LmP0DisabledScan@) state" + BS + "disabled))\n"
        "        c.lm_own_delete((cast: (@) state" + BS + "disabled), 0)\n"
        "    c.lm_own_delete((cast: (@) state" + BS + "fence), 0)\n"
        "    c.lm_own_delete((cast: (@) state" + BS + "layout), 0)\n"
        "    lm_p0_stream_event_delete(event)\n",
        "the freeing of the state")

    # 4. The step.
    text = once(
        text,
        "# One step of the stream: 1 to go on, 0 with the diagnostic set, 2 at the end of the source.\n",
        "# One step of the stream: 1 to go on, 0 with the diagnostic set, 2 at the end of the source, 3 `need more` -- a\n"
        "# source that is not complete and a byte the step needs has not arrived; the state keeps the place and the\n"
        "# measurement in progress, and nothing of the tree, of the stacks, of the pending items or of the diagnostic\n"
        "# changed (the slice P0/MIX A2).\n",
        "the comment of the step")
    text = once(
        text,
        "        return: " + LEAVE + "2)\n    ---\n    size_t: line_start\n",
        "        return: " + LEAVE + "2)\n    ---\n"
        "    if: (document" + BS + "source_incomplete != 0)\n"
        "        # Nothing arrived since the last `need more`: the step answers it again and reads nothing (no observation, no\n"
        "        # node). A CR as the last arrived byte may be the first byte of a CRLF: its line break is not known yet.\n"
        "        if: (state" + BS + "need_offset = byte_count)\n"
        "            return: " + LEAVE + "c.LM_P0_STREAM_NEED_MORE)\n"
        "        if: (source[(byte_count - 1U)] = '" + BS + "r')\n"
        "            state" + BS + "need_offset := byte_count\n"
        "            return: " + LEAVE + "c.LM_P0_STREAM_NEED_MORE)\n"
        "        ---\n"
        "    ---\n"
        "    size_t: line_start\n",
        "the step: the guard of the incomplete source")
    step_head = (
        "    c.LmP0LayoutScan@: layout 0\n"
        "    c.LmP0FenceScan@: fence 0\n"
        "    int: fence_answer 0\n"
        "    line_start := offset\n"
        "    if: (state" + BS + "phase = c.LM_P0_STREAM_PHASE_DISABLED)\n"
        "        return: lm_p0_stream_disabled_finish(document, state, " + TEN + ")\n"
        "    if: (state" + BS + "phase = c.LM_P0_STREAM_PHASE_FENCE)\n"
        "        return: lm_p0_stream_fence_finish(document, state, " + TEN + ")\n"
        "    # A fence block at the start of the line -- a raw comment block, or a block string -- is read through the record of\n"
        "    # the state, and its answer is applied there (lm_p0_stream_fence_finish).\n"
        "    if: ((state" + BS + "phase = c.LM_P0_STREAM_PHASE_TOP) && (line_start < byte_count)) && ((source[line_start] = '*') || (source[line_start] = '='))\n"
        "        fence := (cast: (c.LmP0FenceScan@) state" + BS + "fence)\n"
        "        if: (source[line_start] = '*')\n"
        "            lm_p0_fence_scan_start(fence, c.LM_P0_FENCE_RAW_COMMENT, line_start, line)\n"
        "        else:\n"
        "            lm_p0_fence_scan_start(fence, c.LM_P0_FENCE_BLOCK_STRING, line_start, line)\n"
        "        ---\n"
        "        fence_answer := lm_p0_stream_fence_finish(document, state, " + TEN + ")\n"
        "        if: (fence_answer != 4)\n"
        "            return: fence_answer\n"
        "        ---\n"
        "    ---\n"
        "    # The first line of a bracket group's document is the rest of the line the bracket stands on: it has no\n"
        "    # indent of its own, its dots are text, and a bracket opened on it is continued as that whole line is.\n"
        "    group_tail := ((document" + BS + "group != 0) && (line_start = 0U))\n"
        "    # The layout line is applied only when its end is known (the slice P0/MIX A2). The scan keeps its record in the\n"
        "    # state: with a source that is not complete it stops where a byte it needs has not arrived, the step answers\n"
        "    # `need more`, and nothing of the line is applied.\n"
        "    layout := (cast: (c.LmP0LayoutScan@) state" + BS + "layout)\n"
        "    if: (state" + BS + "phase = c.LM_P0_STREAM_PHASE_TOP)\n"
        "        lm_p0_layout_scan_start(source, byte_count, layout, offset, group_tail, (cast: (size_t) document" + BS + "group_indent), (cast: (size_t) document" + BS + "group_dots))\n"
        "    if: (lm_p0_layout_scan_run(document, source, byte_count, layout) = c.LM_P0_STREAM_NEED_MORE)\n"
        "        # A scan that examined nothing of the line leaves the step at its top: the next step starts the line again,\n"
        "        # as a fence block may open it.\n"
        "        state" + BS + "phase := c.LM_P0_STREAM_PHASE_LAYOUT\n"
        "        if: ((layout" + BS + "scan_index = line_start) && (layout" + BS + "token = c.LM_P0_LAYOUT_TOKEN_NONE)) && ((layout" + BS + "region = c.LM_P0_LAYOUT_REGION_LINE) && (layout" + BS + "depth = 0U))\n"
        "            state" + BS + "phase := c.LM_P0_STREAM_PHASE_TOP\n"
        "        ---\n"
        "        state" + BS + "need_offset := byte_count\n"
        "        return: " + LEAVE + "c.LM_P0_STREAM_NEED_MORE)\n"
        "    state" + BS + "phase := c.LM_P0_STREAM_PHASE_TOP\n"
        "    line_end := layout" + BS + "scan_index\n")
    text = once_re(
        text,
        r"    line_start := offset\n    if: lm_p0_scan_raw_comment_block\(.*?    line_end := lm_p0_find_layout_line_end_from\([^\n]*\)\n",
        step_head,
        "the step: the head of the line")
    disabled_branch = (
        "        if: (lm_p0_validate_disabled_item_text(document, text, text_length, line, header_column) = 0)\n"
        "            return: " + LEAVE + "0)\n"
        "        # The lines of the block are read through the record of the state (lm_p0_stream_disabled_open,\n"
        "        # lm_p0_stream_disabled_finish): with a source that is not complete the measurement may answer `need more`\n"
        "        # and go on from its record; the next step starts again at the `%` line.\n"
        "        if: (lm_p0_stream_disabled_open(document, state, indent_stack, group_base_set, next_offset, next_line, level, line, header_column, ((cast: (size_t) (text - source))), text_length, node_flags) = 0)\n"
        "            return: " + LEAVE + "0)\n"
        "        return: lm_p0_stream_disabled_finish(document, state, " + TEN + ")\n")
    text = once_re(
        text,
        r"        if: \(lm_p0_validate_disabled_block\(.*?        line := disabled_next_line\n        return: lm_p0_parse_stream_leave\([^\n]*\)\n",
        disabled_branch,
        "the step: the disabled block")
    text = once(
        text,
        "        size_t: disabled_next_offset\n        size_t: disabled_next_line\n",
        "",
        "the step: the two locals of the disabled block")

    # 5. The queued MIX events keep offsets: the text is made at the flush from the block the source has now.
    text = once(
        text,
        "        c.LmP0StreamEvent@: event\n        event := lm_p0_stream_event_new()\n",
        "        c.LmP0StreamEvent@: event\n        const: (char@: source)\n        source := document" + BS + "source\n        event := lm_p0_stream_event_new()\n",
        "the flush of the MIX: the source")
    text = once(
        text,
        "        event[0] := pending_mix" + BS + "events[i]\n        event" + BS + "level := level\n",
        "        event[0] := pending_mix" + BS + "events[i]\n"
        "        # The queued event keeps the offset of its text in the bytes of the source; the pointer is made here from the\n"
        "        # block the source has now: a source that arrives in parts gets a new block when it grows (lm_p0_parse_append).\n"
        "        event" + BS + "text := (source + event" + BS + "offset)\n"
        "        event" + BS + "level := level\n",
        "the flush of the MIX: the text")
    write(path, text)
    print("p0_parser.lm2: %d lines -> %d lines" % (len(lines), text.count("\n") + 1))


def make_own(repo, parts):
    path = os.path.join(repo, "selfbuild", "src", "l2src", "p0_own.lm2")
    src = read(path)
    if "lm_own_arena_grow_bytes" in src:
        raise SystemExit("p0_own.lm2 is already made")
    src = src.rstrip("\n") + "\n" + read(os.path.join(parts, "p0_own_add.lm2"))
    write(path, src)
    print("p0_own.lm2: %d lines" % (src.count("\n") + 1))


def H(lines):
    """The text of the header as the build's string holds it: the lines joined by its line escape."""
    return EOL.join(lines) + EOL


def make_build(repo):
    path = os.path.join(repo, "selfbuild", "tools", "build.lm2")
    b = read(path)
    if "lm_p0_parse_begin" in b:
        raise SystemExit("build.lm2 is already made")
    # The records of the stream state move before the document: the document names the state now.
    head = "struct: LmP0PendingDelimiter" + EOL
    tail = "end: LmP0StreamState" + EOL
    if b.count(head) != 1 or b.count(tail) != 1:
        raise SystemExit("the records of the state are not found once")
    k1 = b.index(head)
    k2 = b.index(tail, k1) + len(tail) + len(EOL)
    block = b[k1:k2]
    b = b[:k1] + b[k2:]
    block = once(
        block,
        H(["    int: group_base_set", "    size_t: last_physical_level", "end: LmP0StreamState"]),
        H([
            "    int: group_base_set",
            "    size_t: last_physical_level",
            "    # The sequential input (the slice P0/MIX A2). phase is 0 at the top of the loop and 1, 2 or 3 while the step waits",
            "    # in a layout line, a fence block or a disabled block; need_offset is the length of the source at the last `need",
            "    # more`; layout, fence and disabled are the records of those measurements (disabled is made at the first disabled",
            "    # block of the stream).",
            "    int: phase",
            "    size_t: need_offset",
            "    @: LmP0LayoutScan layout",
            "    @: LmP0FenceScan fence",
            "    @: LmP0DisabledScan disabled",
            "end: LmP0StreamState",
        ]),
        "the record of the state")
    block += H([
        "struct: LmP0LayoutScan",
        "    # The state of the scan of a layout line (lm_p0_layout_scan_start, lm_p0_layout_scan_run in p0_parser.lm2).",
        "    # scan_index is the position; depth counts the brackets opened on the line and not closed; current_line_indent",
        "    # and current_line_dot_level are the indent and the dots of the line the scan is on; the three stacks hold, for",
        "    # each open bracket, the indent and the dots of the line it was opened on and the bracket itself. With a source",
        "    # that arrives in parts the scan also keeps what it is inside: region is 0 on the line and 1 inside a brace mark",
        "    # (mark_depth its braces not yet closed, mark_open the opening one); token is 0 or one of",
        "    # LM_P0_LAYOUT_TOKEN_*: a Python string, a character or a prefixed quote (token_prefixed; token_start its",
        "    # quote), a quoted token of a double quote or of backticks (token_quote), a line comment, or a fence block at a",
        "    # line start inside a mark (token_stage, fence_char, fence_count, token_start, token_line). prefix_done is 1",
        "    # once the indent and the dots of the line the scan starts on are read: with a source that is not complete",
        "    # that is the first byte of the line that is no space and no level dot (lm_p0_layout_scan_run).",
        "    size_t: scan_index",
        "    size_t: depth",
        "    size_t: current_line_indent",
        "    size_t: current_line_dot_level",
        "    []: size_t delimiter_indent_stack c.LM_P0_LAYOUT_DELIMITER_STACK_LIMIT",
        "    []: size_t delimiter_dot_stack c.LM_P0_LAYOUT_DELIMITER_STACK_LIMIT",
        "    []: char delimiter_stack c.LM_P0_LAYOUT_DELIMITER_STACK_LIMIT",
        "    int: region",
        "    size_t: mark_depth",
        "    size_t: mark_open",
        "    int: token",
        "    int: token_prefixed",
        "    int: token_stage",
        "    char: token_quote",
        "    char: fence_char",
        "    size_t: token_start",
        "    size_t: token_line",
        "    size_t: fence_count",
        "    int: prefix_done",
        "end: LmP0LayoutScan",
    ])
    block += H([
        "struct: LmP0FenceScan",
        "    # The state of the scan of a fence block of the stream (lm_p0_fence_scan_start, lm_p0_fence_scan_run in",
        "    # p0_parser.lm2): a raw comment block (kind 1) or a block string (kind 2) whose fence line starts at line_start",
        "    # on line line. stage is 1 while the fence line is read and 2 while its closing fence line is searched;",
        "    # fence_count is the length of the fence. In the search scan_start is the start of the physical line examined,",
        "    # scan_index the position examined up to, scan_line its line number, and content_start and content_end the",
        "    # content of a block string.",
        "    int: kind",
        "    int: stage",
        "    size_t: line_start",
        "    size_t: line",
        "    size_t: fence_count",
        "    size_t: scan_start",
        "    size_t: scan_index",
        "    size_t: scan_line",
        "    size_t: content_start",
        "    size_t: content_end",
        "end: LmP0FenceScan",
    ])
    block += H([
        "struct: LmP0DisabledScan",
        "    # The measurement of a disabled block of the stream (lm_p0_disabled_scan_* in p0_parser.lm2). offset and line",
        "    # are the boundary of the event of the lines of the block the scan goes on from; indent is the clone of the",
        "    # indent stack, state the state of the block, event its event; subphase is 0 at that boundary, 1 inside the",
        "    # layout line of the event and 2 inside a fence block, read through layout and fence -- the two scan records of",
        "    # the stream state, borrowed. group_base_set is what the levels of its lines keep. The facts of the line of the",
        "    # marker make the event of the block: base_level (its level), header_line, header_column, header_offset and",
        "    # header_length (its text), node_flags.",
        "    @: LmP0IndentStack indent",
        "    @: LmP0DisabledState state",
        "    @: LmP0StreamEvent event",
        "    @: LmP0LayoutScan layout",
        "    @: LmP0FenceScan fence",
        "    int: subphase",
        "    size_t: offset",
        "    size_t: line",
        "    int: group_base_set",
        "    size_t: base_level",
        "    size_t: header_line",
        "    size_t: header_column",
        "    size_t: header_offset",
        "    size_t: header_length",
        "    unsigned: node_flags",
        "end: LmP0DisabledScan",
    ])
    document = "struct: LmP0Document" + EOL
    b = once(b, document, block + document, "the records before the document")
    b = once(
        b,
        H(["    size_t: probe_base", "end: LmP0Document"]),
        H([
            "    size_t: probe_base",
            "    # The source that arrives in parts (lm_p0_parse_begin, lm_p0_parse_append, lm_p0_parse_continue in",
            "    # p0_parser.lm2). source_incomplete is 0 while the source ends at source_length (a file, a buffer, a nested",
            "    # document) and 1 while a reader may append bytes; source_capacity is what the block of the source holds;",
            "    # stream is the state of the stream between two answers `need more` (0 otherwise).",
            "    size_t: source_capacity",
            "    int: source_incomplete",
            "    @: LmP0StreamState stream",
            "end: LmP0Document",
        ]),
        "the record of the document")
    # The scratch of the layout scan is the record now.
    scratch = EOL + H([
        "struct: LmP0LayoutScratch",
        "    []: size_t delimiter_indent_stack c.LM_P0_LAYOUT_DELIMITER_STACK_LIMIT",
        "    []: size_t delimiter_dot_stack c.LM_P0_LAYOUT_DELIMITER_STACK_LIMIT",
        "    []: char delimiter_stack c.LM_P0_LAYOUT_DELIMITER_STACK_LIMIT",
        "end: LmP0LayoutScratch",
    ])
    b = once(b, scratch, EOL, "the scratch of the layout scan")
    b = once(b, EOL + EOL + EOL + "struct: LmP0FileScratch", EOL + EOL + "struct: LmP0FileScratch", "the empty line after the scratch")
    defines = ""
    for name, value in [
        ("LM_P0_STREAM_NEED_MORE", "3"),
        ("LM_P0_STREAM_PHASE_TOP", "0"),
        ("LM_P0_STREAM_PHASE_LAYOUT", "1"),
        ("LM_P0_STREAM_PHASE_FENCE", "2"),
        ("LM_P0_STREAM_PHASE_DISABLED", "3"),
        ("LM_P0_LAYOUT_REGION_LINE", "0"),
        ("LM_P0_LAYOUT_REGION_MARK", "1"),
        ("LM_P0_LAYOUT_TOKEN_NONE", "0"),
        ("LM_P0_LAYOUT_TOKEN_PYTHON", "1"),
        ("LM_P0_LAYOUT_TOKEN_C_QUOTED", "2"),
        ("LM_P0_LAYOUT_TOKEN_QUOTED", "3"),
        ("LM_P0_LAYOUT_TOKEN_COMMENT", "4"),
        ("LM_P0_LAYOUT_TOKEN_FENCE", "5"),
        ("LM_P0_FENCE_OPENER", "1"),
        ("LM_P0_FENCE_SEARCH", "2"),
        ("LM_P0_FENCE_RAW_COMMENT", "1"),
        ("LM_P0_FENCE_BLOCK_STRING", "2"),
        ("LM_P0_DISABLED_SUB_BOUNDARY", "0"),
        ("LM_P0_DISABLED_SUB_LAYOUT", "1"),
        ("LM_P0_DISABLED_SUB_FENCE", "2"),
    ]:
        defines += "define: " + name + " " + value + EOL
    limit = "define: LM_P0_LAYOUT_DELIMITER_STACK_LIMIT 256U" + EOL
    b = once(b, limit, limit + defines, "the defines")
    b = once(
        b,
        "    own_names[23] := \"lm_own_arena_absorb\"\n",
        "    own_names[23] := \"lm_own_arena_absorb\"\n    own_names[24] := \"lm_own_arena_grow_bytes\"\n",
        "the exports of the ownership port")
    b = once(b, "char@@: own_names c.calloc(24U, sizeof(char@))", "char@@: own_names c.calloc(25U, sizeof(char@))", "the list of the exports of the ownership port")
    b = once(b, "\"p0_own\", own_names, 24, 1)", "\"p0_own\", own_names, 25, 1)", "the count of the exports of the ownership port")
    b = once(
        b,
        "    parser_names[24] := \"lm_p0_parse_file_observed\"\n",
        "    parser_names[24] := \"lm_p0_parse_file_observed\"\n"
        "    parser_names[25] := \"lm_p0_parse_begin\"\n"
        "    parser_names[26] := \"lm_p0_parse_append\"\n"
        "    parser_names[27] := \"lm_p0_parse_continue\"\n",
        "the prototypes of the parser")
    b = once(b, "char@@: parser_names c.calloc(25U, sizeof(char@))", "char@@: parser_names c.calloc(28U, sizeof(char@))", "the list of the prototypes of the parser")
    b = once(b, "\"p0_parser\", parser_names, 25, 1)", "\"p0_parser\", parser_names, 28, 1)", "the count of the prototypes of the parser")
    write(path, b)
    print("build.lm2: written")


def make_tool(repo, parts):
    path = os.path.join(repo, "selfbuild", "src", "l2src", "l2_graph_tool.lm2")
    src = read(path)
    if "lm_graph_p0_parts_file" in src:
        raise SystemExit("l2_graph_tool.lm2 is already made")
    lines = src.split("\n")
    first, last = block_range(lines, "lm_graph_p0_command")
    new = []
    for name in ("tool_same.lm2", "tool_parts.lm2", "tool_command.lm2"):
        # The tool's functions end with their return, as the rest of this file does.
        new.extend([line for line in read(os.path.join(parts, name)).rstrip("\n").split("\n") if not line.startswith("end: ")])
        if name != "tool_command.lm2":
            new.append("")
    out = lines[:first] + new + lines[last:]
    write(path, "\n".join(out))
    print("l2_graph_tool.lm2: %d lines -> %d lines" % (len(lines), len(out)))


def make_suite(repo):
    path = os.path.join(repo, "selfbuild", "tools", "suite.lm2")
    s = read(path)
    if "\"parts\"" in s:
        raise SystemExit("suite.lm2 is already made")
    s = once(
        s,
        "    char@@: words c.calloc(5U, sizeof(char@))\n",
        "    char@@: words c.calloc(7U, sizeof(char@))\n    char@: parts_words 0\n    size_t: parts_count 0U\n    int: parts_bad 0\n",
        "the suite: the locals")
    s = once(
        s,
        "        if: dj_property(json, count, row, \"nodes\", @ first, @ after) = 1\n"
        "            words[word_count] := \"nodes\"\n"
        "            word_count := word_count + 1\n"
        "        ok := (cast: (int) (run_self(graph, words, word_count, dir, stdout_path, stderr_path, 15000U, detail) = 0))\n",
        "        if: dj_property(json, count, row, \"nodes\", @ first, @ after) = 1\n"
        "            words[word_count] := \"nodes\"\n"
        "            word_count := word_count + 1\n"
        "        # The reading of the file in parts (`p0 FILE parts HOW`, lm_graph_p0_parts_file of the Graph tool): the same\n"
        "        # file read whole and cut by cut through the real parser, compared inside the tool whatever the status of\n"
        "        # the input; the print is that of the reading in parts.\n"
        "        if: dj_property(json, count, row, \"parts\", @ first, @ after) = 1\n"
        "            if: dc_string(json, count, row, \"parts\", @ parts_words, @ parts_count) != 0\n"
        "                parts_bad := 1\n"
        "            else:\n"
        "                words[word_count] := \"parts\"\n"
        "                words[(word_count + 1)] := parts_words\n"
        "                word_count := word_count + 2\n"
        "            ---\n"
        "        ok := (cast: (int) (run_self(graph, words, word_count, dir, stdout_path, stderr_path, 15000U, detail) = 0))\n"
        "        if: parts_bad != 0\n"
        "            ok := 0\n",
        "the suite: the words of a case")
    s = once(
        s,
        "    c.free(diagnostic)\n    c.free(words)\n",
        "    c.free(diagnostic)\n    c.free(words)\n    c.free(parts_words)\n",
        "the suite: the freeing")
    write(path, s)
    print("suite.lm2: written")


def main():
    if len(sys.argv) != 3:
        raise SystemExit("a2_make.py REPO PARTS")
    repo, parts = sys.argv[1], sys.argv[2]
    make_parser(repo, parts)
    make_own(repo, parts)
    make_build(repo)
    make_tool(repo, parts)
    make_suite(repo)


if __name__ == "__main__":
    main()

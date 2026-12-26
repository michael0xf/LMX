#!/usr/bin/env python3
"""The block `L2:` in the code of a method, over kernel 220 (commit 700447ced0). mac-haiku, 26 December 2026, for mac-opus.

Usage: python3 apply_l2_220.py KERNEL_FOLDER     (the kernel/ folder of a COPY that holds builder.lm2; never the repository)

The `L2:` block runs in place, in the same activation, as the body of `else`: `return` returns from the method, `throw` throws from it,
the names of the method are visible, and what the block declares lives in the block. `L2:` is no method and no group. The translator writes
the block as the L1 text `if: 1` with its lines one level deeper (as `for`, `catch` and a post write an unconditional body); the interpreter
runs it through the same walk as an `else` body and sets taken := -1, so an `else:` after it is refused. `L1:` and `L3:` in code are not touched.
An explicit root `L2:` among the root fields writes nothing in the translator: its `include:` lines are the header's, found under it;
any other content there is refused with words.

Each place is found by its exact text, the number of times stated; the script refuses a copy where a place is missing or doubled,
and refuses a second run. The order of application: nested-rows, field-call, then this script (or this script alone). The list of
method candidates of holds_method (builder.lm2, `... post test os import`) gets the word L2 here only when field-call has not
added the words L1 L2 L3 to it, so the edit lays with and without field-call.

Places:
  builder.lm2          the cell word word_l2 (after word_other), the statement word of the name L2 (arena_word_to_int),
                       holds_method: a method whose body holds an L2 block with a `return:` holds a return (the helper section
                       arena_l2_block_returns_to_int), the candidate list (guarded)
  unit.lm2             the method test: L2 is no method (exclusion, twice) and a body holds an L2 block (statement list)
  unit_declarations    is_method and is_prototype_line: an L2 block is a statement of a body
  walk.lm2             the writer of an L2 block (`if: 1`), the else after an L2 block refused, the root L2 block (includes only),
                       heads_statement names L2
  l1_headers.lm2       under: the header search descends into a root L2 block, the way it descends into a modifier
  interpreter.lm2      the statement loop: an L2 block runs through walked as an else body does, and sets taken := -1
"""
import sys
from pathlib import Path

KERNEL = Path(sys.argv[1]) if len(sys.argv) > 1 else None
if KERNEL is None or not (KERNEL / "builder.lm2").exists():
    sys.exit("usage: apply_l2_220.py KERNEL_FOLDER (the kernel/ folder of a copy, the one that holds builder.lm2)")

MARK = "word_l2 :int 10"
FIELD_CALL_WORDS = 'post test os import L1 L2 L3")'
PLAIN_WORDS = 'post test os import")'


def edit(name, pairs):
    path = KERNEL / name
    text = path.read_text(encoding="utf-8")
    for old, new, times in pairs:
        found = text.count(old)
        if found != times:
            sys.exit(f"{name}: the place is found {found} times, expected {times}: {old[:110]!r}")
        text = text.replace(old, new)
    path.write_text(text, encoding="utf-8", newline="\n")
    print(f"{name}: {len(pairs)} edit(s)")


if MARK in (KERNEL / "builder.lm2").read_text(encoding="utf-8"):
    sys.exit("already applied: word_l2 is in builder.lm2")

builder_text = (KERNEL / "builder.lm2").read_text(encoding="utf-8")
builder_pairs = [
    # 1. the cell word of the block
    ("            word_other :int 9\n",
     "            word_other :int 9\n"
     "            word_l2 :int 10\n", 1),
    # 2. the statement word of the name L2
    ("                    return: Builder\\cells\\word_other\n"
     "                return: 0\n",
     "                    return: Builder\\cells\\word_other\n"
     "                if: Printer\\arena_name_word\\equals(arena name \"L2\") != 0\n"
     "                    return: Builder\\cells\\word_l2\n"
     "                return: 0\n", 1),
    # 3. holds_method: a method whose body holds an L2 block with a return of its own holds a return
    ("                                    return: 1\n"
     "                                i := i + 1U\n",
     "                                    return: 1\n"
     "                                if: Builder\\arena_l2_block_returns_to_int\\holds(arena inner + i) != 0\n"
     "                                    return: 1\n"
     "                                i := i + 1U\n", 1),
    # 4. the helper of that block, a section of its own with its own parameters
    ("        ---\n"
     "        arena_level_name_to_ref_lmx:\n",
     "        ---\n"
     "        arena_l2_block_returns_to_int:\n"
     "            arena :@KernelArena\n"
     "            cell :@@\n"
     "            return: int\n"
     "            # 1 where the cell of a method's body is an L2 block (`L2:`, code that runs in place in its method) holding a `return:` of its own\n"
     "            holds:\n"
     "                if: Printer\\arena_place\\field(arena cell) != Printer\\field\\frame\n"
     "                    return: 0\n"
     "                if: Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena cell) \"L2\") = 0\n"
     "                    return: 0\n"
     "                holder :@KernelLmx (cast: (@KernelLmx) cell[0])\n"
     "                inner :@@ (cast: (@@) holder\\storage)\n"
     "                i :size_t 0U\n"
     "                while: i < length(holder)\n"
     "                    if: Printer\\arena_place\\field(arena inner + i) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena inner + i) \"return\") != 0\n"
     "                        return: 1\n"
     "                    i := i + 1U\n"
     "                return: 0\n"
     "        ---\n"
     "        arena_level_name_to_ref_lmx:\n", 1),
]
# 5. the candidates of holds_method: L2 is no candidate; field-call already adds L1 L2 L3 to this list, so the edit is skipped then
if FIELD_CALL_WORDS in builder_text:
    print("builder.lm2: the candidate list already holds L2 (field-call applied): no edit")
else:
    builder_pairs.append((PLAIN_WORDS, 'post test os import L2")', 1))
edit("builder.lm2", builder_pairs)

edit("unit.lm2", [
    # the method test: an L2 block is no method (two identical places, both the method test and its helper)
    ("among(name \"if else while until break continue os default throws throw catch\")",
     "among(name \"if else while until break continue os default throws throw catch L2\")", 2),
    # a body that holds an L2 block holds statements
    ("\"if else while until return break continue os := throws throw catch\")",
     "\"if else while until return break continue os := throws throw catch L2\")", 1),
    # the include lines of the file: the lines of a root L2 block are the file's own, as those of the root (the walk writes no line of the block)
    ("                            line_at := line_at + 1U\n"
     "                    # an include: written inside a module, on its own level",
     "                            # the includes of a root `L2:` block (explicit, among the root fields) are written above, as the root's own\n"
     "                            if: outcome = 0 && Printer\\arena_place\\field(arena lines_of + line_at) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena lines_of + line_at) \"L2\") != 0\n"
     "                                block_cell :@KernelLmx (cast: (@KernelLmx) (lines_of + line_at)@)\n"
     "                                block_lines :@@ (cast: (@@) block_cell\\storage)\n"
     "                                block_at :size_t 0U\n"
     "                                while: block_at < length(block_cell) && outcome = 0\n"
     "                                    if: Printer\\arena_place\\field(arena block_lines + block_at) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena block_lines + block_at) \"include\") != 0\n"
     "                                        block_given :@KernelLmx (cast: (@KernelLmx) (block_lines + block_at)@)\n"
     "                                        if: length(block_given) != 0U\n"
     "                                            block_spelled :@KernelLmx WalkText\\arena_slot_to_lmx\\item(arena (cast: (@@) block_given\\storage))\n"
     "                                            if: block_spelled != 0\n"
     "                                                block_bytes :@char (cast: (@char) block_spelled\\storage)\n"
     "                                                block_angle :size_t 0U\n"
     "                                                while: block_angle < length(block_spelled) && block_bytes[block_angle] != '<'\n"
     "                                                    block_angle := block_angle + 1U\n"
     "                                                block_written :@char 0\n"
     "                                                block_written_count :size_t 0U\n"
     "                                                if: block_angle = length(block_spelled) && Builder\\arena_include_to_ref_lmx\\file(arena block_given @block_written @block_written_count) = 0\n"
     "                                                    outcome := 1\n"
     "                                                    Unit\\arena_refused_word_node_to_int\\note(arena @(state\\unwritten) \"an include of a file is not written yet\" block_given)\n"
     "                                    block_at := block_at + 1U\n"
     "                            line_at := line_at + 1U\n"
     "                    # an include: written inside a module, on its own level", 1),
])

edit("unit_declarations.lm2", [
    # is_prototype_line: the same statement words as is_method
    ("among(name \"if else while break continue throws throw catch\")",
     "among(name \"if else while break continue throws throw catch L2\")", 1),
    # is_method: a body holds statements; an L2 block is one of them
    ("among(name \"return if else while break continue throws throw catch\")",
     "among(name \"return if else while break continue throws throw catch L2\")", 1),
    # the include lines of the root: a root `L2:` block is code, so its `include: "<math.h>"` is a call-like cell, spelled as
    # `include("<math.h>")`; its line is the quoted literal between the angle brackets, written as the root's own include line
    ("                        return: 1\n"
     "                return: 0\n"
     "        ---\n"
     "        text_above_out_to_int:\n",
     "                        return: 1\n"
     "                # the include lines of a root `L2:` block (explicit, among the root fields) are the file's own, as those of the root\n"
     "                b_items :@@ (cast: (@@) holder\\storage)\n"
     "                b_at :size_t 0U\n"
     "                while: b_at < length(holder)\n"
     "                    b_cell :@@ (b_items + b_at)\n"
     "                    b_at := b_at + 1U\n"
     "                    if: Records\\value\\type_of((cast: (@byte) b_cell@)) != Types\\arena_to_ref_lmx\\structure(arena)\n"
     "                        continue\n"
     "                    if: Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena b_cell) \"L2\") = 0\n"
     "                        continue\n"
     "                    b_block :@KernelLmx (cast: (@KernelLmx) b_cell@)\n"
     "                    c_items :@@ (cast: (@@) b_block\\storage)\n"
     "                    c_at :size_t 0U\n"
     "                    while: c_at < length(b_block)\n"
     "                        c_cell :@@ (c_items + c_at)\n"
     "                        c_at := c_at + 1U\n"
     "                        if: Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena c_cell) \"include\") = 0\n"
     "                            continue\n"
     "                        c_whole :@KernelLmx WalkText\\arena_slot_to_lmx\\item(arena c_cell)\n"
     "                        if: c_whole = 0\n"
     "                            return: 2\n"
     "                        c_bytes :@char (cast: (@char) c_whole\\storage)\n"
     "                        c_n :size_t length(c_whole)\n"
     "                        c_lt :size_t 0U\n"
     "                        while: c_lt < c_n && c_bytes[c_lt] != '<'\n"
     "                            c_lt := c_lt + 1U\n"
     "                        c_gt :size_t c_lt\n"
     "                        while: c_gt < c_n && c_bytes[c_gt] != '>'\n"
     "                            c_gt := c_gt + 1U\n"
     "                        if: c_lt >= c_n || c_gt >= c_n\n"
     "                            return: 2\n"
     "                        c_open :size_t c_lt\n"
     "                        while: c_open > 0U && c_bytes[c_open] != '\"'\n"
     "                            c_open := c_open - 1U\n"
     "                        c_close :size_t c_gt\n"
     "                        while: c_close < c_n && c_bytes[c_close] != '\"'\n"
     "                            c_close := c_close + 1U\n"
     "                        if: c_bytes[c_open] != '\"' || c_close >= c_n\n"
     "                            return: 2\n"
     "                        if: LowerOut\\text_word_bytes_count_to_int\\once(out \"include: \" c_bytes + c_open c_close - c_open + 1U) != 0\n"
     "                            return: 1\n"
     "                return: 0\n"
     "        ---\n"
     "        text_above_out_to_int:\n", 1),
])

edit("walk.lm2", [
    # the root L2 block: writes nothing here, its include lines are the header's; any other content is refused, not dropped
    ("                    if: Walk\\state_holder_name_body_to_int\\declares(state state\\method name body) != 0\n"
     "                        return: 0\n",
     "                    # a root `L2:` block (explicit, among the root fields) writes nothing here: its `include:` lines are the header's\n"
     "                    # (L1Headers\\under descends into it); any other content is refused with words, not dropped\n"
     "                    if: said = Builder\\cells\\word_l2\n"
     "                        l2_at :size_t 0U\n"
     "                        while: l2_at < length(body)\n"
     "                            if: Printer\\arena_place\\field(arena inner + l2_at) != Printer\\field\\frame || Names\\arena_slot\\lookup(arena inner + l2_at) = 0 || Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena inner + l2_at) \"include\") = 0\n"
     "                                return: Walk\\state_rule_to_int\\refuse(state \"a root L2: block holds only include: lines yet\")\n"
     "                            l2_at := l2_at + 1U\n"
     "                        return: 0\n"
     "                    if: Walk\\state_holder_name_body_to_int\\declares(state state\\method name body) != 0\n"
     "                        return: 0\n", 1),
    # an else: right after an L2 block has no if: before it: refused with words, as the interpreter refuses it
    ("                    state\\index := at\n"
     "                    if: root_code != 0 && at + 1U = length(body)",
     "                    state\\index := at\n"
     "                    if: at > 0U && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena inner + at) \"else\") != 0 && Printer\\arena_place\\field(arena inner + at - 1U) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena inner + at - 1U) \"L2\") != 0\n"
     "                        return: Walk\\state_rule_to_int\\refuse(state \"an else: with no if: before it is not written yet\")\n"
     "                    if: root_code != 0 && at + 1U = length(body)", 1),
    # the writer of the block: `if: 1` and its lines one level deeper, the same walk as the body of else
    ("                if: said = Builder\\cells\\word_else\n",
     "                if: said = Builder\\cells\\word_l2\n"
     "                    LowerOut\\text_count_to_int\\spaces(text indent)\n"
     "                    if: LowerOut\\text_word_to_int\\add(text \"if: 1\\n\") != 0\n"
     "                        return: 2\n"
     "                    return: Walk\\state_slot_indent_text_to_int\\cells(state slot indent + 4U text)\n"
     "                if: said = Builder\\cells\\word_else\n", 1),
    # an L2: block is no block that until may take: the until after it is refused (both roads use state_closed_to_int\block)
    ("among(head \"if else while for until return break continue := throw catch\")",
     "among(head \"if else while for until return break continue := throw catch L2\")", 1),
    # an L2: block in a registry (layout, tls, prototype) is no record of it: refused with words, not dropped
    ("                    if: Walk\\lmx_text_to_int\\among(word \"layout tls prototype\") != 0 && UnitDeclarations\\arena_holder_to_int\\holds_methods(arena body) = 0\n",
     "                    if: Walk\\lmx_text_to_int\\among(word \"layout tls prototype\") != 0\n"
     "                        registry_at :size_t 0U\n"
     "                        while: registry_at < length(body)\n"
     "                            if: Printer\\arena_place\\field(arena inner + registry_at) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena inner + registry_at) \"L2\") != 0\n"
     "                                return: Walk\\state_rule_to_int\\refuse(state \"an L2: block in a registry (layout, tls, prototype) is not written yet\")\n"
     "                            registry_at := registry_at + 1U\n"
     "                    if: Walk\\lmx_text_to_int\\among(word \"layout tls prototype\") != 0 && UnitDeclarations\\arena_holder_to_int\\holds_methods(arena body) = 0\n", 1),
    # heads_statement: L2 is a statement word, not a name that declares
    ("\"if else while break continue until for each return throws throw catch post cast sizeof\")",
     "\"if else while break continue until for each return throws throw catch post cast sizeof L2\")", 1),
])

edit("l1_headers.lm2", [
    # the header search descends into a root L2 block, the way it descends into a modifier
    ("&& Modifiers\\arena_name_to_int\\modifier(arena name) != 0\n",
     "&& (Modifiers\\arena_name_to_int\\modifier(arena name) != 0 || Printer\\arena_name_word\\equals(arena name \"L2\") != 0)\n", 1),
])

edit("interpreter.lm2", [
    # the statement loop: the block runs as an else body does, without a condition; the else after it finds taken < 0
    ("                    else:\n"
     "                        flow := Interpreter\\state_slot_to_int\\statement(state cells + at)\n"
     "                        taken := -1\n"
     "                        if: what = Builder\\cells\\word_if\n"
     "                            taken := state\\taken\n",
     "                    else:\n"
     "                        if: what = Builder\\cells\\word_l2\n"
     "                            flow := Interpreter\\state_structure_to_int\\walked(state (cast: (@KernelLmx) cells[at]))\n"
     "                            taken := -1\n"
     "                        else:\n"
     "                            flow := Interpreter\\state_slot_to_int\\statement(state cells + at)\n"
     "                            taken := -1\n"
     "                            if: what = Builder\\cells\\word_if\n"
     "                                taken := state\\taken\n", 1),
])
print("done: the L2 block is applied to", KERNEL)

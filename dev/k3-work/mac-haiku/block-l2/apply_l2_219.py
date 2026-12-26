#!/usr/bin/env python3
"""The block `L2:` in the code of a method (mac-haiku, 26 December 2026, for mac-opus; base kernel 219, commit 7c4fa9e4ae).

Usage: python3 apply_l2.py KERNEL_FOLDER        (the folder with kernel/ of kernel-3, a copy; not the repository)

The `L2:` block runs in place, in the same activation, as the body of `else`: `return` returns from the method, `throw` throws from it,
the names of the method are visible, and what the block declares lives in the block. `L2:` is no method and no group. The block is written
in the text of the translator as `if: 1` (the form `for`, `catch` and a post already write for an unconditional body) and run by the
interpreter through the same walk as an `else` body, without a condition. `L1:` and `L3:` in code are not touched.

Five places, each by its exact text, each found exactly once; the script refuses to run on a copy where a place is missing or doubled,
and refuses a second run:
  builder.lm2         the cell word of `L2` (cells: word_L2 after word_other), the statement word of the name L2 (arena_word_to_int),
                      holds_method: a method whose body holds an L2 block with a `return:` holds a return; the helper of that block
  unit_declarations   is_method: a body with an L2 block is a body (the word L2 joins the statement words, not L1 and L3)
  walk.lm2            the writer of an L2 block: `if: 1` and its lines one level deeper, before the writer of `else`
  interpreter.lm2     the statement loop: an L2 block runs through `walked` as an else body does, and sets taken := -1

The word list of holds_method in builder.lm2 (`... post test os import`), which field-call changes to `... import L1 L2 L3`, is not
touched here: the edit lays with it and without it.
"""
import sys
from pathlib import Path

KERNEL = Path(sys.argv[1]) if len(sys.argv) > 1 else None
if KERNEL is None or not (KERNEL / "builder.lm2").exists():
    sys.exit("usage: apply_l2.py KERNEL_FOLDER (the folder that holds builder.lm2)")

MARK = "word_L2 :int 10"


def edit(name, pairs):
    path = KERNEL / name
    text = path.read_text(encoding="utf-8")
    for old, new in pairs:
        found = text.count(old)
        if found != 1:
            sys.exit(f"{name}: the place is found {found} times, expected once: {old[:110]!r}")
        text = text.replace(old, new, 1)
    path.write_text(text, encoding="utf-8", newline="\n")
    print(f"{name}: {len(pairs)} edit(s)")


if MARK in (KERNEL / "builder.lm2").read_text(encoding="utf-8"):
    sys.exit("already applied: word_L2 is in builder.lm2")

edit("builder.lm2", [
    # 1. the cell word of the block
    ("            word_other :int 9\n",
     "            word_other :int 9\n"
     "            word_L2 :int 10\n"),
    # 2. the statement word of the name L2
    ("                    return: Builder\\cells\\word_other\n"
     "                return: 0\n",
     "                    return: Builder\\cells\\word_other\n"
     "                if: Printer\\arena_name_word\\equals(arena name \"L2\") != 0\n"
     "                    return: Builder\\cells\\word_L2\n"
     "                return: 0\n"),
    # 3. holds_method: a method whose body holds an L2 block with a return of its own holds a return
    ("                                    return: 1\n"
     "                                i := i + 1U\n",
     "                                    return: 1\n"
     "                                if: Builder\\arena_l2_block_returns_to_int\\holds(arena inner + i) != 0\n"
     "                                    return: 1\n"
     "                                i := i + 1U\n"),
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
     "        arena_level_name_to_ref_lmx:\n"),
])

edit("unit_declarations.lm2", [
    # is_method: a body holds statements; an L2 block is one of them
    ("among(name \"return if else while break continue throws throw catch\")",
     "among(name \"return if else while break continue throws throw catch L2\")"),
])

edit("walk.lm2", [
    # the writer of the block: `if: 1` and its lines one level deeper, the same walk as the body of else
    ("                if: said = Builder\\cells\\word_else\n",
     "                if: said = Builder\\cells\\word_L2\n"
     "                    LowerOut\\text_count_to_int\\spaces(text indent)\n"
     "                    if: LowerOut\\text_word_to_int\\add(text \"if: 1\\n\") != 0\n"
     "                        return: 2\n"
     "                    return: Walk\\state_slot_indent_text_to_int\\cells(state slot indent + 4U text)\n"
     "                if: said = Builder\\cells\\word_else\n"),
])

edit("interpreter.lm2", [
    # the statement loop: the block runs as an else body does, without a condition; the else after it finds taken < 0
    ("                    else:\n"
     "                        flow := Interpreter\\state_slot_to_int\\statement(state cells + at)\n"
     "                        taken := -1\n"
     "                        if: what = Builder\\cells\\word_if\n"
     "                            taken := state\\taken\n",
     "                    else:\n"
     "                        if: what = Builder\\cells\\word_L2\n"
     "                            flow := Interpreter\\state_structure_to_int\\walked(state (cast: (@KernelLmx) cells[at]))\n"
     "                            taken := -1\n"
     "                        else:\n"
     "                            flow := Interpreter\\state_slot_to_int\\statement(state cells + at)\n"
     "                            taken := -1\n"
     "                            if: what = Builder\\cells\\word_if\n"
     "                                taken := state\\taken\n"),
])
print("done: the L2 block is applied to", KERNEL)

#!/usr/bin/env python3
"""Form 1 of the 14-program list (opus, 26 December 2026): an assignment inside an actual expression, `(x := n)`.

Kernel 222 (80b4601155). Refused today at the operated branch of the value path (interpreter.lm2:4944), where `:=` has no
operator code. The statement's own assignment (block `assigned`) already writes a place once and checks it; it is reused.

What is added, in five anchored edits (each anchor must match exactly once):
  1. layout.lm2, InterpreterState: a field `wanted`, 1 while the value path asks an assignment for the value it writes.
  2. interpreter.lm2, the statement call `return: assigned()`: `wanted` is cleared before it (the only other caller).
  3. `assigned`: reads `wanted` into `want` on entry and clears it, so the source's own assignments cannot see the request.
  4. `assigned`, the scalar store: after `stored`, when `want` is set, the record just written is loaded into state\\answer
     (the record is a local taken before the source ran, so a nested assignment in the source cannot change it), and
     `wanted` becomes 2.
  5. the value path, before the refusal: asks `assigned` for the value, clears `wanted`, and returns the value (`answer`).
     A place that is not a scalar leaves `wanted` at 1: that form is refused with its own words, not written wrongly.

Rule: LMX_semantics.en.md:1215 (an embedded assignment writes its place and contributes its value).

Usage (from the repository root):  python3 -B dev/k3-work/mac-haiku/interp-forms/apply_form1.py KERNEL_KERNEL_DIR
KERNEL_KERNEL_DIR is the kernel/ folder of a scratch copy (never the shared tree).
"""
import pathlib
import sys

kernel = pathlib.Path(sys.argv[1])
layout_path = kernel / "layout.lm2"
interp_path = kernel / "interpreter.lm2"
layout = layout_path.read_text(encoding="utf-8")
interp = interp_path.read_text(encoding="utf-8")


def once(text, anchor, label):
    found = text.count(anchor)
    if found != 1:
        sys.exit(f"{label}: anchor found {found} times; expected 1")


def replace_once(text, anchor, new, label):
    once(text, anchor, label)
    return text.replace(anchor, new)


# 1. the state field (layout.lm2)
A1 = "            aimed_at :@@\n"
N1 = (A1 +
      "            # 1 while the value path of an assignment inside an expression asks for the value it writes; the assignment clears it on entry and sets 2 when it has stored and loaded that value\n"
      "            wanted :int\n")
layout = replace_once(layout, A1, N1, "layout aimed_at")

# 2. the statement call clears the request (interpreter.lm2)
A2 = "                        return: assigned()\n"
N2 = ("                        state\\wanted := 0\n"
      "                        return: assigned()\n")
interp = replace_once(interp, A2, N2, "statement call of assigned")

# 3. assigned reads and clears the request on entry
A3 = ("            assigned:\n"
      "                arena :@KernelArena state\\arena\n"
      "                holder :@KernelLmx (cast: (@KernelLmx) slot@)\n"
      "                word :@KernelLmx Names\\arena_slot\\lookup(arena slot)\n"
      "                cells :@@ (cast: (@@) holder\\storage)\n")
N3 = (A3 +
      "                # the request of the value path (state\\wanted), read and cleared before the source can run its own assignments\n"
      "                want :int state\\wanted\n"
      "                state\\wanted := 0\n")
interp = replace_once(interp, A3, N3, "assigned entry")

# 4. the scalar store loads the record it wrote, when asked
A4 = ("                if: named != 0\n"
      "                    Interpreter\\state_from_found_to_int\\written(state state\\frame named)\n"
      "                return: Interpreter\\state_type_record_value_to_int\\stored(state of_record record state\\answer)\n")
N4 = ("                if: named != 0\n"
      "                    Interpreter\\state_from_found_to_int\\written(state state\\frame named)\n"
      "                stored_now :int Interpreter\\state_type_record_value_to_int\\stored(state of_record record state\\answer)\n"
      "                if: stored_now != Interpreter\\flows\\next || want = 0\n"
      "                    return: stored_now\n"
      "                state\\wanted := 2\n"
      "                return: Interpreter\\state_type_record_value_to_int\\loaded(state of_record record state\\answer)\n")
interp = replace_once(interp, A4, N4, "scalar store")

# 5. the value path: an embedded assignment gives the value written (before the refusal of an operation with no code)
A5 = ("                code :int Static\\arena_name_to_int\\operator(arena name)\n"
      "                if: code = Static\\operators\\none || length(holder) > 2U\n")
N5 = ("                # an assignment inside an actual expression (LMX_semantics :1215): the statement's own assignment runs once and\n"
      "                # gives the value it wrote; a place that is not a scalar is refused with its own words\n"
      "                if: Printer\\arena_name_word\\equals(arena name \":=\") != 0 && length(holder) = 2U\n"
      "                    state\\wanted := 1\n"
      "                    flow :int assigned()\n"
      "                    asked :int state\\wanted\n"
      "                    state\\wanted := 0\n"
      "                    if: flow != Interpreter\\flows\\next\n"
      "                        return: flow\n"
      "                    if: asked != 2\n"
      "                        return: Interpreter\\state_rule_to_int\\refuse(state \"an assignment of this kind inside an expression is not interpreted yet\")\n"
      "                    return: Interpreter\\flows\\next\n"
      + A5)
interp = replace_once(interp, A5, N5, "value path")

layout_path.write_text(layout, encoding="utf-8")
interp_path.write_text(interp, encoding="utf-8")
print("applied form 1 (5 edits) to", kernel)

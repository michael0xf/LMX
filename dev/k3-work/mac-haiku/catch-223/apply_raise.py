#!/usr/bin/env python3
"""Item 7 only, on kernel 223 (b194e2387): the lines 17-82 of interp-forms/apply_catch_items.py, unchanged, which raise the implicit
failure `interpreter` (LMX_semantics :1849, :1852). Item 6 (the group places) is not here; walk.lm2 is not written.
Usage (from the repository root): python3 -B dev/k3-work/mac-haiku/catch-223/apply_raise.py KERNEL_DIR  (the kernel/ folder of a scratch copy)
"""
import pathlib
import sys

kernel = pathlib.Path(sys.argv[1])
layout_path = kernel / "layout.lm2"
interp_path = kernel / "interpreter.lm2"
walk_path = kernel / "walk.lm2"
layout = layout_path.read_text(encoding="utf-8")
interp = interp_path.read_text(encoding="utf-8")
walk = walk_path.read_text(encoding="utf-8")


def expect(text, anchor, count, label):
    found = text.count(anchor)
    if found != count:
        sys.exit(f"{label}: anchor found {found} times; expected {count}")


# ---- the state field (layout.lm2): the words of the rule that raised the implicit failure
expect(layout, "            thrown :@KernelLmx\n", 1, "thrown field")
layout = layout.replace(
    "            thrown :@KernelLmx\n",
    "            thrown :@KernelLmx\n"
    "            # the words of the rule that raised the implicit failure `interpreter`, 0 where none did: a failure that no catch takes ends with them (LMX_semantics :1852)\n"
    "            failure_rule :@char\n")

# ---- the one place that raises it: state_failure_to_int\raised takes the rule's words
expect(interp, "        state_failure_to_int:\n            state :@InterpreterState\n            return: int\n", 1, "raiser signature")
interp = interp.replace(
    "        state_failure_to_int:\n            state :@InterpreterState\n            return: int\n",
    "        state_failure_to_int:\n            state :@InterpreterState\n            rule :@char\n            return: int\n")
expect(interp, "                state\\thrown := named\n                return: Interpreter\\flows\\thrown\n", 1, "raiser body")
interp = interp.replace(
    "                state\\thrown := named\n                return: Interpreter\\flows\\thrown\n",
    "                state\\thrown := named\n                state\\failure_rule := rule\n                return: Interpreter\\flows\\thrown\n")

# the existing calls (the index and length failures) keep their own words: none
OLD_CALL = "Interpreter\\state_failure_to_int\\raised(state)"
expect(interp, OLD_CALL, 7, "existing raised calls")
interp = interp.replace(OLD_CALL, "Interpreter\\state_failure_to_int\\raised(state (cast: (@char) 0))")

# the twenty null refusals of the path walks become the raise, with their words
NULL_OLD = 'Interpreter\\state_rule_to_int\\refuse(state "a dereference of a null pointer")'
expect(interp, NULL_OLD, 20, "null dereference refusals")
interp = interp.replace(NULL_OLD, 'Interpreter\\state_failure_to_int\\raised(state "a dereference of a null pointer")')

# an integer division or remainder by the integer zero: the raise (before the refusal without a value)
DIV_OLD = ("                        if: kept = 0\n"
           "                            return: Interpreter\\state_rule_to_int\\refuse(state \"an operation with no value\")\n")
DIV_NEW = ("                        # an integer division or remainder by the integer zero is an operation error in a correct graph: the implicit failure `interpreter` (LMX_semantics :1852)\n"
           "                        if: (Static\\arena_name_to_int\\operator(arena sign\\name) = Static\\operators\\divide || Static\\arena_name_to_int\\operator(arena sign\\name) = Static\\operators\\remainder) && right != 0 && right\\floating = 0 && right\\magnitude = 0ULL\n"
           "                            return: Interpreter\\state_failure_to_int\\raised(state \"an operation with no value\")\n"
           + DIV_OLD)
expect(interp, DIV_OLD, 1, "division refusal")
interp = interp.replace(DIV_OLD, DIV_NEW)

# the root: a failure that no catch takes ends the started method with the words of its rule (the implicit failure only)
ROOT_OLD = ('                            flow := Interpreter\\state_rule_to_int\\refuse(state "a failure that no caller handles left the method that was started")\n')
ROOT_NEW = ("                            # the implicit failure keeps the words of the rule that raised it, as a run without a catch had them (LMX_semantics :1852)\n"
            "                            named_failure :@KernelLmx Names\\arena_bytes_count\\intern(state\\arena \"interpreter\" 11U)\n"
            "                            if: state\\thrown = named_failure && state\\failure_rule != 0\n"
            "                                flow := Interpreter\\state_rule_to_int\\refuse(state state\\failure_rule)\n"
            "                            else:\n"
            "                                flow := Interpreter\\state_rule_to_int\\refuse(state \"a failure that no caller handles left the method that was started\")\n")
expect(interp, ROOT_OLD, 1, "root refusal")
interp = interp.replace(ROOT_OLD, ROOT_NEW)
layout_path.write_text(layout, encoding="utf-8")
interp_path.write_text(interp, encoding="utf-8")
print("item 7 applied to", kernel)

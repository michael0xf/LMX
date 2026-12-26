#!/usr/bin/env python3
"""Item 7 v5 (v4 without the count: every null-dereference refusal is replaced, and none may be left), mac-haiku 26 December 2026.
Item 7 only, on kernel 223 (b194e2387): the lines 17-82 of interp-forms/apply_catch_items.py, unchanged, which raise the implicit
failure `interpreter` (LMX_semantics :1849, :1852). Item 6 (the group places) is not here; walk.lm2 is not written.
Usage (from the repository root): python3 -B dev/k3-work/mac-haiku/catch-223/apply_raise.py KERNEL_DIR  (the kernel/ folder of a scratch copy)
"""
import pathlib
import sys

kernel = pathlib.Path(sys.argv[1])
# the number of null-dereference refusals of the kernel: 20 on base 223, 21 on the join 224 (one new, in the merge of sources)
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
# no count: every refusal of this text is the same failure (LMX_semantics :1849); none may be left, whatever the join adds (mac-opus)
null_found = interp.count(NULL_OLD)
if null_found < 1:
    sys.exit("null dereference refusals: none found")
interp = interp.replace(NULL_OLD, 'Interpreter\\state_failure_to_int\\raised(state "a dereference of a null pointer")')
if interp.count(NULL_OLD) != 0:
    sys.exit("null dereference refusals left after the replacement")
print("null dereference refusals raised:", null_found)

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
# ---- v3 (mac-opus, 26 December 2026): at the end of run, an implicit failure (LMX_semantics :1849, :1852) that nobody caught is the
# refusal it was, with its own words (state\failure_rule). No name goes back into the result (the letter would take it for a declared
# failure and stop the Thread); no payload block (an operation's failure carries no payload). A declared failure keeps the old branch.
THROWN_OLD = (
    "                        if: flow = Interpreter\\flows\\thrown\n"
    "                            # the name of the failure goes back in the result, for the build to say it\n"
    "                            if: state\\thrown != 0\n"
    "                                failure := (cast: (@char) Memory\\count_size\\allocate(length(state\\thrown) + 1U, 1U))\n"
    "                                if: failure != 0\n"
    "                                    Memory\\destination_source_count\\copy(failure state\\thrown\\storage length(state\\thrown))\n"
    "                            flow := Interpreter\\state_rule_to_int\\refuse(state \"a failure that no caller handles left the method that was started\")\n"
    "                            if: payload != 0 && flow = Interpreter\\flows\\refused\n"
    "                                payload@ := Interpreter\\state_to_ref_lmx\\carried(state)\n"
    "                                flow := Interpreter\\flows\\uncaught\n"
    "                                if: payload@ = 0\n"
    "                                    flow := Interpreter\\flows\\memory\n"
    "                                ---\n")
THROWN_NEW = (
    "                        if: flow = Interpreter\\flows\\thrown\n"
    "                            # an implicit failure that nobody caught is the refusal it was, with its own words (LMX_semantics :1849, :1852): no name goes back\n"
    "                            # into the result, so the letter that made the call takes it as the refusal of its call, not as a declared failure (mac-opus)\n"
    "                            was_implicit :int 0\n"
    "                            implicit_name :@KernelLmx Names\\arena_bytes_count\\intern(state\\arena \"interpreter\" 11U)\n"
    "                            if: state\\thrown != 0 && state\\failure_rule != 0 && state\\thrown = implicit_name\n"
    "                                was_implicit := 1\n"
    "                            if: was_implicit != 0\n"
    "                                flow := Interpreter\\state_rule_to_int\\refuse(state state\\failure_rule)\n"
    "                            else:\n"
    "                                # the name of the failure goes back in the result, for the build to say it\n"
    "                                if: state\\thrown != 0\n"
    "                                    failure := (cast: (@char) Memory\\count_size\\allocate(length(state\\thrown) + 1U, 1U))\n"
    "                                    if: failure != 0\n"
    "                                        Memory\\destination_source_count\\copy(failure state\\thrown\\storage length(state\\thrown))\n"
    "                                flow := Interpreter\\state_rule_to_int\\refuse(state \"a failure that no caller handles left the method that was started\")\n"
    "                                if: payload != 0 && flow = Interpreter\\flows\\refused\n"
    "                                    payload@ := Interpreter\\state_to_ref_lmx\\carried(state)\n"
    "                                    flow := Interpreter\\flows\\uncaught\n"
    "                                    if: payload@ = 0\n"
    "                                        flow := Interpreter\\flows\\memory\n"
    "                                    ---\n"
    "                            ---\n")
expect(interp, THROWN_OLD, 1, "thrown branch at the end of run")
interp = interp.replace(THROWN_OLD, THROWN_NEW, 1)

layout_path.write_text(layout, encoding="utf-8")
interp_path.write_text(interp, encoding="utf-8")
print("item 7 v3 applied to", kernel)

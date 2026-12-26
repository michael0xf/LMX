#!/usr/bin/env python3
"""Item 7, the one place (mac-haiku, 26 December 2026; opus: 01a and 01c must be caught by catch: interpreter:, words kept without a handler).
On kernel 223 (b194e2387): an operation's refusal becomes the implicit failure `interpreter` where the book has it (LMX_semantics :1849-1852):
the twenty null dereferences and the integer division or remainder by the integer zero. The words of the rule travel with the
failure (state\\failure_rule); an uncaught interpreter failure ends the method with those words. The index failures keep their own
words (none). Nothing else changes. Usage: python3 -B apply_raise.py KERNEL_DIR  (the kernel-3 folder of a scratch copy).
"""
import pathlib
import sys

K = pathlib.Path(sys.argv[1]) / "kernel"
layout_p, interp_p = K / "layout.lm2", K / "interpreter.lm2"
layout, interp = layout_p.read_text(encoding="utf-8"), interp_p.read_text(encoding="utf-8")


def once(text, anchor, label, count=1):
    found = text.count(anchor)
    if found != count:
        sys.exit(f"{label}: found {found}, expected {count}")


once(layout, "            thrown :@KernelLmx\n", "thrown field")
layout = layout.replace("            thrown :@KernelLmx\n",
                        "            thrown :@KernelLmx\n"
                        "            # the words of the rule that raised the implicit failure `interpreter`, 0 where none did (LMX_semantics :1852)\n"
                        "            failure_rule :@char\n", 1)

once(interp, "        state_failure_to_int:\n            state :@InterpreterState\n            return: int\n", "raiser signature")
interp = interp.replace("        state_failure_to_int:\n            state :@InterpreterState\n            return: int\n",
                        "        state_failure_to_int:\n            state :@InterpreterState\n            rule :@char\n            return: int\n", 1)
once(interp, "                state\\thrown := named\n                return: Interpreter\\flows\\thrown\n", "raiser body")
interp = interp.replace("                state\\thrown := named\n                return: Interpreter\\flows\\thrown\n",
                        "                state\\thrown := named\n                state\\failure_rule := rule\n                return: Interpreter\\flows\\thrown\n", 1)

OLD_CALL = "Interpreter\\state_failure_to_int\\raised(state)"
n_calls = interp.count(OLD_CALL)
interp = interp.replace(OLD_CALL, "Interpreter\\state_failure_to_int\\raised(state (cast: (@char) 0))")

NULL_OLD = 'Interpreter\\state_rule_to_int\\refuse(state "a dereference of a null pointer")'
once(interp, NULL_OLD, "null refusals", 20)
interp = interp.replace(NULL_OLD, 'Interpreter\\state_failure_to_int\\raised(state "a dereference of a null pointer")')

DIV_OLD = ("                        if: kept = 0\n"
           "                            return: Interpreter\\state_rule_to_int\\refuse(state \"an operation with no value\")\n")
DIV_NEW = ("                        # an integer division or remainder by the integer zero is an operation error in a correct graph: the implicit failure `interpreter` (LMX_semantics :1852)\n"
           "                        if: (Static\\arena_name_to_int\\operator(arena sign\\name) = Static\\operators\\divide || Static\\arena_name_to_int\\operator(arena sign\\name) = Static\\operators\\remainder) && right != 0 && right\\floating = 0 && right\\magnitude = 0ULL\n"
           "                            return: Interpreter\\state_failure_to_int\\raised(state \"an operation with no value\")\n"
           + DIV_OLD)
once(interp, DIV_OLD, "division refusal")
interp = interp.replace(DIV_OLD, DIV_NEW, 1)

ROOT_OLD = '                            flow := Interpreter\\state_rule_to_int\\refuse(state "a failure that no caller handles left the method that was started")\n'
ROOT_NEW = ("                            # the implicit failure keeps the words of the rule that raised it (LMX_semantics :1852)\n"
            "                            named_failure :@KernelLmx Names\\arena_bytes_count\\intern(state\\arena \"interpreter\" 11U)\n"
            "                            if: state\\thrown = named_failure && state\\failure_rule != 0\n"
            "                                flow := Interpreter\\state_rule_to_int\\refuse(state state\\failure_rule)\n"
            "                            else:\n"
            "                                flow := Interpreter\\state_rule_to_int\\refuse(state \"a failure that no caller handles left the method that was started\")\n")
once(interp, ROOT_OLD, "root refusal")
interp = interp.replace(ROOT_OLD, ROOT_NEW, 1)

layout_p.write_text(layout, encoding="utf-8")
interp_p.write_text(interp, encoding="utf-8")
print(f"applied: 7 old raise calls kept with no words ({n_calls} found), 20 null sites, 1 division site, the root words")

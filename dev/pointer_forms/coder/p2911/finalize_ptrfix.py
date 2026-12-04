"""The candidate file of the regression fix of c7b0f4c32: helper's four hunks applied on the HEAD tree's lmx_graph_run.lm2,
with the comment of the first hunk worded by the author's rule.

    python -I -B dev/pointer_forms/coder/p2911/finalize_ptrfix.py OVERLAY_FILE

coder, 4 December 2026. The code is helper's (CODER-HELPER-POINTER-REGRESSION-20261204-03 and -03A): the preflight gate
skips written declarations, and lmx_graph_select_call again tries every candidate against the written actuals. Only the
three comment lines of the first hunk are replaced here: a declaration is a call of a system receiver, and the
uniqueness of a declaration on one level is a rule about variables, not about Structures (the author, 4 December 2026).
"""
import sys

path = sys.argv[1]
OLD = (
    "                # A written declaration (the s5 record or the computed-head carrier, the same test as the\n"
    "                # block_body dispatch) is never a call: its head is a TYPE word, and preflight_name must\n"
    "                # not answer missing for it (S4/C15: `@int: p @j` answered 3 at the entry graph).\n"
)
NEW = (
    "                # In CODE a record is a call (the author, 4 December 2026): of a user method, whose head is a name\n"
    "                # that must resolve, or of a system receiver. A written declaration (the s5 record or the computed-head\n"
    "                # carrier, the test of the block_body dispatch) is a call of a declaration receiver: its head is a TYPE\n"
    "                # word, and preflight_name must not answer missing for it (`@int: p @j` answered 3 at the entry graph).\n"
)
text = open(path, encoding="utf-8", newline="").read()
if "\r" in text:
    raise SystemExit("FINALIZE-PTRFIX-REFUSED: a CR in the file")
if text.count(OLD) != 1:
    raise SystemExit("FINALIZE-PTRFIX-REFUSED: the comment of the first hunk is found %d times" % text.count(OLD))
open(path, "w", encoding="utf-8", newline="").write(text.replace(OLD, NEW))
print("written: the comment of the first hunk replaced")

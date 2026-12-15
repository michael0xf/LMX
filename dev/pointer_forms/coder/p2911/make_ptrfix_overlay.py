"""The candidate file of the pointer-regression fix: the HEAD tree's lmx_graph_run.lm2 with the code line of helper's
patch and a comment worded by the author's rule.

    python -I -B dev/pointer_forms/coder/p2911/make_ptrfix_overlay.py HEAD_TREE_FILE PATCH OUT_FILE

coder, 4 December 2026. The code change is helper's (CODER-HELPER-POINTER-REGRESSION-20261204-03, the patch file): the
gate of the missing-name check of lmx_graph_preflight_scope also skips a written declaration (the test of the
block_body dispatch). Only the code line of the patch is taken here; helper's comment is replaced by one that states the
author's rule of the same day: in CODE a record is a call -- of a user method, whose head is a name that must resolve,
or of a system receiver; a declaration is a call of a declaration receiver, whose head is a TYPE word. The result is
checked against the patch itself: its one removed line and its one added code line (helper's side copy holds more
changes than the patch and is not used).
"""
import sys

source, patch, out = sys.argv[1], sys.argv[2], sys.argv[3]

GATE_START = "if: entry_graph != 0 && (target != 0 || c.lmx_copy_map_get(@ demanded, (cast: (@) current)) != 0) && c.lmx_graph_declaration_receiver(head) = 0 && "
COMMENT = [
    "                # In CODE a record is a call (the author, 4 December 2026): of a user method, whose head is a name",
    "                # that must resolve, or of a system receiver. A written declaration (the s5 record or the computed-head",
    "                # carrier, the test of the block_body dispatch) is a call of a declaration receiver: its head is a TYPE",
    "                # word, and preflight_name must not answer missing for it (`@int: p @j` answered 3 at the entry graph).",
]

rows = open(patch, encoding="utf-8", newline="").read().replace("\r\n", "\n").split("\n")
removed = [row[1:] for row in rows if row.startswith("-") and not row.startswith("---")]
added = [row[1:] for row in rows if row.startswith("+") and not row.startswith("+++")]
code_added = [row for row in added if not row.lstrip().startswith("#")]
if len(removed) != 1 or len(code_added) != 1 or not removed[0].lstrip().startswith(GATE_START) \
        or not code_added[0].lstrip().startswith(GATE_START):
    raise SystemExit("MAKE-PTRFIX-REFUSED: the patch is not one gate line: removed %d, code added %d" % (len(removed), len(code_added)))
lines = open(source, encoding="utf-8", newline="").read().replace("\r\n", "\n").split("\n")
hits = [i for i, line in enumerate(lines) if line == removed[0]]
if len(hits) != 1:
    raise SystemExit("MAKE-PTRFIX-REFUSED: the gate line of the patch is found %d times in the HEAD file" % len(hits))
at = hits[0]
lines[at] = code_added[0]
lines[at:at] = list(COMMENT)
open(out, "w", encoding="utf-8", newline="").write("\n".join(lines))
tail = [row for row in code_added[0].split("&& ") if "lmx_graph_type_form" in row or "lmx_graph_record_class" in row]
print("written %s: the gate line = helper's patch line; added conditions: %s" % (out[-70:], " && ".join(tail)))

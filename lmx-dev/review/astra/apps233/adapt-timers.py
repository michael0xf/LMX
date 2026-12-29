"""Move the sys.actor setter in timers.patch ahead of the expanded assignment group."""
import re
import sys
from pathlib import Path

if len(sys.argv) != 3:
    raise SystemExit("usage: adapt-timers.py TREE timers.patch > adapted.patch")
tree, patch = map(Path, sys.argv[1:])
source = (tree / "lmx-dev/kernel-3/kernel/interpreter.lm2").read_text(encoding="utf-8")
text = patch.read_text(encoding="utf-8")
anchor = r"+                setting_key :int Walk\arena_slot_to_int_setting\key(arena cells)"
if text.count(anchor) != 1:
    raise SystemExit("expected one assignment to setting_key")
start = text.rindex("\n@@ ", 0, text.index(anchor)) + 1
end = text.index("\n@@ ", text.index(anchor))
lines = text[start:end].splitlines()
match = re.fullmatch(r"@@ -(\d+),6 \+(\d+),19 @@ immutable:", lines[0])
if not match or any(line.startswith("-") for line in lines):
    raise SystemExit("unexpected form of the actor setting hunk")
old = "\n".join(line[1:] for line in lines[1:] if line.startswith(" "))
if source.count(old) == 1:
    sys.stdout.write(text)
    raise SystemExit(0)

group = "                # a written group, or a cell that denotes a Structure and so stands for its group (LMX_semantics 11.1): the group assignment"
if source.count(group) != 1:
    raise SystemExit("expected the new assignment group in the interpreter")
body = source.splitlines()
position = body.index(group)
context = body[position - 3:position + 3]
added = [line for line in lines if line.startswith("+")]
if (len(added) != 13 or added[0] != anchor or context[-1].strip() != "return: grouped()"
        or "state_slot_to_ref_lmx\\stood_for" not in context[-2]
        or "state_target_value_broadcast_to_int_slice\\stored" not in context[2]):
    raise SystemExit("unexpected group assignment or sys.actor code")
offset = int(match[2]) - int(match[1])
line = position - 2
replacement = [f"@@ -{line},6 +{line + offset},19 @@ immutable:",
               *[" " + value for value in context[:3]], *added,
               *[" " + value for value in context[3:]]]
sys.stdout.write(text[:start] + "\n".join(replacement) + text[end:])

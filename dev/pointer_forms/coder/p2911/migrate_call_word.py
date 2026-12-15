"""Migrate the kernel self-test of the language words to the receiver table with `dynamic`, `L1`, `L3`.

    python -I -B dev/pointer_forms/coder/p2911/migrate_call_word.py FILE

coder, 4 December 2026. graph_call_word.lm2 pins the kernel's receiver table word by word. By decision K3
(LMX_blog/q/coder-self-answers-20261204.md) the three words enter the receiver literal right after the declaring words
fn, sub, fm: the table grows from 111 to 114, the three stand at 3-5 and every former entry from 3 on moves three
places. The old return codes stay with their words; the new checks take the free codes 1210-1212 (order),
2210-2212 (call_word), 3210-3212 (receiver). Each edit must hit exactly once; the file's line ends are kept.
"""
import re
import sys

name = sys.argv[1]
raw = open(name, "rb").read()
eol = "\r\n" if b"\r\n" in raw else "\n"
lines = raw.decode("utf-8").replace("\r\n", "\n").split("\n")

INDEX = re.compile(r"^(    if: state\\receivers\[)(\d+)(U\] != )")
COUNT_OLD = "    if: state\\receivers_count != 111U"
COUNT_NEW = "    if: state\\receivers_count != 114U"
HEAD_OLD = "holds 111 words in this order (29.11.2: copy follows merge): fn sub fm, the other 48 words of the literal"
HEAD_NEW = "holds 114 words in this order (29.11.2: copy follows merge; 4 December 2026: dynamic, L1, L3 follow fm): fn sub fm,\n# dynamic L1 L3, the other 48 words of the literal"
NOTE_ANCHOR = "# Entry 7; the codes 1000+ name the failing word of the order, 2000+ the failing word of the table (call_word), 3000+ the failing word of the table (receiver)."
NOTE_NEW = "# Migration (coder, 4 December 2026): `dynamic`, `L1` and `L3` enter the receiver literal (decision K3, LMX_blog/q/coder-self-answers-20261204.md): the table holds 114 words, the three stand at 3-5, every former entry from 3 on moved three places."
ORDER_AFTER = "        return: 1002"
ORDER_ADD = [
    "    if: state\\receivers[3U] != c.lmx_graph_intern(\"dynamic\", 7U)",
    "        return: 1210",
    "    if: state\\receivers[4U] != c.lmx_graph_intern(\"L1\", 2U)",
    "        return: 1211",
    "    if: state\\receivers[5U] != c.lmx_graph_intern(\"L3\", 2U)",
    "        return: 1212",
]
PRED_AFTER = "        return: 3002"
PRED_ADD = [
    "    if: gw_call(\"dynamic\") != 1",
    "        return: 2210",
    "    if: gw_receiver(\"dynamic\") != 1",
    "        return: 3210",
    "    if: gw_call(\"L1\") != 1",
    "        return: 2211",
    "    if: gw_receiver(\"L1\") != 1",
    "        return: 3211",
    "    if: gw_call(\"L3\") != 1",
    "        return: 2212",
    "    if: gw_receiver(\"L3\") != 1",
    "        return: 3212",
]


def once(lines, needle):
    hits = [i for i, line in enumerate(lines) if needle in line]
    if len(hits) != 1:
        raise SystemExit("MIGRATE-REFUSED: %r found %d times" % (needle[:50], len(hits)))
    return hits[0]


moved = 0
for i, line in enumerate(lines):
    match = INDEX.match(line)
    if match and int(match.group(2)) >= 3:
        lines[i] = match.group(1) + str(int(match.group(2)) + 3) + match.group(3) + line[match.end():]
        moved += 1
if moved != 108:
    raise SystemExit("MIGRATE-REFUSED: %d indexed entries moved, expected 108" % moved)

i = once(lines, COUNT_OLD)
lines[i] = COUNT_NEW
i = once(lines, HEAD_OLD)
lines[i] = lines[i].replace(HEAD_OLD, HEAD_NEW)
i = once(lines, NOTE_ANCHOR)
lines[i + 1:i + 1] = [NOTE_NEW]
i = once(lines, ORDER_AFTER)
lines[i + 1:i + 1] = ORDER_ADD
i = once(lines, PRED_AFTER)
lines[i + 1:i + 1] = PRED_ADD

text = "\n".join(lines)
if text.endswith("\n"):
    text = text[:-1]
open(name, "wb").write(text.replace("\n", eol).encode("utf-8"))
print("migrated %s: 108 entries moved, 3 words added in both parts, count 114" % name[-40:])

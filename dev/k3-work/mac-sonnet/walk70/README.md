# section 70: the interpreter rejects a call whose declared failure nobody takes (mac-sonnet, 27 December 2026): for opus, 229

`python3 -I apply.py KERNELFOLDER`. Lays over 227 and over the stack for 228. layout.lm2, interpreter.lm2 and tests/interpreter_check.lm2.

**Written** (WALK-NOTES-20261222 section 70; LMX_semantics 10.3). The check is asked at the reached call before its actuals, in the root as in a method
(a root has no list of its own: only a `catch` covers a name). The rejection is the implicit failure `interpreter`, so a `catch:` of that name takes it;
its words are those of the translator with the name: «… in the throws of the caller NotChosen». The translator is not changed.

**Rows.** Four cases in tests/interpreter_check.lm2: the root rejected and caught (7), the root with a `catch` of the name (42), a method whose actual
has an effect (the counter stands at 0: 10), a branch not reached (5). ACCEPTANCE-ROWS.tsv: untaken_branch refused:11, the translator's side of the last.

Checked on the Mac over the 228 stack with finally: generations equal, interpreter check failed 0, MAIN SAME. Without the mend the first and third
cases fail.

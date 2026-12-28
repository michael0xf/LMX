# A call that can fail as a member of a declaring block (for 232, over 230)

`int: a := v, x := May\fail(a)`: the library writes so in `slice` (sequences.lmx:52) and `replaceRange` (sequences_mutation.lmx:21). A lone failing call passed when nothing in the block stood before it that it reads; a second one, or one that reads an earlier member, was refused: "throws expression (a call that can fail inside a larger expression)".

Draft: none for the kernel; the form is the library's own.

**Cause.** The walk writes a declaring block member by member, each a line of its own. After the line of a lone declaration it asks whether the call has failed; after the line of a member it did not, and the call was taken for a part of a larger expression and lifted in front of the whole block, where the earlier members are not declared yet.

**What it does** (`apply.py KERNEL`, walk.lm2, block_declares only). Each member with a value asks its failure after its own line, as a declaration does. A failing call inside a larger value of a member is lifted in front of the line of that member, not of the block. So the members are computed in the written order, and after a failure the later ones are not computed.

**Rows** (ACCEPTANCE-ROWS.tsv): block_fault_second 71, _two 91, _inner 121, _first 121, _late 101.

State: one generation, 5 of 5. Three generations, the interpreter and 243 neighbours (every row with `throws:` that my runner can ask, and each second one with a declaring block) are being asked. Not to be laid before that.

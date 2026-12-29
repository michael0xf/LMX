# A call that can fail as a member of a declaring block (for 232, over 230)

`int: a := v, x := May\fail(a)`: the library writes so in `slice` (sequences.lmx:52) and `replaceRange` (sequences_mutation.lmx:21). A lone failing call passed when nothing in the block stood before it that it reads; a second one, or one that reads an earlier member, was refused: "throws expression (a call that can fail inside a larger expression)".

Draft: none for the kernel; the form is the library's own.

**Cause.** The walk writes a declaring block member by member, each a line of its own. After the line of a lone declaration it asks whether the call has failed; after the line of a member it did not, and the call was taken for a part of a larger expression and lifted in front of the whole block, where the earlier members are not declared yet.

**What it does** (`apply.py KERNEL`, walk.lm2, block_declares only). Each member with a value asks its failure after its own line, as a declaration does. A failing call inside a larger value of a member is lifted in front of the line of that member, not of the block. So the members are computed in the written order, and after a failure the later ones are not computed.

**Rows** (ACCEPTANCE-ROWS.tsv): block_fault_second 71, _two 91, _inner 121, _first 121, _late 101.

State (28 December, macOS, over the joined tree of 231 without release, giveback, pair and the mend of Arrays): three generations equal, C b20c8dcfa3469910; own rows 45 of 45 (these five and 40 of mac-haiku's group-failing-calls); neighbours 242 of 243: kernel_lines and parser_set are green when asked with LMX_KERNEL_TEST_ROOT, LMX_KERNEL_TEST_MODULES and the samples of 231 (the short way does not set them; asked anew at 22:44, the first asking had run an empty program: parser_set compared 1083 records); post_main_fails is red by the wait period of that tree, which the final 231 has mended.
The interpreter has no such fault: the five programs asked of it by dev/k3-work/texts/twin give 71, 91, 121, 121, 101. This part changes walk.lm2 alone.
Not done: the build over the final 231 (C 8c8f74c48348cd47).

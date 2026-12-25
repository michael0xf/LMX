# own-input: a caller does not hand down its own input for a place of the owner (mac-opus, 25 December 2026; over 214, after ../owner-entered)

A method of a group under the owner, with an INPUT `base`, called a method that needs the owner's `base`. The compiled program passed the address of the caller's input, by the name alone, and the called method wrote into it: 18 for 87 in `own_input_kept`, in silence. The interpreter was right. By LMX_semantics 17.2 a nearer `x :int` hides the outer declaration; it does not become it.

**Now** such a caller is, for that place, as a caller outside the owner: the callee's place is made at the call, from the graph as it stands. walk.lm2, three places.

**Who leaned on it**: nobody in the kernel: a tool that counted such calls over the whole translation of the kernel found none (and one in the program that has the fault).

**Left**: two calls below such a method, or a holder further up, are below ONE call that entered the owner, and by the rule share its place: `../entries/open/entered_same_input.lm2` (45 both ways, due 50). With `entered_helper.lm2` and `entry_own_through.lm2` it is owed by the record of the owner's active frame.

Rows: own_input_kept, 87; own_input_shared, 0: the twin (fable_pc): the called method stands UNDER the group of the input, so the input is its place and the write is seen by the caller, as before the mend. Both compiled and by the second count.

Why, beside 17.2: a name comes from the caller only where `context` is written (the author, 23 December, LMX_blog/2026-12-23-context-on-both-sides-allows-the-write.md).

The same sources of the kernel, translated by the tool before the mend and by the tool after it: the texts are byte-equal, and of the 97957 lines of C one differs, line 2, the stamp of the tool itself. So nothing in the kernel leaned on the old way.

PROOF (RP28, macOS, 25 December, over 214, 94b9d978d, after the six): generations equal, C 807d6764a9b0e142; 301 cases asked, 301 passed, own_input_kept and own_input_shared among them. The kernel 215 (fd4d6a9c3) has it.

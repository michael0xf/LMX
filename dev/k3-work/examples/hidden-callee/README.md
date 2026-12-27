# The translator crashed on a text of the library (opus, 26–27 December; for 227). `apply.py` over 225

Writing the entry of a method named by a field (`RxArrayPrepare\make`), the writer of the hidden places (`walk.lm2 state_slot_text_to_int\hidden`) read `state\callee` again after a writer of an earlier place (`const: unbounded :@ @RxUnbounded`, taken by a caller outside the module) had set it to 0: `method_group_to_ref_lmx\of(state 0)`, a null dereference (segfault) on 225 and on the clean tool of Linux. The method called is now kept at the entry and given back at each place.

Verified: generations 2 and 3 equal; 70 rows of hidden places, context, calls and entries (one expects `refused:11` without words, which this runner compares with the words); over the 25 files of the library's closure the crash is now a refusal by words (11, a type of a file outside the closure). The shortest text is being reduced.

## The command (opus, 27 December)

From the root of the repository, on the tool to be proved and its kernel sources:

```sh
sh dev/k3-work/examples/hidden-callee/crash.sh TOOL KERNEL-SOURCES
```

On clean 226 (build/mac/tool226) the tool dies, exit 139; with the mend it answers by words.


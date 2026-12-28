# K2: a member of a package by its row (texts, 28 December 2026; a proposal, nothing built)

Page of the work: dev/k3-actors/fable/NO-KERNEL-GRAPH-20261228.md. Read for this: interpreter.lm2 (`by_row`, `modeled`, the actuals of a call), walk.lm2 `state_sys_to_ref_lmx\method`, `state_dotted_to_int\valued`, native_rows.lm2, layout.lm2 `KernelNativeRow`, coder's KERNEL-CALL-READS. Nothing was run.

## What is so today

- A row (`KernelNativeRow`) already has: `entry`, `shape`, `path`, `takes` (1 the graph, 2 hidden places, 4 failures), `address`. It lacks the signature alone.
- A dotted name is resolved in two places, and both look for an ORDINARY Structure in the graph: `sys.name` by the group `sys` under the root (`state_sys_to_ref_lmx\method`), `package.member` by `Builder\arena_package_to_ref_lmx\reached` and its cells.
- All that the interpreter asks of the method after that (inputs in order, their kinds and TYPEs, the hidden `arena`, the result) it asks of the DATA of the group, by the same methods for the kernel's method and for the program's.

## The proposal: the row carries its declaration as a text of LMX

One field more: `declaration :@char`, the member as the package declares it, without a body. For example:

    capacity:
        arena :@
        operand :@
        return: size_t
        capacity:

At the first naming of the member in an actor the common reader reads this text into the actor's arena, under a Structure of the package's name (`sys`, made empty at the first naming of the package), and its native row is bound to the method as the start binds it today. Every later naming finds the member in that Structure by the ordinary step.

What follows:
1. The interpreter gets no second road. The questions about the signature are asked of a Structure, as now; `by_row` is not changed.
2. K3 comes of itself: this Structure is the member's one identity in the actor; `@(path)` is its address, and its path is printed by its parents.
3. The actor's table {path -> descriptor} is the package's Structure itself; no new table.
4. A constant and a TYPE are rows of the same form: their declaration is their text (`pi :double 3.14…`), read once at the first naming.
5. The kernel's inner TYPEs do not stand in the text: `@KernelArena`, `@KernelLmx` are written `@`. The hidden `arena` stays the first input, as the interpreter knows it today by its name in the group `sys`.
6. A member that the table does not hold: «the name is not declared».

The price: a reading of 50-150 bytes at the first naming of a member in an actor, and the records of the members that are named, not of the others. The alternative (the signature as fields of C) saves this reading and costs a second form of every question about a signature in the interpreter and in the translator of `sys.translate`.

## The judge of K2

The kernel's graph is still loaded. At each first naming both roads are asked, and the run stops by words where they differ in: the row's number, the count, order and names of the inputs, the kind and the TYPE of each (`@` against an inner TYPE of the kernel is equal), the result. After it the call goes by the NEW member. The whole table through this build.

## Not known yet

- Whether a place depends on the inner TYPE's name (a result `@KernelLmx` read as a Structure of the graph, not as a bare `@`). The judge will show it.
- `sys.translate` at run: the translator names the kernel's own methods by path (`state_text_text_to_ref_lmx\library(state "Platform" "no_local_memory")`). These are not a program's names and the table of packages does not hold them; K5 has to answer.
- Libraries (`math`) whose rows are the program's (`lm_program_rows`): the same form, if their text is not to be loaded either.

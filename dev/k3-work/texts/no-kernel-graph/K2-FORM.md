# K2: a member of a package by its row (texts, 28 December 2026; the form is accepted by fable_pc, the layout agreed with fifth; nothing built)

**POSTPONED by the author, 28 December 2026 (relayed by fable_pc):** «Короче, третье откладываем пока вообще. Подозреваю, вы опять что-то недодумали. Наоборот, фиксим компактную сборку — пусть пока держит полный граф в памяти.» The form below is accepted and waits; nothing of it is connected or built. Open before the work resumes: how an application without the kernel's text BUILDS another product (the IDE in the Commander).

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

## Decided (fable_pc, 28 December, after this page)

1. A row holds the declaration alone: the name, the inputs, the TYPEs, the result; of a constant its value; of a TYPE its description. The text of a kernel method's body is never in the binary; `sys.toLmx` of a member prints the declaration.
2. The texts are written by the translator at the kernel's build (K1, fifth).
3. A member is read at its FIRST naming, one at a time. `import: pkg.*` and a bare name found through an import do not read the package: they ask the table by `pkg.name`. The empty Structure of a package is made at the first asking of the package.
4. Hidden inputs (the arena of the `sys` operators, the graph) are bits; the kernel's inner TYPEs are `@` in the text.
5. A member is not copied between actors: the receiver reads its own by the path. The actor has no table {path -> descriptor}: the package's Structure is it.
6. The common parser leaves its drafts in the actor's arena today: the debt of the new builder, not of K2. The judge names the bytes a named member costs today, how many members the Commander names, and what they cost.

The layout (fifth's): `lm_member_row {path, kind (1 method, 2 constant, 3 TYPE; bit 8 the hidden arena), row (the number in lm_native_rows), text}`, `lm_member_count`, `lm_member_slots` (an open table of row numbers made at the build; the hash in uint32, so that a 32-bit target looks in the same place).

For K5: the translator is itself the kernel's machine code and must know its helpers (`Platform\no_local_memory` and the like) by their entries, not by a path in a graph. The list of them is needed before K4 (asked of mac-finder).

## The translator's helpers (for K5, needed before K4)

mac-finder, e4903b181: 99 methods, 157 places, all by two methods `Walk\state_text_text_to_ref_lmx\library` and `Walk\state_text_text_text_to_ref_lmx\library`. Decided by fable_pc: the same row, in a table of helpers OF ITS OWN that no program sees; a dotted path never looks there.
The node goes into `state\callee`, and the common writer of a call asks of it: the group, the name in C, and nine more: `state_entry_to_int` kept, direct, address; `state_callee_to_int` guarded, recorded; `state_callee_to_int_entered` due, wrapped; `state_holder_to_int_faults\declares`; `state_node_root_to_int\kernel_cell`. READ (mac-finder a2f95e5b9 and I): none of the nine reads the body of a kernel's method. Five are the translator's own lists by the address of the node; `due` and `guarded` ask `kernel_cell` first and answer 0 for a kernel's method; `kernel_cell` becomes «a node of the helpers' table»; `declares` looks for `throws:` in the group. So: the text of a row carries `throws:` too, and the bits takes 1 and 4 answer the rest. DECIDED (fable_pc): the row never relies on the written `throws:`. K1 computes the full list by the same walk as today (`state_method_faults_to_int\listed`) and writes it into the text; bit 1 is by today's count of the written bodies (unit.lm2). While the kernel's graph is loaded, the walk's answer and the row's are compared for every member and helper: a difference is a red row of K1.
`sys.toLmx` of a `sys` operator prints its declaration without `arena` (a line of K2's judge).

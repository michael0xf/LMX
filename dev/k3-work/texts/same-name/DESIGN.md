# An own name and an imported one on one level: ambiguous without a number (for 231)

Design; nothing of the kernel is written. To be laid over the released 230 and mac-sonnet's import-block (c23cde82b).

**Rule** (fable_pc, 28 December; html/LMX_semantics 5.4.1, 7.1; docs/spec 704ae77fe). An imported name belongs to the level of its `import` line on a par with the declarations of that level. The list of a method and the DATA of its group are one level. A nested block is a level of its own and hides the outer one. Numbers go in the written order: the DATA of the group, then the CODE; an `import` line gives its declarations at its place, its sources in the order written.

The order of the numbers is fable_pc's reading of semantics 7.1 and :383, not words of the author; the author was told so. If it is turned, one sentence of the contract (704ae77fe) and the rows with `(i)` change, nothing else.

**Today** (229 with the parts of 230, both roads; A gives `const: k :int 6` and `read` = 8)

| Case | Today | Due bare | `(0)` | `(1)` |
| --- | --- | --- | --- | --- |
| 1. `k :int 1` in the group, `import: @A` in the method | 1 | refused | 1 | 6 |
| 2. `read` = 3 in the group, `import: @A` in the method | 8 | refused | 3 | 8 |
| 3. `import: @A`, then `k :int 2`, both in the method | 2 | refused | 6 | 2 |
| 4. `import: @A`, then `k :int 1`, both in the group | 1 | refused | 6 | 1 |

**Way.** One question for all: the entries of a level that bear a name, in order; an entry is an own cell or a declaration of a source. The same Structure given by two sources counts once.
- a value: `state_into_to_int\find` (walk.lm2), where a level has answered with own declarations and no number is asked: the imports of that level are asked too; one more bearer gives the refusal of a repeated name. With a number, the entry is found first; an own entry keeps the number it has among the own ones, which the code after it uses already;
- a Structure and a call: `state_holder_name_to_ref_lmx\level` (its imports are asked only where no own one stands) and `exposed`;
- `(i)name(...)`: `state_slot_into_to_ref_lmx_numbered\method` counts own members or imports; it is to count both;
- the interpreter: `visible`, `imported`, `modeled`, `occurrence`.

**Price.** Each own name found asks the imports of its level: one look into the index of each source. `import: @layout` stands in nearly every module of the kernel, so Mix and the kernel's own translation are to be measured; a level with no `import` line pays nothing.

**What it refuses in the texts there are.** Only 22 calls in two modules of the Commander (commander.patch writes them by their full path). Counted by mac-finder, IMPORT-SAME-NAME-20261228.tsv; 54 sources were not found by reading, so Mix and the Commander are to be built by the new tool before 231 is released, and any new refusal goes to fable_pc first.

**Rows:** the four cases refused, and the eight numbers of the table above, by both roads.

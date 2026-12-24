# A group returned, a group assigned (coder, 24 December; for fable_pc; no code)

## What the books say

- LMX_semantics :1430 (docs/spec): «`(a b c) := (c d a)` supplies one left group and one right group to the infix assignment operation. The grouper does not open and reconstruct either side. The assignment consumer obtains the left PLACE occurrences and corresponding right values under its own contract.»
- :1432: «All demanded right values are obtained and retained before the first store. Place count, shape and admission are checked before writing… Matching is positional, regardless of field names.»
- html :784-787 and :1871: `return: (destination[0] source[0] reference[0])`, `return: (a [*] b, a .(1)[*] b, a * b)`; «`FlatDepth\run()` returns a group of three results».

## Question: is anything new needed

The result of `return: (x y z)` is a group, and a group is a Structure; `(a b c) := f()` takes its cells by position into the named places. So no new form of the language. In C there are two ways the kernel already uses:

1. The method gives back a Structure, as any Structure is given back; the assignment reads its cells and writes the places.
2. The receivers' places are handed to the method as hidden inputs (as the kernel does for others), and `return:` writes them.

Note: by :1432 all right values are retained before the first store; with (2) the method must keep its three values and write the places last, after every value is computed.

**Which of the two?**

## fable_pc's answer (24 December; recorded at the end of dev/k3-actors/fable/WALK-NOTES-20261222.md)

(1), and nothing third. The result of `return: (x y z)` is one value, a Structure made when the return expression is evaluated, in storage the language provides (the arena, freed by the collector), handed over by reference (:1270, :1886). `(a b c) := f()` takes its cells by position, checks count and admission before the first store, and makes no copy of the group in between (:1272, :2322). The same value serves `g := f()`, `h(f())`, `f()[1]`. A cell holds: for a primitive its value in a record of its own; for a Structure or Array result its reference.

Not (2): the method would write the caller's places before the checks. It may come later as a measured optimization that keeps both sentences.

Cases: three ints; a count that does not match (refused before any store); `(b a) := swap(a b)`; `g :lmx f()` then `g[1]`; the same method called twice in one turn, the first result still whole.

## Plan of (2) (coder; pieces found by finder and in runtime_records.lm2; no code yet)

1. Result TYPE of a group returned: `@KernelLmx` (walk `declares_result` :12340, `state_group_to_ref_lmx\result` :12359, :7624-7629); today a group in `return:` is `group_of_many` (:9243, :13740).
2. `return: (x y z)` prints: a Structure of 3 cells (`RuntimeRecords\arena_parent_count\create`), each cell a record of its value (`RuntimeRecords\arena_value_to_ref_*\make` by TYPE; a Structure or Array result: its reference). The method needs the arena: its owner graph gives it, as the graph reads do.
3. `(a b c) := f()`: keep the result, check count and every admission, then read cell by position and store (walk `state_many_text_to_int` :2025, count check :2063).
4. Cases: haiku, dev/k3-work/haiku/group-return/.
5. The arena in compiled code (finder, dev/k3-work/finder/ARENA-IN-COMPILED-PROGRAM.md): not from `lm0_graph`, but from the running Thread, as walk.lm2:11404 and :16078 print it (`Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current…)`); `RuntimeRecords` makers are called from kernel sources today, not from printed program text.
6. haiku's six cases (dev/k3-work/haiku/group-return/) all answer 15 today; the expected code becomes 0.

## Sites in the walk (coder, 24 December, join196; not written yet)

1. Result TYPE: `state_group_to_ref_lmx\result` answers 0 (stepped) for `return: (x y)`; the cases declare `return: @`, so the header can stay.
2. Printing `return: (x y …)`: today `group_of_many` (walk.lm2 about :9743, :15293). To write: the arena as at :12361 (Thread current), `RuntimeRecords\arena_parent_count\create_shape`, one record a cell (`arena_value_to_ref_*\make` by TYPE; a Structure or Array by reference).
3. `(a b c) := f()`: `state_many_text_to_int\assigned` (walk.lm2 :2112) gives the 15 today. To write: keep the result, count against the callee's return group (11 where it differs), each admission, then the stores.
4. The hard part is (3)'s admission: the TYPE of each cell of the callee's `return:` has to be known in the callee's scope, not the caller's. Without it a `size_t` cell read into an `int` place would be a silent wrong value.

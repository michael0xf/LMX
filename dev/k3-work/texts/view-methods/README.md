# view-methods: a pointer to a Structure that holds methods (mac-opus / texts, begun 26 December 2026; over 7c4fa9e4ae + nested-rows + field-call)

By Opus's order, beside coder's item 29 (the tiers, `differs`, `admits`, the candidate of a place are coder's). The design: dev/k3-actors/fable/STRUCTURE-AND-MODEL-20261225.md.

## Ruled by fable_pc (26 December, about 01:20)

The call `p\addition\add(3 4)` is of the OCCURRENCE that stands at that path in the Structure p holds when the call is reached. The Model gives the name and the check of the call (html :1503), the occurrence gives the code and the lexical scope (:919): the places are those of the occurrence's PARENT. After merge that is the copy's data; after `copy` the slot holds the original method with its original parent (:921, :3336): the original's data.
1. `p\n` where Box holds methods beside its data: as for a data Structure. A method cell is a cell (it counts in the index); two method cells are equal only when they are the same written method (the candidate is M, or made of M by copy or merge). `holds_code` stops refusing on both sides.
2. `p\f(args)`: field-call.
3. The method inside:
   a. a local bound at its declaration to a written Structure C: the direct call of C's own method; 11 by the name where C has none, or the call does not fit it.
   b. an input, a graph field, a result: the FUNCTION is M's method's, the PLACES are the occurrence's, read through p by the Model's indices. Where the walk cannot hand a place yet: 15 by words that name it. NEVER M's method with M's own places. A method that takes no hidden place and not the graph is called directly: that is exact.
   A written Structure with a body of its own, handed to an input: tier 3, by words; the interpreter does it by name.

Rows (both roads): a field after a method group, read and stored through p; `f(p :@Box)` that calls `p\addition\add()`, given `@Box` and two results of merge; the same given a `copy`, a store through the copy seen in `Box\n`; `q :@Box @Other` with another body; the same `@Other` handed to f; a method that needs no owner's place, through an input; the candidate lacks the method.
To be looked at first: how `differs` walks a cell that is a group; whether a hidden formal is the address of the slot or of the record.

## Step 1 (26 December, by a kernel of one step; no generations yet)

`of_type` answers a Structure that holds groups of methods beside its data; a method, a group with inputs and a `return:`, and a signature are none, as before. `differs`: a cell that is a method, or holds one, is equal to itself only. view_reads 56, view_stores 88, view_handed 56, view_other_method: words. The other side, a CANDIDATE with code where the Model has none, is tier 1, coder's.

## Step 3, its exact part, over 220 (26 December, by a kernel of one step)

`p\addition\add(3 4)` where the method takes nothing of the Structure it stands in: the Model's function is called directly, which is exact for whatever the place may hold (tiers 0 and 1). view_call 34, _named 49, _deep 7, _handed 52. A method that needs a place of its Structure (by its bare name, by a leading `\`, or through another method of the Structure): 15 by words, never the Model's place. A place or a method's address behind the pointer: 15 by words.
How it is told: the text of the method names no callable of the Structures from its group up to the Model and has no path with a leading `\` (`apart`), and the call hands no actual beside its inputs, its mask and the places of its failures (`taken`): a hidden place would be one more.
Next: the PLACES of the occurrence, read through p and handed as the hidden actuals; then the interpreter; copy and merge.

## Step 3, the places of the occurrence, over 220 (26 December, by a kernel of one step)

A method behind a pointer that uses fields of its Structure gets those of the OCCURRENCE: the group of the method is read through the pointer by the Model's indices, its owner is its parent (`\parent`, as many as the groups between), the field is that owner's cell by the Model's index; its address is the hidden actual. So after merge it is the copy's data, and after `copy` the original's, by fable_pc's ruling. view_call_own 8 (was words), view_own_store 87, _deep 135, _nested 16, _handed 6.
By words still: a leading `\`; a method of the Structure that calls another one; a place above the Structure; a place with `context:`; an Array or another place that is not one record; a pointer that is no single name.
Two occurrences of one Model: view_own_copy 15. A copy made by the kernel's own GraphTransfer (another arena, its field set to 7) and the prototype (5) are given to one method: 9 and 7, and a store through the copy leaves the prototype as it was. Not tried: `copy` and `merge` as the language writes them, which come with 221.

## Proof RP37 (26 December, 03:18), macOS over 220 with nested-rows and field-call

Generations equal; 156 of 156: the 18 rows of this part, the 24 of field-call, 114 neighbours. The kernel's own C differs from plain 220's in 26 lines, those of field-call.

After it one fault was found and mended: an input that the call leaves out was read in the MODEL's place, so a copy with another value in it answered the prototype's. It is read in the occurrence now (view_left_out 38, view_left_copy 19; one step, not in RP37). An Array left out behind a pointer: words.

## A method that calls its neighbours (one step, over 220)

Allowed: the places of the occurrence go on from method to method as hidden formals (view_call_sibling 31, view_sibling_copy 161, view_same_group 86). What is refused is told exactly now, and no longer by the names in the text (`apart` is gone): every method called behind a pointer is listed, and when the unit is written its closure says whether that method, or anything it calls, READS THE GRAPH; such a read is written for the prototype (a leading `\`, an input that a call inside leaves out). Too strict in one case: a method that reads the graph for something else, `Config\x` by its full path, is refused too.

## Proof RP38 (26 December, 03:59), macOS over 220 with nested-rows and field-call: apply.py of 64c0edd6c2

Generations equal; 161 of 161: the 23 rows of this part, the 24 of field-call, 114 neighbours, with the left-out input and the calls of neighbours in. The kernel's own C differs from plain 220's in the same 26 lines. Not run: the whole table, Linux, the interpreter on these forms, `copy` and `merge` of the language (221).

## A FAULT IN WHAT RP37 AND RP38 PROVED, mended (26 December): do not take 64c0edd6c2

A method called behind a pointer wrote its owner's field straight into the graph: view_own_store expected 87 and view_own_copy 15, and both expectations were MINE and wrong. LMX_semantics 17.2: a name of the owner is a place of the call where no active frame holds it; a write updates that place, and the graph stays as it was. The direct call `Box\store\put(7)` and the interpreter both answered so. Now the record of the occurrence is copied into a local of the call, as `hidden` does for a direct call from outside: view_own_store 65, view_own_copy 75, view_store_inside 85. A store into the graph is `\n := a`, which behind a pointer is still refused by words.
Found by asking the interpreter the same calls. From here each case is asked by three roads: direct, behind the pointer, interpreted.

## The interpreter

`begun`: a called path may start with a pointer to a Structure of the source; it goes on in the Structure that the place holds, by name. interpreter_view_call: nine cases, `\n` behind a pointer among them (the interpreter reads it in the right Structure; the compiled road refuses it).

## The graph behind a pointer (26 December): a leading `\`, stores into the object, calls inside that leave an input out

A function that reads the graph takes its OWN GROUP as the hidden `lm0_graph` and climbs from it by `\parent` (`based`). So the call behind a pointer hands it the group of the method in the Structure the pointer holds (`state_text_to_int_occurrence\group`, written into the hole of the call in place of the Model's), and every read and store of the method, and of what it calls, is the occurrence's. The refusal «reads the graph» and its list are gone.
view_call_scope 8 (was words), view_graph_store 0: `\n := a` on a copy and on the prototype, each apart, from an inner group and through a neighbour too; view_sibling_left 19 (was words); interpreter_view_call has the same store and agrees.
By words still: an Array place, a place above the Structure by its bare name, `context:`, a pointer that is no single name, an address or a place of a group behind a pointer.

## Proof RP40 (26 December, 04:28), macOS over 220 with nested-rows and field-call: apply.py of 60d9710b11

Generations equal; 240 of 240: the 26 rows of this part, the 24 of field-call, the neighbours, and every row of the interpreter. The kernel's own C differs from plain 220's in the same 26 lines. Not run: the whole table, Linux.

## Over the draft of 221 (join221 of 08887e3b09), by a kernel of one step

One line had changed under this part (the step through a bare `@`); the anchor is shorter now and apply.py lies on 220 and on the draft alike; what it makes of 220 is the same. 20 of its rows were asked there: all as over 220.
`merge` and `copy` of the language (over221/, two rows, need 221): an object made by `p :@Box merge(@Box ())` and the prototype are read and changed apart by the same methods, inner group and neighbour too (view_merged 0); `copy(@Box)` shares both records and methods with the original, so a write through either is seen through both (view_copied 0), by LMX_semantics 14.3.1 and :921.

## Over the second draft of 221 (join221 of 8b3d2dcbf3) with ../aimed-last

One more anchor moved (`begun` stands before `modeled` now); apply.py lies on 220, and on the draft after aimed-last. Eight rows asked there by a kernel of one step, all right.

## Proof RP43 (26 December, 06:43), macOS over kernel 221 (18faae8e54): apply.py of 315b718ad4

Generations equal; the whole table 1261 of 1261, the 28 rows of this part among them; own_judge: wrong 0, own and not PASS 0. The kernel's own C is the same with and without this part. Not run: Linux.

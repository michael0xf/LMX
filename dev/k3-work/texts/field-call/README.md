# field-call: a method called through a field that holds its address (mac-opus / texts, begun 25 December 2026)

The contract: `dev/k3-actors/fable/CALL-THROUGH-A-FIELD-20261225.md`. For kernel 220 or 221, by `apply.py` (219 changes walk.lm2). No patch yet: this page holds what 218 (05ae3c39d2) answers, by the tool that kernel 216's own tool made of it.

| Row | Due | 218 compiled | 218 interpreted |
| --- | --- | --- | --- |
| field_call_direct `Box\handler(3 4)` | 34 | 15, «A call of a method reached through a path is not written yet.» | refused |
| field_call_named `Box\handler(b := 3 a := 4)`, the field `:@S` | 43 | the same | refused |
| field_call_copied `h :@S Box\handler`, `h(3 4)` | 34 | 15, «the field is a declaration that is not one record» | right |
| field_call_pointer `p :@Box @Box`, `p\handler(3 4)` | 34 | 15, «a local that points to a Structure of the source» | refused |
| field_call_changed, stored and called again | 99 | 15, as direct | refused: the store too |
| field_call_number, a field `:int` called | refused by the rule: «the name is no method and no place that holds one» | 15, as direct | not asked |
| field_call_author, html/operators/math.en.md:34-60 | 31 | 15, as direct | not asked |

`h :@S @(Box\addition\add)`, `h(3 4)` gives 34 compiled already: a call through a VARIABLE of a signature is written. What is missing is the PLACE: a field declared with the address of a method stays a declaration, not a record, so it can be neither read, nor stored into, nor called.

Order of the work: (1) the place is read; (2) it is stored into; (3) the call by path, `:@S` and bare `@` with a written method; (4) through a pointer; (5) the interpreter's same four; (6) the words of what stays refused. Still to be written as rows: an input left out while the holder has a field of the same name, `f :@ 0`, two instances, merge with the target outside and inside. Open, not guessed: named actuals through a bare `@`.

## What the place must hold (tried 25 December, about 21:53)

Trial: `Builder\arena_structure_at_to_int\aimed` taught to take the path of a method for a bare `@` (`open/builder-bare-method.patch`, over 218; not for the kernel yet). The field becomes one record, and the walk's ordinary read and store of a pointer place serve it at once: `h :@ Box\held` is translated, `Box\held := k` too.

**But the record holds the address of the method's NODE in the graph, and compiled code needs its MACHINE address.** `open/field_call_same_address.lm2`: `k :@ @(Box\go\of)` is the machine address; `Box\held = k` is false before a store and true after `Box\held := k` (exit 21, due 31). A call through the place as it stands would jump into the graph. So the builder's step must not go in alone: today such a program is refused by words, with it alone it would be a crash.

In the interpreter both kinds are known already: a place of a named signature holds the node, an address that is no record of the arena is called as machine code (interpreter.lm2, `signed`), and a method taken as a bare `@` gives its machine code (interpreter.lm2:3396).

Proposed (mine, not ruled): the translator writes, at the start of the program, one line for each such field whose written method has machine code: the place takes the function's address (the entry of the method where it has hidden formals), before any code of the program runs. Then a read is one load, nothing is looked up at a call, a stored address and a written one are the same kind, and a program without such fields pays nothing. A method without machine code keeps its node, and only the interpreter calls it. `sys.toLmx` must then print a machine address back as the path that was written: by the table of rows, which holds address and name.
The other way, turning a node into code at every call, costs a search at every call: against the author's word on cheap checks.

## Ruled by fable_pc (25 December, about 22:00), with my two remarks

1. The place holds the machine entry, before any store. It is completed by the BUILD, not by lines of the translator at the start: then a text read later by `sys.fromLmx` has it too, and the graph is written once. A method without machine code keeps its node.
   *Mine, by reading:* the machine code of a method is known by the arena's table `native`, `{row N}` (interpreter.lm2, `coded`). So the completion belongs where those rows are laid, after the graph is built. The tool lays none for a program that it translates, so there the walk still meets the node with its written path. To be looked at: what an own start (kernel 216 on) lays of that table.
2. A compiled call through a place asks first what the word is: a node is never jumped into. It is refused by words: `sys.compile` and `endturn`, or a Thread that the interpreter runs. (fable_pc withdrew on 26 December the way to the interpreter: LMX_semantics :101, «native code does not call the interpreter».)
   *Mine:* «inside the range of the rows' addresses» may only be the quick YES. Outside of it stand machine addresses too: `c.dlsym`, code made while the program runs, a function of C. So: inside, two comparisons, call; outside, ask the arena whether it holds that address: a node is refused by words, anything else is called. The search is paid only by those.
3. `sys.toLmx` prints the entry back as the written path by the table of rows. merge with the target inside the model: words (0 of 140 in Mix).
4. Named actuals through a bare `@`: the names of the WRITTEN method select positions, on both roads.

Rows to add: the field printed by `sys.toLmx` and built again to an equal graph; `Box\held = k` before any store; a method read from text at run, stored, called by compiled code; the field in a text read by `sys.fromLmx`; an address of `c.dlsym` stored and called; two named actuals in the other order, and the same after a method with other names is stored. To be measured: a call through a place in a loop, with the test and without.

## Where the place is completed (read in 218; not run)

`Stub\begin\run` calls `NativeRows\...\bound` at EVERY start, whole or own (stub.lm2:388): the graph is there, no code of the program has run. An own product says `arena\system_end` less the kernel's items (unit.lm2:481), so the rows of its own methods are bound as well. The completion stands right after that call.
So that no start walks its graph for this: `aimed` keeps a list, in the arena, of the records it made for a method; the completion goes over that list alone, and a program without such a field has an empty one.
A method whose row was not bound (its path met twice, memory short) keeps its node; the test at the call then sends it to the interpreter and never jumps. In an own product, which carries no graph of the kernel, that road must be tried: a row for it by own_judge.
fable_pc agreed to the test as corrected (inside the rows: call; outside: the arena is asked).

## Done over 219 (7c4fa9e4ae), 25 December, near midnight: steps 1 and 2 for a bare `@`

`apply.py`: the Builder makes the record and lists it (`arena\aimed_methods`), the start completes it after the rows are bound (`NativeRows\arena\completed`). By a kernel of one step: `field_call_same_address` 31 (the field equals `@(Box\go\of)` before any store, and takes a store). No whole table, no equal generations yet.
Found on the way: the row of a method in a group INSIDE a group was never bound, because its path says the groups as one word, `Box_go`; so the interpreter walked such methods though their code was there, and the field kept its node. `joined` reads such a word. With it 1691 of the 1695 rows of a small whole program are bound, 1628 of 1693 without: 61 more methods of the kernel itself. To be watched in the table: they are now called by machine code from the interpreter.
Not yet: the call by the path; `f :@S`; the test for a node; the interpreter; sys.toLmx.

## The shape of step 3, the call by the path (design, from reading; not written)

The walk treats `Model\f(args)` as a call of the WRITTEN method as to types, labels, order and failures: the record of `f` in the tool's graph still holds its node. Only the written C differs: not the method's own function, but a helper of the unit, one for each written method so called, made as the entries are (`state_entry_text_to_int`): `<chain>_lm_called(place, the public inputs)`. The helper holds the test (inside the rows: call; else the arena is asked; a node: the bridge or words) and the call through a pointer of the method's signature. The call site gives it the one load of the place. So the test is written once, and the C compiler may inline it.
To be settled while writing: a method that takes the graph or hidden places is reached by its entry, so the entry of each written method must be made though no code takes its address (the author's example needs it for `throws` too: a row that declares a failure has no public address today); an input left out has its value from the callee's own mask, which no address carries: by words first.

## Step 3 done for a bare `@` (26 December, night): the call by the path

By a kernel of one step: direct 34, named 43, changed 99, the author's example 31 (3.0, and `NumericDomain` caught), same 31. The helper group is `lm_field_N` of the module of the method; its word is compared with the written method's address, and only another one is asked for (`NativeRows\address_to_int\standing`: a node or 0 stops the program by words, never a jump).
Two things mended on the way: a nearer METHOD of a name shadows the place of an owner above (`sqrtContext\sqrt` beside the field `sqrt`: the method was given its owner's field as a hidden formal); a block `L2:` with a `return:` is no method below its level for the Builder.
**The author's example as it stands is still refused, and not for the field:** the block `L2:` in the code of a method is not written by the kernel, in a direct call either (15, «A call of a method reached through a path is not written yet. L2»). `open/field_call_author_block.lm2`.
Owed before it may land: the INTERPRETER (a field now holds the machine address also of a method that declares failures: it must find the node by the table before it calls); `f :@S` (`open/field_call_signed_*`); through a pointer; the rule's words for a field that is a number; sys.toLmx; a row for a node in the field; the cost in a loop.

## Step 5 done for a bare `@`: the interpreter (26 December, 00:25)

`interpreter_field_call` 0: 34, 43, 99, and names after a store (the names stay those of the method WRITTEN in the declaration, the value goes by position). What is called is found by the word in the field: a node is the method; machine code is the written method's or that of the row that holds the address (`NativeRows\arena_address_to_ref_lmx\coded`). The written method stays known by the field's record in the arena's table `native`, `{field node}`. A method without machine code may be stored into such a field: it keeps its node.
Not yet in the interpreter: the field of a Structure behind a pointer, `p\f()`.

By RP30 (generations equal) the kernel's own C is not the same as before, 36 lines: two of its methods (`L1EmitExpr\push\body`, `...\push_operation\body`) lose a hidden formal `lm_body`. They bear the name of their owner's place `body` themselves, and never read it: the mend of the shadowing.

## Steps 4 and 6, and the cost (26 December, about 01:00), for a bare `@`

- `p\f(args)`, p a pointer to the Structure or an input that is one: read, stored, called; both roads (field_call_pointer 44, field_call_handed 70, and two cases of interpreter_field_call).
- a field of a number: the rule's words, 11. A field that holds 0 when it is called: compiled, the program stops by words (`abort`); interpreted, a refusal.
- sys.toLmx prints the field by the path of the method it holds, `held :@ @(go\of)`, after a store by the new one's (field_call_text 0). It printed the number of the machine address before.
- THE COST, a hundred million calls in a loop, clang -O2, an M-series Mac: direct 1.36 s; through the field 1.70; through a pointer 1.55. The test of the word alone: nothing that can be measured (1.68 to 1.74 with it, 1.69 to 1.74 without). What is paid, 2 to 3 ns a call, is the reading of the place in the graph. Only a word that is NOT the written method's is asked for in the arena; that search is not measured yet.

What is refused, and why:
- a pointer to a Structure that has method groups INSIDE it (`p :@Box`, Box with a group `addition` in it): 15, «a local that points to a Structure of the source». Not of this part: the kernel has no pointer to such a Structure at all (`state_model_to_ref_lmx\of_type`, holds_code).
- `q :@Box @Other`, another Structure of the same shape: item 29, coder's.
- `f :@S`, a field of a NAMED signature: not begun (`open/field_call_signed_*`). None of the 322 fields of Mix is one, as Astra-2 counted them (`f :@ @(Other\go)`).
- a call through a field behind a pointer that stands deeper in a path, a step after such a call, an input left out, a method that takes places of an owner above: by words or, where the C would not fit, not tried yet: rows owed.

## Proof RP32 (26 December, 00:55, macOS), nested-rows and field-call together over 7c4fa9e4ae

Generations 2, 3 and 4 equal. The 15 rows of this part and 58 neighbours pass, no red. The kernel's own C differs from that of 219's tool in the 36 lines named above (two methods lose `lm_body`), nowhere else. The whole table and Linux: not run.
Apply first `../nested-rows/apply.py`, then `apply.py`. The row of nested-rows is `field_call_same` (its method stands in a group inside a group); of the nearer method that shadows: `field_call_author`.

## Step 7: a field of a named signature, `f :@S @(Other\go)` (26 December, about 01:10; NOT in the proof RP32)

`S :: @Shape`, `S :: @(Calls\body)`, or the group's own name. Direct, named by the signature's labels, read into a variable and called there, stored, through a pointer; both roads. An input left out: words, as through a variable of the signature. The method has other inputs than the signature, or declares failures: words. `S :: (a :int; return: int)`, a signature written where its alias stands, has no name for the program's text to spell: the field stays as written, refused as before.
**Two things found by it that concern a bare `@` too:**
1. A method that ONLY a field names had no machine code: nothing put it on the work list, and the field kept its node. Called by the path it was reached (the call names it), but an address read out of the field and called elsewhere would have jumped into the graph. Now each method written in a field of the program is translated (unit.lm2).
2. An address of a signature is asked for when it is READ into a place (`NativeRows\address_to_ref\sent`), for a call through a variable has no test of its own. Inside the functions of the program two comparisons; outside, the arena.
A bare `@` read into a variable cannot be called in LMX, so it is not asked; given to C it may still be a node where the program has no code of the method.

## Over kernel 220 (700447ced0), 26 December, about 01:35

RP33 over 219 gave equal generations and three reds, mine: executor, service_text, parser_service. A field of a method in an `immutable` owner had been written as the name of its function while it stayed a declaration; as a record it was printed as a NUMBER, the address in the translator's own process. It is written by the name again (row field_signed_fixed 99), and the three pass.
On 220 every line was found. Two things of 220 it had to learn: the one resolver of names (`lexical`) for the signature and its alias; the translator's one list of what it may call (`NativeRows\address_to_int`, `\address_to_ref` added). A helper counts as written only when it is whole: a first try that was refused had left a call to nothing.
By a kernel of one step 14 compiled rows are right. The whole table on macOS, both shares over 220: running.

RP34, the whole table on macOS (generations equal): 1167 of 1169, the 24 rows of this part among them. Two fell, 139, both mine, both right on plain 220:
- refused_rows_c: the look at a group's fields changed the walk's count of the methods of a name (`state\named`), and a call of a name that nobody declares went on with no method. The count is given back.
- parser_random: «a nearer method shadows the place of an owner» was too wide: a group that has a method of the place's name does not read the place, but must hand it on to those it calls. Taken back; the cause is mended where it lies, in what a group NEEDS: the name of its own method is a declaration, and a name behind `c.` (`c.sqrt`) is no name of LMX.
The whole table again: RP35.

## Proof RP35 (26 December, 02:43): the whole table on macOS over 220 (700447ced0), nested-rows and field-call

Generations equal. **1169 of 1169**: the 1145 rows of 220 and the 24 of this part. The kernel's own C differs from that of plain 220's tool in 26 lines: `L1EmitExpr\push\body` and `\push_operation\body` lose the hidden formal `lm_body` that they never read. Linux: not run.

RP36, the same table by mac's script, which keeps what the judge reads (03:12): 1169 of 1169 again; own_judge: 788 products start by themselves, 250 whole, own and not PASS 0, wrong 0.

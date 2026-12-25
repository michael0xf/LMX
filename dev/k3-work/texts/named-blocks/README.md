# An expression made of named blocks: half a page before the code (mac-opus, 25 December 2026, for fable_pc)

`Area: Width * Height`, `return: 2 * Area + 5` is 85 (grammar 3.7; g043). Refused today: the translator says «a form is not written yet: name Area», the interpreter «a name that no place of the method has». Nothing below is built.

## The rule, one
The author, 3 December: «Это все равно что 1 + 2 + (<тут все что в S>) + 4, то есть это явная группировка». So: **an operand that is a name of a Structure stands for that Structure's contents in round brackets.** Nothing else is needed: no priority of its own, no form of its own.

## 1. What the graph holds
- `2 * Area + 5` is `+` over `*(2 Area)` and `5`: the builder has grouped it by the table of priorities, and `Area` is an atom there, one operand. (Seen: the refusal comes from inside `*`.)
- `Area: Width * Height` is a Structure of one cell, the operation `*`. (By the builder's rule for any list of expressions; I have not dumped it.)
- The graph is not rewritten: «the grouper processes expressions without rewriting the source graph» (semantics 6.2.1).

## 2. Who gives the priorities
The table, once, in the builder, before anybody asks what `Area` is. The boundary of the block then holds by itself: `10 * S` with `S: 2 + 3` is 50. A name that is an OPERATOR keeps its own way (6.2.1, point 1).

## 3. How the two come to one answer
One question in Walk, asked by both: «the name in this place of a value is a Structure; what is its one expression?» It takes off single wrappers (6.2.1, point 5) and gives one of:
- a cell: the expression;
- none: refused by words, the same for both (section 4).

The translator writes that cell in round brackets, and its TYPE is the TYPE of the operand. The interpreter computes that cell. Both read the names INSIDE the block from where the block stands, not from the method that uses it: `Width` in `Area` is what `Area` sees. A number as written stays exact through it, as through brackets. Each occurrence that is asked for is computed once (6.2.1, point 4), so a call in a block is made at each occurrence.
Native code holds the block as it stood when it was compiled; a change of the graph reaches it by explicit compilation, as for any other text.

A place that takes the Structure itself (an input or a place of TYPE `lmx`) takes it as today and computes nothing: the receiver decides (6.2.1, after point 5). `@Area` is the address, as today.

## 4. What is refused
- A block whose expression has a side missing, `S1: 3 +`: the fault is of the use, not of the graph (6.2.1). So r075_use is a RIGHT refusal, 11, with words that say so.
- A block that has no value: empty, or a Structure of declarations and methods: 11.
- A block of several expressions, `Row: 1 2 3`, in an operation: the book has «one group per side»; NOT WRITTEN, 15.
- A block that comes back to itself, `A: B + 1`, `B: A`: 11 by the translator; the interpreter by the same walk, not by the end of its stack.
- `1 + 2 + S1 S2 + 4` with `S1: 3`, `S2: 5` is two expressions, `(6 9)`, by the builder already. A place of TYPE int that is given two is refused as today.

## 5. What I ask of fable_pc
1. Is the one rule right as I put it, and is the list in section 4 yours too?
2. A local place and a block of one name: I take the innermost that is seen, as for every name. The book does not say it of blocks in so many words.
3. A path to a block, `M\f + 1` with `M: f: 4 * 5`: I would give it the same rule at once (6.2.1 says «visible names and paths»).
4. A block whose one cell is a call, `Now: clock()`: called at each occurrence. Or do you read point 4, «a computed lmx is obtained once», as once for the whole expression?

Tests to come: g043 (85), `10 * S` (50), `1 + 2 + S + 4` (12), `M\f + 1`, a block of one number, a block in a block in a block, a name hidden by a local, the refusals above; each by both ways.

## 6. The answer of fable_pc, 25 December
The rule and the list are right; 2 and 3 yes; 4: at EACH occurrence: `Now + Now` with `Now: clock()` is two calls. An untyped block is no place, only an expression under a name; who wants «once» writes `now :int clock()`, a place filled once per activation (7.6.2). Point 4 of 6.2.1 speaks of one operand whose Structure is produced by a call: its producer is run once.
- A group of several fields is never dissolved; ONE expression in a wrapper is that expression (the author, 24 December).
- A ring of blocks: found by the walk, in the interpreter by the chain of blocks open in this one evaluation.
- The finding of the block by its name stands on coder's one function «name -> Structure» where the name is static.
- Tests to add: `Now + Now` with a counter in the called method (2), and the typed twin (1).

## 7. Where the code goes (read in 211, nothing written yet)
- walk.lm2, state_slot_out_to_int `word`: a name that find does not know as a place (`seen = 0`), before the refusal «name»: the TYPE of the block's one expression.
- walk.lm2, state_slot_text_to_int `named`: the same name, written: `(` the expression `)`. Today it writes the bare word there.
- interpreter.lm2, `computed` and `told`, before «a name that no place of the method has».
- To be settled first: the names inside the block are read from where the block stands, while what a method needs of the graph is recorded under the method being written (WalkState method, the facts of the pointer to the graph). So the walk must look up from the block and record for the method: two things that one field, state method, does today.

## 8. State
Both parts are written, over 211 with suffix-type, control-words, wide-operands, address-row and called-pointer: `apply_interpreter.py KERNELFOLDER` (interpreter.lm2, layout.lm2), then `apply_translator.py KERNELFOLDER` (walk.lm2, layout.lm2). They go together.

g043 gives 85 compiled. Tests: named_blocks (12 checks, compiled), interpreter_named_blocks (23), five refusals.

THE TRANSLATOR'S PART IS A FIRST SLICE: a block of written numbers, of other blocks, and of signs of C over them. A block that reads a place or calls (`Now: clock()`, `twice: k * 2`) is refused, 15, «a named block that reads a place or calls»: what a method needs of the graph is gathered from the method's own text, and the text of the block is not gone through there. A path to a block, `M\\f + 1`, is the interpreter's only, too. The interpreter does all of these.

The words for `S1: 3 +` differ: the translator «the operation has no right operand», the interpreter «a value that is no number is not interpreted yet».
The question of the block is asked in two places today (Walk expression, Interpreter expression) with one rule in both: to be made one when coder's function comes under the look-up.

PROOF (RP19, macOS, 25 December, over 0e2ced3a1 by the short way, with suffix-type, control-words, wide-operands, address-row, called-pointer and named-blocks): generations equal; the C and text of main by the two tools the same; 196 cases asked, 195 passed. The one, named_blocks, was red by a check of my own, `type(NbS) != type(1)`: `type(…)` of a value that is no Array is not written in the translator at all, with a block or without (`type(2 + 3) != type(1)` is refused by the same words). The check is replaced by one of `sizeof`; the mended test, run alone by generation 3 of the same proof, gives 0, and its twin that wants 84 for 85 gives 1 (the twin by my working build). My first run of the compiled programs, before the proof, was worth nothing: its entry was spoiled by the shell, and the five refusals gave 0 in it too.

## 9. After the proof, 25 December
**Only a plain word names a block** (`blockable`, apply_translator.py): a sign that heads a Frame (`@`) and a door of C (`c.timespec`) are looked up by the same writer, and in the proven form nothing but the limit to numbers kept them from being taken for blocks. Built and run after the change: named_blocks 0, refused_named_block_place refused, a Structure with a field of a block's name 14. NOT proven by generations again.
Seen beside it, by the proven form: a field, a Structure, an input and `sizeof` with the name of a block: 13, 14, 18, 10, as they should.

**What the second slice needs** (tried in a copy with the limit off):
- a call that takes no graph works: `NcN + NcN * 10` 55; a block that names an input of its own group works: 11, and 30 where the graph's cell is changed under a running call (the interpreter says 30 too);
- a call that takes the graph (`Now: Tk\next()`, which counts in Tk) is compiled and FALLS at run: «the graph holds no place for the input n»: the need of the graph is recorded for the block and not for the method that uses it;
- a place of the root (`NaT: NaK * 2`) gives C that does not compile: the place is not gathered for the method.
So the needs met inside a block are to be recorded for the method being written. Until then both stay refused by words.


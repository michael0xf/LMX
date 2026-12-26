# array-places: an Array that is a field of a Structure (mac-opus / texts, begun 26 December 2026; for 222, over 221 when it is on main)

By Opus's order: Array places behind a pointer. What was found before any code, by plain kernel 220 (700447ced0), macOS; the programs are in found/:

| program | asks | 220 answers |
|---|---|---|
| yb1, yb3 | a method of an inner group reads (writes) `xs :[3]int` of its owner, called directly | 11, «the native rows and thunks of the unit are not written»: no word of the cause |
| yc1 | `p\xs[1]`, p :@Box | C that does not build: `p->xs` |
| yc3, yc4 | `(p\xs)[1]`, `(Box\xs)[1]` | C that does not build |
| ya5 | `Box\xs[1]` | refused by words, «this kind of path step is not written yet» |

So it is not of view-methods: the direct call has the same gap, and it comes first.
Cause of the first, as far as seen: the printer of a C signature (`L1EmitDecl\signature_text`) answers nothing for the group, and the thunks stop there (`arena_module_to_int\listed`). I take it to be the hidden formal of the Array, `lm_xs :@[3]int`; the text of the unit was not looked at yet.
Order: (1) words instead of C that does not build; (2) the hidden formal of an Array and the call's own copy of it (LMX_semantics 17.2: the call owns the place, the graph is not written); (3) `S\xs[i]` and `(S\xs)[i]` as reads of the graph; (4) both behind a pointer.

## Shared with coder (26 December, about 06:00)

Mine: an Array as a FIELD of a Structure, `sys.resize(Holder\items, 2)` among it («the field is a declaration that is not one record»), direct and behind a pointer. coder's: the formal and the actual `@[]Model`, `f(@xs)`, `f(xs)`, and `xs[0]\n` through a pointer to an Array in the interpreter; storage, arrays.lm2 and graph_transfer.lm2. My part lies over coder's apply_sys, apply_elem, apply_admit (dev/k3-work/coder): apply_elem changes what an `[]Model` holds.

## Step 1 (26 December, by a kernel of one step over 221 with ../view-methods): a method that takes the Array of an owner

The Array of a field stands finished in the graph (a record of its own TYPE), so nothing has to be built. At run an Array is its header: the hidden formal is `lm_xs :@KernelLmx` (it was `@[3]int`, which the printer of a signature does not know), and the method names it `xs` from its head on, as it does an Array input of its own; where it declares a local of the name, it does not. An active owner hands its own Array; a caller outside hands a copy of the graph's, made at the call (`Arrays\duplicate_source_to_ref_lmx`), behind a pointer that of the Structure the pointer holds. So a store is seen in the call and the graph stays (LMX_semantics 17.2), as for a number.
Seven rows, all right. By words: `context:`; an Array of the graph whose elements are not computed there.
Not asked yet: the interpreter on the same programs; two axes; an Array of texts or of Structures; `\xs[1] := 7`.
Next: `S\xs[i]`, `(S\xs)[i]` and `p\xs[i]` as places.

## Step 2 (26 December): the interpreter

Asked the same programs, it had one fault: a store into the owner's Array by a method called from outside went into the graph for good, where a number's does not. An Array was left out of the working places that a call takes at its entry (`started`), and of the list of names behind it, for its name in the text is `xs[`. Both mended: twelve programs, all right (interpreter_array_places). It reads and stores `Box\xs[i]`, `(Box\xs)[i]`, `p\xs[i]` and `(\xs)[i]` as it stands; the compiled road does not yet.

## Step 3 (26 December): the elements by a path, compiled

`S\xs[i]`, `(S\xs)[i]`, `p\xs[i]`, `(p\xs)[i]`, `(\xs)[i]`: one method (`state_slot_text_to_int_array\element`), asked for every node before its other writings; the header is read in the slot of the field, `((cast: (@T) ((cast: (@KernelLmx) read(S, k, ..)))\storage))[i]`, and the same text is read, stored into and addressed. Eight rows, all right by a kernel of one step. Kernel 221 wrote C that does not build for four of them.
By words: an Array of several axes that is a field; an index of more than one number.

## Step 4 (26 December): no copy where nothing writes, and `length(xs)`

A call from outside gets a copy only where the program could change the Array while the call runs. `read_only` asks the whole program once for a name: no store into an element of an Array of that name, no address of one, the name alone nowhere but under `length`. Then the header of the graph is handed, and no memory is taken for the call. The question is by the NAME, so another Array of the same name that is written costs the copy, never the answer. In a unit of the program only its own cells are looked at. An interpreted text that changes the graph while compiled code of such a method runs is not seen by the question. The interpreter copies always.
Found on the way: the hidden formal had one `@` too many (`KernelLmx **`, right only by the casts), and `length(xs)` in such a method fell at run; both mended.
Twenty rows, all right by a kernel of one step.

Laid over today's parts too (26 December, 09:40): ../view-methods, ../block-values, ../front-observer, ../signature-call, then this: no anchor is lost, the 44 rows of the four parts are right by a kernel of one step. Still over 221: to be proven over 222, with haiku/bare-step (va_y3, va_y4 are taken here, by the letter of Opus).

## Step 5 (26 December): an index on a field that is a pointer to numbers

`State: line :@char 0`, `State\line[0] := 0` (the probe of Astra-2, b67ecc33af, docs/com.mtk.map/validation/native/probes/linefield.lm2; Opus: Mix lives by this form). It is no Array: the element is counted from the address the field holds now, `(((cast: (@@char) read(S, k, ..)))[0])[i]`. Read, stored into, `+=`, its address, behind a pointer `p\nums[1]`, and in a method that fills the field. Pointers to numbers and characters under any number of `@`; a pointer to a Structure keeps its own writings. On 221 all five were refused by words.
The interpreter read and stored it already; the address of an element that a path reaches, `@(State\nums[2])`, `@(Box\xs[1])`, was refused by words and is written now.
Six rows more, twenty-six in all.

## Step 6 (26 December): the length of an Array that a path reaches

`length(Grid\columns)` was the length of GRID, a wrong number in silence, on 221 and 222 alike (haiku; the book's s2922: 22 for 36). Behind a pointer 221 refused and steps 1 to 5 of this very part gave the wrong number too: found by asking, not by the rows. Now the header of the Array itself is measured: `S\xs`, `(S\xs)`, `p\xs`, `\xs`, of a fixed and of a dynamic Array, in a Structure inside another. The length of a field that is a number, or a pointer to numbers, is refused by words. The interpreter refused all of these and measures them now. s2922: 1, 0, 36, 35. Seven rows, thirty-three in all.
`parent(S\xs)` is refused by words, as before.

## Over 222 (80b4601155)
Laid after ../front-observer and ../signature-call; generations equal (RP51, macOS, C f37e7e8bf5fca331), the 44 rows of the three parts right.

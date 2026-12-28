# The bridge `FxKernel` for partial's pilot: a page of names (fable_pc, 25 December 2026; D, mine; nothing run)

Asked by Opus. Read: Astra's inventory docs/spec/patterns/LMX_Fn_Receivers/validation/bridge/README.md and
validation/coverage/README.md (9d68cefa09), her probe word.lmx; finder's FXKERNEL-CANDIDATES.tsv (five rows);
src/kernel_contracts.lmx (head), src/generic_functions.lmx (`FxPartial`); html/LMX_semantics.en.md :733,
:947-958, :1816-1818, :2380-2393; the head of kernel/graph_put.lm2; my pages CALL-THROUGH-A-FIELD and
LANGUAGE-METHODS-BY-NAME. NOT read: the kernel methods named below beyond their first lines and comments —
each «K» is a candidate to be confirmed by whoever writes it, and I say so where it matters.

## What the bridge is

`FxKernel` is the library's own door: nineteen signatures declared in src/kernel_contracts.lmx («INTERNAL
INTERFACES TO THE EXISTING KERNEL, NOT IMPLEMENTED KERNEL BODIES»), and one more, `attemptAccepted`. Its BODIES
are written once, in L2, as one module of the kernel's own tree. Each body is a few lines over what the kernel
already has. No method of the kernel is renamed for it, no second engine is written, and nothing in it is a
public name of `sys`.
Three marks: **L** — writable today in LMX over forms Astra measured on both roads (`length`, `parent`, a cell by
its number, `type(value)`, a store through `target :@[]int` and `:@[]@`); **K** — the kernel does it today under
another name; **N** — truly new, with one sentence of what it must do and what it returns.

## The names

| Name | Mark | What answers it |
| --- | --- | --- |
| `signature` | K + L | A method's value to its node: K, the table of rows read backwards — the look-up mac-opus writes for the call through a field and for `sys.toLmx`. The node to its owner, the owner's cells by number: L. Which cell is a declaration, its TYPE and roles, `return:`, `throws:`: K (`Builder\arena_place_declared_to_ref_lmx\head`, the walk's «inputs of a group as the header of its functions writes them», walk.lm2 :8914; interpreter.lm2 :806). The name of a cell: K (`Names\arena_slot\lookup`; the book :2380, «Slot-address name lookup and name registration are ordinary kernel methods written in LMX. A graph path reaches each method»). The record it returns is an ordinary Structure of the frame made by the body's own lines. |
| `normalizeType` | L + K | A typed value: L (`type(value)`, measured). A written TYPE token to its canonical description: K, what the kernel's reader of a declaration's TYPE does (types.lm2, the canonical intern, :1926). |
| `signatureData` | K to confirm, else N | Real DATA declarations from TypeRefs, a result and labels. Candidate: kernel/graph_put.lm2, the commands that put a cell with its name and TYPE into a Structure being made (the seed's builder). If it does not serve at run: the one new thing of the five — make a named declaration cell of a given TYPE with no value in a new Structure; returns that Structure. |
| `frameSlot` | K (interpreted) | interpreter.lm2 :98 knows the place a slot declared in a frame. «Supplied or not» is the mask of inputs left out, which a call already carries. Partial's own path does not call it (Astra's trace); not in the pilot. |
| `callable` | L over two works in hand | A new Structure with the DATA made above, the CODE read by `sys.fromLmx`, its state fields and parents (`sys.changeParent`, `merge`). It is an ordinary graph-only method: the interpreter runs it. Compiled code that calls it is refused by words until `sys.compile(@S)` and `endturn` (mended 27 December: «the bridge of CALL-THROUGH-A-FIELD» was withdrawn on 26 December, compiled code does not call the interpreter). Waits for fifth's copy/merge and mac-opus's field call; nothing else new. |
| `currentCall`, `prepare`, `enter`, `releaseCall`, `attempt` | K | The base form `call(code := @C, args := @A)` (:947-956) seen from inside. They are asked by the CODE the library generates, which is graph-only and runs in the interpreter, so the frame is the interpreter's (interpreter.lm2 :7297, «ONE ACTIVATION»). A call of a compiled method with a ready vector of actuals: `Calls\row_thunks_count_actuals_result_failure_graph\call`. |
| `raise` | K, one small gap | The interpreter delivers a failure by its name; Astra's probe shows it does not yet take the name from a VALUE (`throw: name()` with `name :[]char`). That is the gap. |
| `acceptsRequirement` | K | The admission (`Admission\arena_into_from_to_int\admitted`) as a pure observation; it is `satisfies`, which mac writes now. |
| `arrayRead`, `arrayWrite` | L | Measured: `target[index] := value` through `target :@[]int` changes the caller's Array on both roads; through `:@[]@` it replaces the reference. |
| `arrayInfo` | L + K | `type`, `length`, `sys.descriptor`; the element's TYPE and density from the descriptor: K (arrays.lm2). |
| `arrayAdmit` | K, part N | The admission returns a number today; the contract wants the PREPARED record. The conversion exists (the table of conversions); returning its result as a record is the new part. |
| `fieldNames` | K | `Names\arena_slot\lookup` by owner and number. `sys.name(x)` is not it and must not become it: by the book (:2385) it returns the bytes of a WRITTEN identifier, which is what Astra's probe got. |
| `renameFields` | K, and a clash to settle | `Names\arena_slot_record\rename`. But the contract asks to rename «only the chosen cells of a copy, keeping shared targets», and the author ruled on 25 December that a name goes with the RECORD, not the slot: two cells that share one record cannot bear two names. Not partial's path; when its turn comes the library's line is brought to his ruling, not the kernel to the line. |
| `operandDepthContext`, `attemptAccepted` | — | Not partial's; after the pilot. |

So of partial's five, none needs a new mechanism of the kernel; `signatureData` is the one to confirm.

## What the pilot meets first, outside the bridge (from Astra's trace of s2607/02a)

1. `prefix := (4)` handed to a reference input (`@: operation prefix`) arrives as the number 4 — in C `4` or
   `((void *)4)`; no record builds the prefix. A fault of the translator: for a reference input the receiving
   contract keeps the supplied anonymous Structure whole (7.6.2, 7.7); the library reads `length(prefix)`. Both
   roads must hand the Structure of one cell.
2. `@(Calculator\value)` handed as `operation :@` and read as a node: the question of the node and the machine
   address, already with mac-opus.
3. The translation of partial's path did not end in 65 s and then said «no memory for the list of places». A
   number for speed's circle; the pilot cannot be judged while one program takes a minute to translate.
4. `FxArity`, declared in partial's `throws`, is not in the `throws` of the book's `Probe\run`, and the tool
   refuses (11). By :1816 «Unhandled declared failures propagate through matching `throws` contracts» the tool is
   right — and then none of the book's programs that call `partial` bare could translate. NOT ruled: a count first
   (finder): of the 53 book programs with a catalogue name, how many declare or catch a failure of the operation
   they call. If the author's examples never do, his examples and :1816 disagree, and that is a question for him.

## Astra's three proposals

1. **Sources stay in src/, laid at the build into one module, a bare name found last after own and connected
   names — yes. The name `LMXFn` — no.** The author: packages are not named with a capital letter; and by his rule
   of 25 December the FILE names the root. The library already has its word: its public group is `fun:`
   (src/public.lmx; API.md calls it the group of the kernel's source descriptions). So the laid module is
   `fun.lm2`, the wrapper `fun:` goes as it went from the bindings, and the explicit path is `fun.const\partial`.
   Laying many files into one is what the tool already does for the kernel's own tree, and the library «belongs to
   the current kernel» (CORE_FUNCTIONS.md); the sources are not rewritten. The choice of a family by
   PublishedFamilies: by the pilot.
2. **The standing rows of signs read at the build from the library's texts, no registrations at a start, a
   program's own registrations left to it — yes.** A row is data: the sign, the sides of its template, the
   operation. The grouper turns the writing into the ordinary call of the operation by that row; an adapter object
   is needed only where the operand form is taken as a VALUE, and is made then. To be confirmed against
   public_operands.lmx by the pilot: that its 209 rows carry nothing but those three facts.
3. **Three profiles deferred (`uncurry`, `replaceFirst`, `replace`), the other eight with constant rows — yes.**
   Their needs are forms others already write: an automatic TYPE for `identity`; a whole record handed without
   being read for `record`; two unexecuted forms in one frame for `iterateUntilStop` — section 7.7, which examples
   writes now.

## Corrections of the same evening to «What the pilot meets first»

**Point 1 was wrong, and is replaced.** `prefix := (4)` is `prefix := 4`: the book :603 (24 December, 4ac0f05d7d,
written from the author's ruling) «Parentheses around one expression do not change it», and his word of that day
that a library's method follows the general rules («Библиотечные методы в <package>.* надо оставить по общим
правилам»). The receiving place decides only what a SQUARE group becomes («для входа @: это массив @ с узлом»). So
a prefix of one is written `[4]`; the translator is right to hand a number for `(4)`. The book's own line :2833,
`partial(F, prefix := (5))`, is of 14 December (3ac52c2933), older than the rule, and becomes `[5]` — the sister
of the old example he found himself on 24 December («баг конечно нашли в старом примере»). A consequence of two
rulings of his, drawn by Opus and me; he is told.
Count over the pushed programs (26 calls in 22): 21 with ONE expression in round brackets — `(5)`×7, `(x)`×4,
`(2)`×3, `(@v)`×2, `(4)`×2, `(90)`, `(120)`, `(1)` — take square brackets; 5 with several stay; the empty `()`
stays. The library's own tests: two more `(5)`. s2823/04a shows the gain: `prefix := @v` hands v itself as the
prefix, `[@v]` a prefix of one pointer.
Still a fault: the same actual to the same `void *prefix` is written two ways (`4` and `((void *)4)`). What an
integer given to a `@` input is — the table of admission, not read by me; by the author's «адрес это адрес» no
address is taken implicitly, so a refusal or a raw address.

**Point 4 is closed: the tool is right, the programs are completed.** finder,
dev/k3-work/finder/CATALOGUE-THROWS-IN-BOOKS.tsv (b59020c0c5): none of the book's 63 `lmx` blocks calls a
catalogue name — they stand only in prose — so no two texts of the author disagree. The rule is whole (:1797
«Sharing a list neither inherits a handler nor removes the caller's obligations … a rethrow or an uncovered path
does [propagate]»; :1799 `throws: copy(@(sys.resize\throws))`; :1816). Of the 53 programs 6 declare all (s0739,
`throws: copy(@(slice\throws))`), 7 call operations with no list, 40 — all 22 of partial among them — declare and
catch nothing: they get `throws: copy(@(partial\throws))` in `Probe\run`. For the pilot: the bare name must also
head a path — `partial\throws` is `FxPartial\partial\throws`, through the constant field, statically (an addition
to section 6 of LANGUAGE-METHODS-BY-NAME-20261225.md).

## The correction of point 1 is NOT drawn by us: put to the author (later the same evening)

I called the book's `partial(F, prefix := (5))` «one old line». My search was at fault: it looked at the English
semantics, guide and grammar and at a textbook file that does not exist in English. mac-opus counted before
landing anything (dev/k3-work/texts/html-review/partial-one-argument-places.tsv, by balanced brackets):
`partial(F, (one))` stands in 221 places of 72 files, 109 places of 57 without the json files; beside them
`(2 3)` 21 times and `()` 16; in square brackets not once in html/ or docs/spec. The author's textbook writes it
so (textbook.ru.md :1165 `prefix := (90)`, :1303 `prefix := (figure\turn)`, :1796 `prefix := (selfAddress)`; I
checked the three on the pushed tree). With that number the rule of 24 December was given without the fact
before him, so Opus and I withdraw «a consequence, drawn by us»: ONE question to the author, with the number.
(a) the rule of :603 holds: every one becomes `[5]` — one mechanical pass over 72 files, the examples checked;
(b) a round group of one is kept as a Structure where the receiving place takes a Structure — a rule of the place
`@:` for every method, not of `partial`, and :603 changes with it.
My recommendation: (a). Until he answers nothing is changed anywhere; mac-opus's patch of the four places is held.

## ANSWERED by the author (26 December, my chat, word for word): «1- да поменяй  2 -- все клетки»

To my two questions as they stood before him: «1. Менять ли `partial(F, (5))` на `[5]` в 221 месте ваших книг,
включая учебник (рекомендую да), или оставить `(5)` списком из одного — тогда это исключение для любого входа `@:`.
2. Считает ли `length(@Doc)` комментарии и метки Mix (рекомендую все клетки) или только поля.»
**So for point 1:** `partial(F, (5))` becomes `partial(F, [5])` in all 221 places of 72 files, the textbook
included. Rule :603 holds with no exception: a round group of one is its content; a list of one is written in
square brackets. Only the round group of ONE changes: `(2 3)` (21 places) and `()` (16) stay as written. mac-opus's
held patch (dd3ef4990d) is released and grows to the whole list, html and its source in one patch; the library and
Astra's programs go to Astra-1 through Opus. `prefix := (4)` remains what the corrected point 1 says: the number 4
taken as an address, caught by `satisfies` in the interpreter and L3, unchecked in native L2.
Relayed to Opus (for LMX_blog) and to mac-opus the same hour.

## mac-opus's patch for the two answers: what I said yes to, and what I corrected (26 December)

D, mine. Read: origin/main (semantics en :599-603, :2323, :2339, :2831-2833, :3217-3221; textbook.ru.md :1158-1176,
:1245, :1303-1323, :1796; html/operators/sys.en.md) and his held patch dd3ef4990d. I ran nothing.

- **The brackets: yes.** 96 files, 270 places in html, docs and tests (my 221 with every copy of the same example);
  only the pair of brackets differs; `one` 0 after it, `(2 3)` 21 and `()` 16 unchanged.
- **My error, withdrawn.** I had written that «the English half sentence ends without its full stop». It has the full
  stop in his patch; I had read the line cut at a column. Semantics en :2831 also ends with its full stop on main.
- **What stands of that remark.** The sentence his held patch added after «Local factory fields of the same name do
  not affect the calculation.» goes in with the brackets: the books now show `[5]` beside `(2 3)`, and it is the one
  sentence saying why. The book never refers to a section by a bare `(6.1.3)`; it ends a paragraph with a named
  link (:2323). 6.1.3 has no anchor in either edition; the id `assignment-in-actual` is free. So an anchor above the
  heading, through the source, and «… do not change it. [Assignment within an actual expression](#assignment-in-actual).»
- **The textbook.** :1173 «В квадратных скобках после `prefix :=` лежит число 90» plus one clause of reason, wording
  his: `prefix` takes the prepared values as a list; `(90)` is just 90; a list of one is in square brackets. Needed
  because the textbook shows `[90]`, `[figure\turn]`, `[selfAddress]` beside `(sine cosine)`, `(distance 0)`.
- **`length`: the count only.** «`length(S)` counts everything retained immediately in S: a comment and a Mix mark
  each count as one, as a field does.» His draft said «cell» and «walker» and «tells them apart by the kind of each
  cell». In the book «cell» is the content of a value, an Array's cell or a table's cell, never a position of a
  Structure; «walker» is not in it; and no public page names a query of a node's kind (sys.en.md has none; :3221 says
  only that a method «may ignore Mix-marked nodes»). The kernel's walkers see the kind; what a program's method
  writes to skip a comment is NOT ruled. finder counts how the author's libraries do it
  (dev/k3-work/finder/LENGTH-WALKS-20261226.tsv, asked 26 Dec); I rule after the count.

**Open, mine:** how a program's method tells a comment or a Mix mark from a field when it walks by `length`.

**finder's count is in (LENGTH-WALKS-20261226.tsv, a46c72c168), and what I ruled by it.** D, mine. Read: the table,
docs/com.mtk.map/http/network/share/policy.lm2 :1-40, lmx-dev/libraries/door/door.lm2 :48-62,
docs/com.mtk.map/src/storage.lmx :88-104, kernel printer.lm2 :12-24. I ran nothing.
- 195 loops to `length(...)`. All that tell a comment from a field (18: 15 in lmx-dev/libraries, 3 in docs/com.mtk.map
  written by Astra-2 on 26 Dec) do it by the kernel's own record: `Graph\cell_asked\fill(arena slots + i @cell)` and
  `cell\kind` against `Printer\field\comment / frame / mark / string_mark / skip` (printer.lm2 :12 literal 1, :13 skip
  2, :14 comment 3, :17 square 6, :18 mark 7, :19 string_mark 8, :24 frame 13). The interpreter skips the same kinds
  itself (interpreter.lm2 :985, :1006, :4616, :5585, :5686). finder's fourth «Mix» place, storage.lmx :96, is the map
  page's own field `kind`: not a distinction of comments.
- The author's own LMX code never tells them apart: 0 of 104 loops in LMX_Fn_Receivers, none in the books' examples;
  no walked Structure found that really holds a comment or a Mix mark (finder could not confirm one by reading).
- The loops confirm «все клетки» from the other side: they run to `length(node)` over `slots + i` and skip a comment
  by `continue`, which is right only when `length` counts it. An index and `length` go over the same storage.
- **Ruled:** the book gets the count sentence alone. No public page speaks of «the kind» until a program can write
  such a query. **Open, mine, asked of nobody:** a public query of a node's kind for a program in LMX; no program
  needs it today. If one does, I bring the author the two answers with that program.

**My wording «a query of a node's kind» corrected (26 Dec, after the author asked «а какие виды узлов, о чем ты?»).**
There are no «kinds of node» in the language and none stored in the graph. The 16 values of `Printer\field`
(printer.lm2 :10-26: atom, literal, skip, comment, record, group, square, mark, string_mark, disabled_group,
disabled_square, disabled_mark, depth, frame, declaration, composite) are COMPUTED by `Graph\cell_asked` from
ordinary facts of the cell, its name, TYPE and family (graph.lm2 :103-140): a comment is a record of characters
named `#`; a Mix mark a Structure named `{`; a square one whose name ends with `[`; a group an unnamed Structure; a
frame a named one. So nothing new is owed by the language: what tells a comment or a mark from a field is its name,
and the book already says the lookup of a name by a slot's address is an ordinary kernel method reached by a graph
path (semantics :2383). The open point is therefore NOT «a missing query»; it is only that no row shows a program
asking the name of `S[i]` where `S[i]` is a comment. Read, not run.


## The eighteen members against the language of today (27 December; asked by examples; D, mine; nothing run)

examples' table: `dev/k3-work/examples/library-files/FXKERNEL.md` (ba5025ed1), four questions. Read: that table;
`src/kernel_contracts.lmx` whole; the callers in `adapter_frames.lmx:186-228`, `generic_functions.lmx:150-178`,
`generic_runtime.lmx:96-116`; the book 7.2.2, 7.7, 10.3, 15.2.4, 17.5; the rows of this page. The marks of 25
December stand; this section answers which members are no kernel work at all.

**1. An element of an Array whose element TYPE is known only at run (`arrayRead` 161 names, `arrayWrite` 82).**
In the language already. The index is one operation over the Array's descriptor: «An L3 element pointer holds a
reference to the array descriptor and an explicit index»; «Index brackets and an explicit call of the exact method
`` `[]` `` share preparation and select the same operation». So the two bodies are LMX, in the bridge module:
`source[index]`, `@source[index]`, `target[index] := value`, with two branches by `dense` from `arrayInfo` — an
Array of `@` gives the stored address, a dense one a fresh record of the value, as the contract (:155) says. No
kernel method stands under these two names.
What the kernel owes is the form itself on the compiled road: an index through a place whose Array is known only at
run is not written there. It is the family of plan item 37 (a step found at run: section 65 of WALK-NOTES gave the
entry of a Structure; the element of an Array by its descriptor is the next slice), and by the author's word of 26
December such a refusal is for speed, not a principle. examples ran it the same day on the released 225 (five
programs, both roads): none passes on either road, so the kernel owes the interpreter too. The rule and what to
learn on 226 stand in WALK-NOTES-20261222.md, section 65, «completed».
`normalizeType`: of a value, `type(x)`; of a description, the kernel's canonical intern (a TYPE is an address, so
equal descriptions must give one address). K, as on 25 December.

**2. A call with a list of actuals made at run, the failure caught (`attempt`, 137 names).** The form is in the
BOOK and was missed: 7.2.2, `call(@A @C)`, by names `call(args := @A, code := @C)`: «args supplies only the
material used to fill them. Named elements of that material are matched to the target's inputs in the ordinary
way»; «A pointer variable already containing the address is supplied by its value». `attempt` is that form under
`catch:`. It is NOT in the kernel: neither the interpreter nor the walk knows the word, and no acceptance program
writes it (my grep). So nothing is missing from the language; the kernel owes the base form — the interpreter
first; compiled, over the kernel's call with a ready vector
(`Calls\row_thunks_count_actuals_result_failure_graph\call`).
Not found by me in 10.3: a handler for failures whose names come as a list at run. `throw` by a name held in a
value is the small gap of 25 December.

**3. A new method from contract, labels, body and state (`callable`, 21 names).** No new form. 15.2.4: «A generated
callable remains an ordinary owner → DATA → CODE structure with actual parent links and Message-owned state»; the
body comes by `sys.fromLmx` (`FxBuild\make` does so, `generic_functions.lmx:174`), the parents by
`sys.changeParent`, the copies by `copy` and `merge`; the declarations by `signatureData` (K, to confirm).
It has no machine code: «A native implementation is installed by explicit compilation» (15.2.4, 17.5). So:
- it runs in an interpreted Thread; compiled code that calls it is refused by words until `sys.compile(@S)` and
  `endturn` ([decision](../../../docs/DECISIONS.md#native-code-does-not-call-the-interpreter));
- the 21 names are judged on the interpreter's road; their refusal on the compiled road is the rule, not a defect
  of the row;
- a program that reaches `callable` needs a build that holds the interpreter or the translator: both published
  builds do, the developer's `start: compact` product does not and refuses it by words.

**4. The frame of a running call (`currentCall`, `frameSlot`, `prepare`, `enter`, `operandDepthContext`).** No form
of the language gives these, and none should: they are views of the FRAME, and the kernel writes them (K), as
bodies of the bridge over the interpreter's activation. They are legal only in generated CODE (the contract, :93),
which is interpreted. With ready entries only, `prepare` and `enter` are the base form of point 2; what makes them
more is the PLACE entry — a caller's input handed on unevaluated, so that «supplied or not» and a deferred
reception survive an adapter (15.2.1). Not for compiled code now.
`attemptAccepted` (1 name): section 7.7, «Passing a declaration for later execution», a form received unexecuted
and run by its receiver; examples wrote those forms and says whether gate AE01 asks more.

**Two members leave the library (D; his library, so he is told; neither changes a rule).**
- `releaseCall` (2 calls). A prepared call is service state of the activation that prepared it, and the contract's
  own rule releases such state «on its exits» (kernel-implementation, «Scoped service tables»). Nowhere else does a
  program free a frame by hand. Whoever writes `prepare` confirms that the kernel can tie it to that exit; if not,
  the line stays.
- `renameFields` (2 calls, 1 name): it asks two names for cells that share one record, against «a name goes with
  the record» (25 December). The library's line is brought to that ruling when its turn comes.

**In LMX in the bridge, with no kernel method under the name:** `arrayRead`, `arrayWrite`, `acceptsRequirement`
(`satisfies`), `attempt`, `callable`, `normalizeType` of a value, `attemptAccepted`.
**By the kernel:** `signature` (its analysed part), `signatureData`, `fieldNames`, `raise` by a value,
`arrayAdmit`, the intern of `normalizeType`, the descriptor's part of `arrayInfo`, and the frame group.

**The order, by the names that wait:** the index through a reference to an Array known at run (161 and 82), the
base form `call` with `catch:` (137), `signature` (139) and `satisfies` (88), then the callables.

**A correction to this section (27 December, later; mac-numbers' run on the released 225, not mine):**
`sys.descriptor` is written on neither road there. In the tree of 226 it is written for a system TYPE on both
roads (fifth, 6d172a92e); the header's addresses and an Array's TYPE are still owed. So `arrayInfo`, which the table of 25 December marks «L + K» by `type`, `length`,
`sys.descriptor`, waits for that form too; `length` and `type` are there. See
ARRAY-LENGTHS-AT-ASSIGNMENT-20261223.md, the last lines.

## 28 December: the two members, restated for mac-opus's split (dev/k3-work/texts/fxkernel/SLICES.md)

After the author's rule of 28 December (a draft is connected and mended, not lost): `renameFields` is not written — the draft
disagrees with «a name goes with the record» (25 December) and is mended when its turn comes, from its two call sites;
until then the name throws `FxKernelFailure`. `releaseCall` is written last, and only if `prepare` cannot be tied to the exit of
the activation that prepared it; otherwise an empty body, so that the library translates unchanged. `operandDepthContext`
(PD01) is needed now, for the Array draft. Told to the author again in one line.

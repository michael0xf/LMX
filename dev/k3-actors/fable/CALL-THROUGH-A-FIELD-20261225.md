# A field that holds the address of a method, called by path: the contract (fable_pc, 25 December 2026; D, mine; nothing run)

For mac-opus, who writes it for both roads; asked by Opus on Astra-2's inventory of the Mix library
(docs/com.mtk.map/src/KERNEL-STATUS.md: 392 methods, 322 such fields). The form: `f :@ @(Other\go)` in a Structure,
then `Model\f(args)`. The kernel refuses it with 15, «A call of a method reached through a path is not written
yet.» (walk.lm2 :18373). It is the author's own form: html/operators/math.en.md :34-60 — `sqrt :@
@(sqrtContext\sqrt)` in `mathExample`, and `mathExample\sqrt(9.0)` returns 3.0 with `NumericDomain` caught by the
caller.

Read: html/LMX_semantics.en.md :452, :478, :915-921, :947-958, :1104-1113, :1186-1191, :1540, :1919, :2981, :3539;
the example above; docs/spec/GENERIC_OPERATIONS.md :340-400; walk.lm2 :18346-18376, :13326, :21389, :21523.
Not read: the 322 fields themselves, the 60 places of `merge(@Model, ())`.

## The rule in the book's words

- «A pointer variable calls its stored target. Two pointers holding the same C address use the same parent,
  however their values were obtained. Copy retains that original target and parent. Merge constructs copied graph
  records with corresponding parent links through its common map. Collecting a method pointer into another
  container does not itself reparent the method.» (:921)
- «Each ordinary form uses C's actual parent … Input declarations still come from C's actual parent» (:951-956);
  a named signature «cannot replace the selected callable's actual DATA» (:915).
- «a single `@` is a void pointer» (:1919); `p :@ @Model` takes the address «without a named-signature match»
  (:2981).
- «A direct call uses a name from the method declaration, a call through a pointer uses a public label» (:1191).
- Compiled L2 «performs no runtime name lookup … or automatic checks» (:1540).

So `Model\f(args)` is one thing: READ the place `f` of the Structure the path reaches, and CALL the method whose
address it holds. A field is a pointer variable that has a path.

## 1. Whence the signature

What is called is the STORED target, with its own inputs, `return` and `throws` (:921, :956). A bare `@` has no
signature of its own.
- The interpreter reads the place when the call is reached and prepares the call from the stored target's actual
  parent. Exact, whatever was stored.
- The translator must write the call when it translates. Its signature is that of the method whose address is
  WRITTEN in the field's declaration — the field's own text, a static step. At run the place is read (one load)
  and the call goes through what it holds; a method stored later is ASSUMED to have the written one's shape. A
  method of another shape stored into a bare `@` and called is the program's error with C's behaviour in native
  L2: no check is added (:1540). The interpreter and L3 find it at the reached call, as the automatic admission
  does, with the implicit `interpreter` failure. (A check in native L2 would need the stored address looked up in
  the table of rows at every call — over the author's ten per cent for a small method.)
- A bare `@` field whose declaration writes no method (`f :@ 0`, a computed value): the translator has no
  signature. Refused at translation by words that name the way out — a named signature, `f :@Sig`. The interpreter
  calls what the place holds.
- `f :@Sig` and `f :Sig`: as today, the labels and the check are the signature's.
- Named actuals through a bare `@`: by :1191 a call through a pointer names its arguments by the public labels of
  a signature, and a bare `@` has none — so positional. NOT ruled yet: if the author's library names arguments in
  such calls, his text decides. A count first (finder): among the calls through these fields in the Mix library
  and in LMX_Fn_Receivers, how many have a named actual.
- Declared failures: the call site handles them by the written target's `throws`, as the author's example does
  (`catch: NumericDomain`).

## 2. Whose DATA the called method reads

Its OWN group's — `sqrtContext` in the example — never the group that holds the field (:921 «Collecting a method
pointer into another container does not itself reparent the method»; :956; :1104 «its inputs belong to its
parent»). The actuals fill the inputs of the target's parent; an input left unfilled is found by the ordinary
rules of THAT method, as in a direct call of it. The holder of the field gives nothing but the place.

## 3. Through a pointer to the model: `x :@Model @Other2`, then `x\f()`

The field of the Structure `x` points at, read when the call is reached (:921). The name `f` and the signature
come from the declared Model (`Model\f`'s written target); the place comes from the candidate, by the rules
already agreed for a pointer to a Structure (STRUCTURE-AND-MODEL-20261225.md: the name from the declared Model,
the index from the candidate, admission by tiers). An instance whose `f` holds another method of that shape is
called through it — this is the author's «экземпляры класса, только у нас "класс" это статический
объект-прототип».

## 4. `merge(@Model, ())`, then `made\f()`

`made` is a new Structure of the frame (the author, 24 and 25 December), and `made\f` is ITS place. What it holds
is decided by merge's one map (:921, 14.3):
- the target lies OUTSIDE the merged sources: the copied place holds the same address — the original method with
  its original parent. `made\f()` is case 1 through another place.
- the target lies INSIDE the model: the map aims the copied place at the COPY of the method, whose parent is the
  copy. `made\f()` then runs the method with the copy's DATA. The interpreter does this as written. For compiled
  code it is the open design already named in THE-START (machine code that takes its places from the Structure it
  is called for, instead of from fixed places of the program) — «not written yet» by words on the compiled road
  until that design is written; not a second mechanism made here.
A count decides how much of the 60 falls on each side (finder): for each such place, whether the field's written
target stands inside the merged model.

## 5. The start

A program with such a call keeps its own start. The place is read in the program's own graph; the method is
reached by its address as any method handed by address is, and what an entry by address takes of the graph is the
taking the walk itself writes for an entry (fifth's rule: the place is excused, not a method by its name). No new
doubt.

## What stays refused on the compiled road, by words, and why

- a target that needs a place of an owner above it — «the address of a method that needs a place of an owner above
  is kept, called or given to C» (walk.lm2 :21523): the existing refusal, the same design as case 4's second half;
- a bare `@` field with no written method (case 1);
- a method of case 4 copied by merge.

## Rows

The author's example as it stands (3.0, and -1.0 for a negative input); the same field stored with another method
of the same shape and called (the stored one answers); an unfilled input of the target taken from the target's own
group while the holder has a field of the same name (the target's wins); `x\f()` through a pointer to the model
with two instances holding different methods; `merge(@Model, ())` with the target outside (called) and inside
(the interpreter answers by the copy's DATA, the translator's words); a bare `@` field with `0` (the translator's
words, the interpreter calls after a store); `f :@Sig` beside it with a named actual. Each by both roads, the
answers equal wherever both answer.

One thing to look at while writing, not ruled here: the walk treats a pointer place whose declaration writes a
method reference as «fixed by the program, a constant as a number is» (:21389). That is right for a place nothing
stores into; a field is a place that may be stored into («Structure and method pointers can be assigned or
nulled», :3539), so the call must read it. If the constant reading is kept anywhere, say where and by what it is
known that no store reaches the place.

## The two counts (finder, dev/k3-work/finder/FIELD-CALLS.tsv, 1845d239d5) and what they settle

**Named actuals — now ruled.** Calls through a field of the bare `@` form whose receiver is the Structure that
declares it: Mix 1 346, of them 37 with a named actual, 1 309 by position; with a variable as receiver (resolved by
the field's name alone, less certain): Mix 97 (3 named), LMX_Fn_Receivers 387 (24 named). The author's own text:
`MapTree\touch(document, position, position, kind := 2, itemId := mark\id)` (anchors.lmx :101),
`MapQuery\range(item\document, item\key, position, position, relation := 3, exclude := item)` (api.lmx :265),
`MapDictionary\refresh(item, before := 1)` (bunch_metadata.lmx :159). So his library does name arguments there, and
the names are those of the method written in the field's declaration.
The rule, which is :1112 with the written target in the signature's role («In a call through a pointer the label
selects a position in the signature. The method receives the value at that position»): through a bare `@` field
the labels are the input names of the method WRITTEN in the field's declaration; a label selects a POSITION; the
stored target receives the value at that position. Both roads map names to positions by the written target — the
interpreter too — so that a method of the same shape and other names stored later gets the same values by both.
Through `:@Sig` the labels are the signature's, as before.

**merge — the «inside» case does not occur.** 140 places of `merge(@Model, ())`: Mix 60 (58, and 2 with two
sources), LMX_Fn_Receivers 80. Merged models that hold a method field: Mix none; LMX_Fn_Receivers 2 — ArrayView
(regex/source.lmx :25, `prepare :@ @(RxArrayPrepare\make)`) and TextView (regex/text.lmx :107) — both targets
OUTSIDE the merged Structure. Targets inside: 0. So the «not written yet» of section 4 costs nothing today.
finder's caution: he looked at a model's own header block only, not at fields that come through chains of merges.
Also from the count: 896 fields are declared with a signature (`:@Sig`, `:Sig`) and none of them is called as
`receiver\name(` in either library.

## What the place holds in a compiled program: the node or the machine address (mac-opus's question, 25 Dec; D, mine)

mac-opus taught the builder's `aimed` to take a method for a bare `@`: the field becomes one record — but it holds
the NODE of the graph, while `k :@ @(Box\go\of)` in compiled code is the MACHINE address; before a store the two
differ, after `Box\held := k` they are equal, and a compiled call through the place would jump into the graph. His
proposal: before any code of the program runs, each such field gets the machine address of the method written
there; a method without machine code keeps its node (the interpreter calls both kinds); `sys.toLmx` prints the
address back as the written path by the table of rows.
Ruled: yes in substance — one written expression gives one kind of value — and it is the author's THIRD condition
rather than the fourth: «a target later in the text is completed at the end of the build, before any code runs»;
in a product with machine code the completed value of a record that aims at a method is its machine entry.
Changed: done in the build's own completion step (where `aimed` and `owed` are completed), not as lines of the
translator at the program's start — it then holds for every graph that is built (also a text read later by
`sys.fromLmx`), it is not an «initializer» (the author, 15 December: the graph is built once, no call writes it),
and it costs the same: one look-up in the table of rows a field, once.
Asked, because the step is not safe without it: a COMPILED call through such a place while it holds a NODE — a
method read from text at run with no machine code yet, stored where compiled code calls (the first example of the
language's page). Never a jump: the compiled call tests the kind of the word first — two comparisons with the
bounds of the rows' machine entries, no search; a node goes to the interpreter by the existing bridge, or to words
where the bridge does not serve the shape yet. The cost as a number (the author's ten per cent).
Rows added: the field printed back as its written path and built again to an equal graph; `Box\held = k` true
before any store; a method read at run, stored into the field, called by compiled code; the field in a document
read by `sys.fromLmx` after the start.

**mac-opus's correction of the test, accepted (the same evening).** «No node lies inside the range of the rows'
entries» holds; «outside is a node» does not — an address from c.dlsym, code made while the program runs and a
function of C lie outside too, and the interpreter's signed call already calls them. So: inside — two comparisons
and the call; outside — the arena of the running Thread is asked whether it holds the address; a node goes to the
interpreter, anything else is called as code (C's behaviour if it is none). Only the words outside pay the search.
The completion stands where the fact is known: at the laying of the arena's table `native` ({row N}), after the
graph is built and before any code runs — not inside `aimed`, which runs earlier. The tool lays no such rows for a
program it translates, so the walk still meets the node with its written path. To check before writing: what an
own start lays of that table; a row by own_judge for a field in a product that starts by its own text. His page:
dev/k3-work/texts/field-call/README.md.

**27 December, section 1 (mine).** The clause «a method stored later is ASSUMED to have the written one's shape …
no check is added» is withdrawn with slice S2 of WALK-NOTES-20261222.md, section 69: the value of a field is the
address of the method's Structure, and the compiled call compares it with the written method's Structure (then the
direct call) or finds the other Structure's entry once by the table, its shape checked. Until S2 is laid the kernel
works as this page says.

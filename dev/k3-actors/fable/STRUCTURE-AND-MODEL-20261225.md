# A Structure and its Model: the design for item 29 (fable_pc, 25 December 2026; for Opus and coder)

Asked by Opus. **Second text of the same day.** The first was written from the book and finder's page only. I then
opened the code and found dev/k3-work/sonnet/POINTER-TO-STRUCTURE.md (22 December), which holds an agreement of
mine that the first text did not know: it called the carrier of an escaping view «not decided». It was decided.
What changed is marked «CORRECTED». I ran nothing. Everything that is not a quoted sentence is D (mine).

Read: finder's dev/k3-work/finder/MODELS-20261225.md; html/LMX_semantics.en.md 9.1.2-9.1.4 with example T01;
walk.lm2 :964-965 (the invariant), :998-1012 (`state_layout_to_int\differs`), :4589-4598 (the route into `@Model`),
:4896-4920 (`state_admission_to_int\admits`), :1259-1275 (`state_model_to_ref_lmx\of_type`); interpreter.lm2
:1384-1397; the programs e093 and e086; sonnet's page.

## The sentences that decide

- 9.1.2: «In LMX the structural model specifies field names and types. `Consumer` determines which fields it needs
  to read, write or call. The candidate supplies their actual values and locations. The fields may appear in
  different orders in the model and the candidate.»
- the same: «Matching retains the actual candidate field addresses. Reads, writes and `@` then use those addresses
  without another name lookup.»
- 9.1 (:1432): «A successful `satisfies` preserves the value's actual type. The receiving variable keeps its declared
  type.»
- 9.2.1: «Structures with those fields and compatible types fit the same Consumer regardless of their other fields or
  Structure name.»
- 9.1.4: «Compiled L2 | No subsequent automatic `satisfies` call. User code invokes it explicitly.»
- T01: `view :@CoordinateModel @Scrambled` — «`view` receives the address of `Scrambled`»; 4797, then 9797.
- The author, 25 December: «Есть кадр и есть граф»; compiled code keeps what it bound until an explicit compilation
  at `endturn`.

## What the kernel does today (read in the code)

walk.lm2 :964: «a place of requirement `@Model` holds the address of the target's header, `@KernelLmx` in the unit,
and the invariant of the place is that the target has Model's own layout: `p\n` is then the Model's index». The
route into such a place asks `differs(required, pointee) = 0` (:4598); `admits` asks that the Model of the value's
TYPE be the place's Model (:4915). That is the «first step» of the page of 22 December, built as agreed.

## Agreed on 22 December (sonnet's page) and still standing

- The correspondence is the ADDRESSES of the fields, found once at the admission, held by the receiving PLACE, not
  by the pointer value: a local keeps them as hidden locals, a formal receives them as hidden formals, «as a method
  receives the places of its owners». The pointer stays one word; equality stays equality of headers.
- WHICH fields: those the consumer uses, and for a formal that is handed on also those the callees use, a least
  fixed point over recursion, computed in its own step before the hidden addresses are written.
- A pointer whose target cannot be told at translation (out of the graph, out of a call): «not written yet» in
  native L2.

## The design: one fact a place, two rules

**The fact.** For the translator every place of requirement `@M` has a CANDIDATE, a Structure: `M` itself where
nothing more is known (a formal, a graph field, a result, a local declared with no Structure's address), or the
Structure whose address a local was DECLARED with (`view :@CoordinateModel @Scrambled` — the candidate is
`Scrambled`). It is a fact of the translation, like the TYPE of a place; nothing of it exists at run. It is both of
the book's types at once: «preserves the value's actual type» is the candidate, «the receiving variable keeps its
declared type» is `M`.

**Rule 1, an access `p\f`** (a read, a write, a call, an `@`): `f` must be a field of `M` — the declared requirement
says which names may be used — and a field of the candidate with the same TYPE; the index written is the
CANDIDATE's. A store's refusal «the record has no value» looks at the candidate's field: in T01 the Model's `x :int`
has none and `Scrambled\x` has 4. A missing field is refused at the access that asks for it, by its name, 11. Only
what the method uses is asked for: the book's Consumer rule, with no pass of its own.

**Rule 2, an admission** of a value into a place of requirement `@M'` (a declaration's value, an assignment, an
actual, a result, a store into a graph place). The value's candidate `C` is the Structure of `@S`, or the candidate
of the place it is read from. Then, in this order:
- **Tier 0:** `C` has `M'`'s own layout. Today's road, today's C.
- **Tier 1:** every field of `M'` stands in `C` at the same index with the same name and TYPE, and `C` has more
  after them. The address may go into any place; that place's candidate is `M'`.
- **Tier 2:** otherwise, where the receiving place is a LOCAL AT ITS OWN DECLARATION: admitted, and the local's
  candidate is `C`. (T01, `pointer_other`.)
- **Tier 3:** otherwise — the general step of 22 December (hidden addresses held by the place). Until it is
  written: «not written yet», 15, by words that name the place and say why.

CORRECTED: the first text asked of a tier-2 view that «every assignment in the method names one Structure and the
place is never handed on» — a fact of the whole method, which a walk of one pass does not have when it meets the
first access. The binding at the DECLARATION needs no such fact: no access stands before it, also in a loop. What
follows is rule 2 again, one admission at a time: a later `view := @Other` into a bound local is tier 3 unless it
is `C` again or 0; `f(view)` is the admission of `C` into the formal's Model — tiers 0 and 1 pass, the rest is
tier 3.

A hint for who writes it, to be judged in the code (I have not read the declaration's road, walk.lm2 about
:7700-7975): the bound local may simply carry the TYPE `@C` in the walk, with `M` kept as the list of names it may
use. Then the index by the place's TYPE and the check of a hand-on are the code that exists.

## Opus's six points

1. **Where the matched addresses live.** In tiers 0-2 nowhere at run: they are constants of the translation, the
   candidate's indices. In tier 3 they are records of the frame — hidden locals and hidden formals — as agreed on
   22 December. The pointer is one address in every tier: «`view` receives the address of `Scrambled`» stays
   literally true, and comparison, `length`, `type@`, `parent` answer for the candidate. CORRECTED: the first text
   named two carriers (a pointer of two words; a record of the frame in the Model's layout that the pointer would
   point at) and chose neither. Both are worse than the agreed one, which changes neither the pointer nor a reader.
2. **Where the match is made.** At translation, at each admission, by rule 2. For the run nothing remains in
   tiers 0-2 («Compiled L2 | No subsequent automatic `satisfies` call»).
3. **The used fields.** In tiers 0-2 they are checked one by one as the walk writes each access. CORRECTED: for
   tier 3 they ARE a gathered set, and of the same kind as the needs the walk gathers for a call — a least fixed
   point over the callees, as agreed on 22 December. My sentence to Opus «not the table of needs» holds for the
   first slices only.
4. **The equal layout.** Tier 0 is asked first and is the comparison the walk makes today. In tier 3 a method gets
   hidden formals for a `@M` formal only where some admission into that formal is of tier 3; every other method
   keeps its C. Proof for each slice: the kernel's ready C byte-equal.
5. **`satisfies` as a value.** A later slice on the same matcher: a constant where candidate and requirement are
   known to the translator; two arguments ask all of `M`'s fields by name in any order, extra ones allowed; three
   ask the fields the Consumer uses, which needs the gathered set of point 3.
6. **The slices.**
   - 1a. Tier 2. Cases, each by both ways: T01/e093 — 4797, the second call 9797, `Scrambled\x` 9, `extra` 91;
     `pointer_other` — 0, with a row at last and its two comments made one; a field the Model has and the
     candidate lacks — 11 by its name; a field the candidate has and the Model lacks (`view\extra`) — 11; a
     bound local handed to a method — 15 by words; a bound local assigned another Structure — 15; `model_input`
     and `pointer_path_other_refused` as they are (the second with words that say «the field's TYPE differs»).
     The kernel's ready C byte-equal.
   - 1b. Tier 1, AFTER the inventory below.
   - 2. Signatures by position (9.1.2 last paragraph, 7.5).
   - 3. `satisfies` as a value, static.
   - 4. Tier 3.

## A condition of tier 1 that the first text missed

Tier 1 weakens the invariant of every `@M` place from «the target has Model's own layout» to «Model's fields stand
at Model's indices, and more may follow». A reader of one field by its index does not feel it. A consumer that
leaned on the equal COUNT does: a Structure assigned whole through the pointer, a copy into an element of an Array
of Structures held by value (walk.lm2 :1368-1402), anything that walks «all the fields» by the Model's count. Such
a consumer would silently take the first `k` fields of a longer candidate, against «preserves the value's actual
type». So before tier 1 lets an address escape: the list of every consumer of that invariant and what each reads of
the target (one field by index; the count; all the fields; the storage whole). Asked of finder. For each that leans
on the count: it takes the count from the target's header at run, or it refuses a tier-1 candidate.

**The list is in: dev/k3-work/finder/MODEL-READS-20261225.tsv (f65788981), 47 calls. The condition is met today.**
- Through a `@M` pointer the walk reads ONE FIELD BY INDEX (`pointed_field`, walk.lm2 :19819, :19834; the index is
  taken at :20933-20941 by a scan of the place's Model for the name) or only the address and the TYPE (all 28 calls
  of `of_type`, the 6 of `admits`).
- The consumers that read the count or all the fields — the whole assignment (:1687), the copy into an element
  (:1346, :1380), the duplicate (:2813) — take two DECLARED Structures or elements, never a `@M` pointer (:1398 «takes
  a declared Structure or another element»); and their copy at run (arrays.lm2 :416-437) goes to the shorter of the
  two lengths read from the headers, so it cannot run past either.
So tier 1 lets nothing read a longer candidate wrongly. The rule for whoever writes a NEW consumer of a whole target
through a `@M` pointer: the count comes from the target's header at run, never from the Model.
What the list also shows for tier 2: `pointed_field` finds the index, and checks «a field with no value behind a
pointer», in the Structure it is handed as the place's Model. Handed the CANDIDATE there, it writes the candidate's
index and looks at the candidate's field — rule 1 as it stands, in the code that exists.

## e086 is not carried by slice 1 (CORRECTED)

The first text counted e086 under tier 1. Its lines are in the ROOT: `priorities_data :@PrioritiesTemplate
@Priorities` is a graph place, and `Priorities` holds a method (`lookup`), so `state_model_to_ref_lmx\of_type`
answers 0 for it today («the Model of a TYPE that is one pointer to a data Structure»; a Structure that holds code
is none). It needs, each a piece of its own: the root form that stops it today («name Priorities in the root of
the file»), a candidate that holds code beside its data, tier 1 for a graph place, and the signature of slice 2 for
`priority_fn`.

## The interpreter

interpreter.lm2 :1395: a path through a pointer steps to the Structure the pointer holds
(`state\stepped_to := (cast: (@KernelLmx) given_place)`). If the next step then selects by NAME in that Structure,
the interpreter gives T01's answer with no new mechanism, and owes only rule 1's check that the name is one of the
declared Model's. I did not read past :1397; the case T01 by the interpreter settles it.

Confirmed by finder (MODEL-READS, point 3): the next step is found by NAME — `based` (:1418-1433) calls
`state_base_step_to_ref_lmx\reached` (:626), then `walked` (:841) calls `state_owner_name_offset_type_to_int\field`
(:1200) on the record of the Structure the pointer holds; no index from the Model is used. What is not yet known:
whether the interpreter's own admission (`differs` at :3097, :3394, :5508) refuses `@Scrambled` into
`:@CoordinateModel` as the walk does; the case T01 by the interpreter shows it, and if it does, rule 2 goes there
too.

## Left open, and why

- **Slot or record in tier 3.** A hidden address may be of the candidate's SLOT or of the RECORD that stood in it;
  they differ only after a raw store into that slot. The measure: `view\x` and `Scrambled\x` written in one
  compiled method read one place, always — T01 itself «tests whether both accesses share a target». So the hidden
  address is whatever the compiled direct path is bound to (by the author's word of 25 December, the slot, until
  an explicit compilation). The page of 22 December read it as the record; to be made one when tier 3 is designed.
- **A field of a compatible but different primitive TYPE** (`x :int` in the Model, `x :long` in the candidate):
  the book allows it by the conversion table; it means a conversion at every access through the view. Not in these
  slices: rule 1 asks the same TYPE.
- **A view out of the graph or out of a call:** «not written yet» in native L2, as agreed on 22 December; the
  interpreter does it by name.
No question to the author follows from this page.

## A method INSIDE the Structure behind the pointer (26 December; asked by mac-opus; D, mine; I ran nothing)

Read: the book :919, :921, :1436, :1503, :3336; walk.lm2 :1500-1535 (`of_type`, `holds_code`), :10106-10108 (the entry
of a method with hidden formals), :21160-21190 (the hidden actuals of a call), :21593 (the refusal for a kept
address); mac-opus's dev/k3-work/texts/field-call/README.md.

The sentences: «The selected occurrence keeps its identity, physical parent and lexical scope regardless of the path
used to reach it or the address of a shared native function» (:919); «Copy retains that original target and parent.
Merge constructs copied graph records with corresponding parent links through its common map» (:921); «The candidate
provides their values and locations in memory» (:1436); «For a callable field, the check covers the arguments, names,
defaults, result and declared failures of that particular call» (:1503); «`copy(@Source)` … creates receiving slots
with the original stored target addresses and parents» (:3336).

**One rule.** `p\addition\add(3 4)` calls the OCCURRENCE that stands at that path in the Structure `p` holds when the
call is reached. The Model gives the name and the check of this call. The occurrence gives the code and the lexical
scope. After merge the occurrence is a copied record whose parent is the copy: the copy's data, by M's shared native
function. After `copy` the slot holds the original method with the original parent: the original's data. So the
places are «of the occurrence's parent», not «of the Structure `p` points at».

**The condition on tiers 0 and 1 for a Structure with code.** A method cell is a cell (it counts in the index); two
method cells are equal only when they are the same written method (the candidate is M, or a Structure the walk knows
as made of M by copy or merge). A candidate with its own method of that name is another layout: tier 2 at a local's
own declaration, tier 3 elsewhere. No new rule of the language: tiers 0 to 2 are where the correspondence is a
constant of the translation, and for a called field that constant is the function. The CANDIDATE may hold code where
the Model holds none (e086; with its data leading it is tier 1), so `holds_code` stops refusing on both sides.

**The compiled road.**
- A local bound at its declaration to a written Structure C: the direct call of C's method as the walk writes it
  today; 11 by the name where C has none or this call does not fit it.
- The candidate is M (an input, a graph field, a result, a local of tier 0 or 1): M's FUNCTION, fixed at translation;
  each hidden place taken from the parent chain of the method's node, which is read through `p` by the Model's
  indices (walk.lm2 :21160 already hands «the address of that place»). Where the walk cannot write that yet: «not
  written yet», 15, by words. Never M's method with M's own places. A method that takes no hidden place and not the
  graph is called directly with no words.
- A written Structure with a body of its own handed to an input or stored at run: tier 3 (the place holds the
  method's entry beside the field addresses); by words until then. The interpreter does it by name.
This is the small form of the design named in THE-START and in COMPILED-CODE («the hidden input is the OWNER»).

Rows asked: a field after a method group through `p`; `f(p :@Box)` calling `p\addition\add()` given `@Box` and two
results of merge (each its own data); the same given a result of `copy` (the original's data); `q :@Box @Other` with
another body, and `@Other` handed to `f` (15 compiled, Other's answer interpreted); a method that needs no owner's
place through an input; a candidate without the method, 11.
Not read by me: how `differs` walks a cell that is a group; whether a hidden formal is the slot's address or the
record's. Sent to mac-opus; the condition on method cells sent to Opus for coder's item 29.

## A fault found by helper's probes: a NESTED Model is admitted unchecked (26 December; his runs on kernels 220 and 221)

Writing process.command\run, helper declared the result's Model and took `result :@Result`, the caller handing the
address of its own Structure. His runs:
- Model at the ROOT of the file: own layout right; the caller's fields in another order, and a field of another TYPE,
  refused by words («a pointer place takes a target of its Model's own layout: this one is not told to be one»).
- Model NESTED in the group of the method: another order accepted and the write went by POSITION; another TYPE
  accepted; an extra field after accepted. Nothing is checked.
In main `Walk\state_layout_to_int\differs` (walk.lm2 :1303-1321) answers 1 for another count and for another name at
a place; so the admission of this actual does not reach it where the Model is nested.
**Ruled:** one admission wherever the Model is declared: 9.1.2 says only «in the declaration `p :@A`, `A` supplies
that description». A fault of the kernel, for coder before new tiers: a silent wrong write. The table does not see
it, since the kernel's own cases with a nested Model (pointer_model, model_input) hand it no Structure of another
shape in a direct compiled call. Rows: own layout, another order, another TYPE, an extra field after; each with the
Model at the root and nested; each with a callee of the program's own and of a package.
**A correction of mine:** I told helper that his extra field passed by tier 1. It passed by this hole. By rule 2 it
is still sound and due; whether a root Model admits it today is to be run.
For the package: `Result` at the root of process.lm2, so that callers are checked today. Texts back to the caller:
`out :[]char ""` in the Model and `result\out := text` passed (the caller read length 5); a pointer field
`out :@[]char 0` filled with `@(Greeting\text)` is refused by «An operator applied to a whole Array is not written
yet». helper's first probe of that form wrote `@Greeting\text`, which by the grammar :745 is `(@Greeting)\text`, the
value.

**helper's whole matrix on 221, in one sentence (the same day):** a direct compiled call admits a Structure into
`p :@Model` by its NAME or identity and never by its layout. A caller of the program's own with the same layout under
another name is refused by words («not told to be one»): too strict, safe. A callee of a package, the caller's
Structure bearing the Model's name: accepted whatever its fields, another order and another TYPE written by
position: unsafe. A nested Model: nothing checked. So item 29's first slice is a mend and no new tier: the admission
of an actual compares LAYOUTS by `differs`, for a Model at the root and nested, for a callee of the program and of a
package (rule 2: tier 0 under any name, :1568; tier 1; the rest by words). Until then process.command\run is usable
only with a caller's Structure named `Result` of the same fields.
For a `[]char` of a length known at run (helper's texts): `text :[]char ""`, `sys.resize(text, n)` (:2140),
`c.memcpy(@text[0], block, n)` (grammar :745, the address of an element), `result\out := text` (11.3, 12.1.3); or
the kernel's maker of a text and `result\out := made@`. Not verified against the tool of 221.

## The carrier of tier 3 is one table; the nine programs of s1430 are tier 2 (26 December; asked by mac-opus; D, mine; I ran nothing)

mac-opus, for mac's form F1 (the programs of dev/k3-work/astra-web/books/s1430): the compiled `p :@Model @Target`
is refused where Target's fields stand in another order or there are more. mac offers A (a new Structure of the
view, so that `p` is no longer the target's address) or B (a search by name at run for a Model that somewhere
admits another layout). mac-opus offers G: the place keeps the target's address and, beside it in the frame, the
address of a table of the field addresses in the Model's order; for a target of the Model's own layout that is its
own `storage`.

Read: the ten programs (01a-05b); the book 9.1.2-9.1.4 (:1435, :1505, :1516); this page; the author's sentence of
26 December for native L2 (COMPILED-CODE-AND-THE-GRAPH-20261224.md): «Там, где Structure известна транслятору,
поиска по именам во время исполнения нет. Шаг по имени через место, Structure которого становится известна только
при исполнении, находит поле один раз, сравнивая адреса имён, и дальше использует найденный адрес.»

**1. All ten programs are tier 2, and tier 2 needs none of A, B, G.** Each is a local at its own declaration with
a written Structure (`view :@Model @Scrambled`, `p :@A @Item`). The translator knows both Structures, so the index
it writes is the candidate's and nothing is added at run: no hidden word, no table, no search. 04a reads only `x`
of a candidate that has no `y` and passes; 01b, 04b and 05b ask for a field the candidate lacks and are refused at
that access by its name; 05a goes two levels down by the candidate's indices at each. This is slice 1a of the plan's
item 29, which names coder: who writes it is Opus's to say, so that it is not written twice.

**2. Where the pointer goes on to another method (tier 3): G.** Not A: `p` must stay the target's address («`view`
receives the address of `Scrambled`»; comparison, `parent`, `length`, `type` answer for the candidate). Not B where
the translator knows the candidate at the admission: the book has the match made once, «Matching retains the actual
candidate field addresses. Reads, writes and `@` then use those addresses without another name lookup», and the
author's sentence forbids the search there. The table IS those retained addresses.
It replaces what was agreed on 22 December in one thing only: one hidden word a place, not one hidden address a
used field. What is held, by whom and when stays (the field addresses, found once at the admission, held by the
place; the pointer one word; equality of headers). The fixed point over the callees is no longer needed for the
carrier. The hidden word is a hidden formal of the kind the walk has (walk.lm2 :10106, :21160).

**Conditions of G.**
- The table holds the addresses of the RECORDS, as they stood at the admission (the book's «actual candidate field
  addresses»; :1516 «The address mapping refers to particular fields. It does not track graph changes»). For a
  target of the Model's own layout it is the target's table as it stood then; a growth that moves that table is
  not followed (:3374 «Raw L2 storage addresses retain relocation limits»). This closes «slot or record» above:
  the record.
- Which Models get the word: those for which some admission in the translated unit has a candidate that is
  neither tier 0 nor tier 1, found in a step before the code is written. Every other Model, and the kernel, give
  the same C byte for byte.
- Who fills it: constants of the translation where the candidate is written; the same table where a place is
  handed on under the same Model; `storage` where the value is read from a place that has no table; the find by
  the addresses of names, once, where the Structure becomes known only at run (the author's sentence: that is
  where B belongs, and it fills the table).
- A place with no table keeps today's invariant (the target has the Model's own layout, or tier 1): a graph field,
  an element of an Array, a result, a place kept over a suspension, an actual of a callee that is not translated
  in this unit or is entered from outside. So a READ out of such a place goes by position, as today. A STORE into
  it of an address whose layout the translator cannot tell to be the Model's own is «not written yet», 15, by
  words that name the place. Without this the store is silent and the next read goes by position into another
  layout: the hole helper found on 26 December. mac-opus's point 2 is this refusal; it stands until the read out
  of such a place is matched by names.
- A candidate that lacks a field of the Model, handed to an input: «not written yet» by words until the set of
  fields the callee and its callees use is gathered (the fixed point of 22 December: it is still what CHECKS such
  a candidate, at translation). An empty entry met at run would be a fault with no words.
- A nested Structure of the candidate in another layout than the Model's nested one: the same words, until the
  table has entries for the inner fields.
- Extra fields of the candidate are not looked at (9.1.1 «Unused fields remain graph data»): mac-opus's point 3.

**A difference that stays, written down:** after a raw store into a slot of the candidate under a live view, the
three roads answer differently: tier 2 reads the slot, a table reads the record it matched, the interpreter finds
by name again. By :1516 the book's answer is the matched record. No row of the acceptance may lean on it.

**Rows for G:** T01 with the view handed to a method that reads and writes `x` and `y` (4797, then 9797); the same
method given `@Model`'s own layout and a tier-1 candidate in one program; the view handed on twice; a store of the
handed pointer into a graph field, 15 by words; a result `:@Model` of it, 15; a candidate without `y`, 15; a
program with no such admission: its C and the kernel's ready C byte-equal.

## 29 December 2026: a place with no candidate is read by the step by name, not refused (coder, slice 1a)

The page's tier 3 says «not written yet» for a place whose candidate the translator cannot know (an Array element, a
graph field, a result). coder asked to read such a place by the general step by name that finds the field once — the
rule the author approved on 26 December, after this page: semantics en :1545 («A step by name through a place whose
Structure becomes known only at runtime finds the field once, by comparing the addresses of the names, and then uses
the address it found») and :1547 (the type compared once; no route — the access fails and names the field and both
types). In the kernel since 230 for `p :@`. **Agreed: it supersedes the refusal of tier 3.** Kept: found once for the
TARGET the place holds (found again when the reference is turned); a field the target lacks fails at that access by
name; position only where an admission proved the Model's layout at translation — the declared `@Model` alone proves
nothing. Nothing run by me.

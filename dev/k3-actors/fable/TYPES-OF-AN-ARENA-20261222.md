# Where a TYPE description lives when Threads run at once (fable_pc, 22 December 2026)

Ordered by Opus, after fifth found that the Reader writes into the arena every Thread reads. Paper only: I ran
nothing. **D** marks a derivation of mine. `H` is `html/LMX_semantics.en.md`, `KI` is
`docs/spec/kernel-implementation.en.md`; kernel lines are those of 871302001.

Read: `kernel/types.lm2:1543-1625` (find and intern), `:1250-1274` (a derived arena), `kernel/ownership.lm2:35-62`
(attach), `kernel/names.lm2:137-163` (names at attach), `kernel/graph_transfer.lm2:246-262`; `H:101`, `:143`, `:221`;
`CORE.md:7`, `:257-260`, `:359`, `:737-745`; `KI:252-262`; the author's words of 18 December in `LMX_blog` (three
entries).

A word first. The kernel calls the arena of the prepared descriptions `canonical`. The documents use «canonical»
for a description, not for an arena. Below it is **the prepared set**.

## 1. The fault

`Types\…\intern` (`types.lm2:1561-1569`) writes every static description that is not there yet into the rows of the
prepared set, from whichever Thread asks. Two Threads that meet a new `:@char` at once both write one list. The
parser only shows it (`tests/parser_parallel` with the Reader ends with 4); every Thread that builds a graph does it.

## 2. The sentences

1. Two kinds, the author, 18 December (`CORE.md:741-745`): «An operator that changes a graph of its own is not
   `independent: immutable`: it lives only in the arena of the L3 Thread that uses it, or in another L3 Thread,
   which is then never called directly. An `independent: immutable` operator cannot change its graph, and every L3
   Thread may use it at the same time.»
2. One description per context, not per process (`H:101`): «Equivalent requirements **in one context** share an
   immutable descriptor.»
3. The border between contexts is written already (`H:143`): «Within one context, references retain ordinary
   ownership and lifetime. Restoration in another context finds or creates shared canonical type descriptions and
   relocates the references to them.»
4. Attach (`KI:259-262`): «Within a common canonical type context, `lmx_arena_attach` transfers donor chunks without
   moving records or TypeRefs and retains type-metadata ownership after the donor is released. … A different
   context/process restores the complete descriptions and relocates their references; it cannot reuse stale
   addresses. Constant descriptions may use the destination process's common descriptors.»
5. What is prepared (`CORE.md:359`): «The interpreter and translator in separate L3 Threads **prepare** process-wide
   tables for primitive, pointer and Array types. The descriptors used by finished graph records must be available
   before compilation.»
6. What is never process-wide (`H:223`): «`D` itself has no entry in the process-wide type table»; «The
   descriptions of `@D` and `[]D` retain it as their ultimate target.»

## 3. Question (3): which sentence decides

**Sentence 1 decides, and sentences 2–4 say the rest.** A table that every Thread may write is neither of the two
kinds, so it cannot be. What every Thread uses at once must be unchangeable: the prepared set, written before the
Threads that read it run and never after. Anything made later changes a graph, so it «lives only in the arena of
the L3 Thread that uses it».

«Shared across the process» (`CORE.md:7`) is then the second kind: descriptions any Thread may use at the same
time. It does not say «one per process»; the sentence that speaks of one is sentence 2, and it says «in one
context». A TYPE that two Threads both made lives twice in the process and once in each context. The documents
foresee several contexts, since sentences 3 and 4 say what happens at their border.

**D.** Own rows are needed under any reading, by sentence 6: `@D` over a user Structure `D` targets a Structure of
one Thread's arena and cannot stand in a table of the process. So fifth's form adds no mechanism; it uses one for
every description that is not prepared.

## 4. Question (4): the table held by one Thread and asked by post

Allowed by sentence 1, and I do not advise it. It would give one description per process for the descriptions over
primitives, and nothing for those over a user Structure, which stay in own rows by sentence 6: two mechanisms where
one does. Each new `[7]@long` would cost a letter and a wait in the middle of building a graph, so the builder's
work would span turns. The author's «one table in a Thread of its own» of 18 December was said of names, which only
`toLmx` and `fromLmx` need; a TypeRef stands before every value.

## 5. The rule, in one invariant

**A TypeRef points into the prepared set or into the arena that holds the record.** From it:

- **find**: the prepared set, then the arena's own rows; **intern**: where neither has it, a row of the arena's own
  (`roots\type_rows`, which a derived arena has already, empty, `types.lm2:1270`). No call writes the prepared set
  after its preparation. That is fifth's trial.
- An arena stays whole when it travels or outlives its maker: its descriptions are in its own chunks. This is «retains
  type-metadata ownership after the donor is released» with nothing added.
- **Question (1), copy.** Sentence 3: the copy finds or creates the description in the destination and writes that
  address. fifth's proposal is the sentence. A prepared description is kept by address. Descriptions are re-made
  target first (`@@char` after `@char`), since a row is equal only where its target is the same address.

## 6. Question (2): the smallest correct form at attach

The incoming rows join the accepting arena's rows, as the name rows do. The trouble is only an incoming row whose
equal the accepting arena **already has**: then one arena would hold two descriptions of one TYPE, against sentence 2.

The form, in the place where names are done (`ownership.lm2:60`, before the chains are joined):

1. For each incoming own row, oldest first, look for its equal in the accepting arena's own rows, its target taken
   through the pairs found so far. No equal: the row stays and joins. An equal: note the pair (incoming, accepted)
   and drop the row from the incoming list.
2. No pair: nothing else. The attach is what it is today plus one append of a chain. This is the common context of
   sentence 4, and nothing moves.
3. Pairs: every reference to an incoming description of a pair, in the incoming chunks, is replaced by the accepted
   one. Records do not move and keep their addresses; only the references are relocated, which is the «relocates
   their references» of sentence 4.

It differs from names in one thing, and that is the whole cost: a name is reached through the rows of its relation,
so the names' pass is over the incoming rows; a TypeRef stands before every value, so step 3 is a pass over the
incoming **records**. It runs only when a pair exists.

Three conditions on step 3:

- It must reach every reference: the TypeRef at the head of a record, and every pointer slot whose value is the
  address of a paired description (a `:T` cell of the graph, the `target` of another description).
- The pairs are found in the preflight, before anything changes, and the pass allocates nothing, so an attach still
  happens whole or not at all.
- The accepting arena is only read until the pass.

**Not checked by me:** whether the kernel can walk the records of an arena as one stream today. `KI:254` says an
arena is «a single stream of records across its chunks»; the collection (`kernel/collection.lm2`, called at
`turn.lm2:71`) walks from roots and would miss nothing that is ever compared. Whoever writes step 3 says which walk
it uses and shows it reaches pointer slots.

**What makes pairs rare (an optimisation, not a dependency).** The more is prepared, the fewer own rows repeat. The
static descriptions of the running program are known to its translator and could be prepared at the start, before
any second Thread; the imprint's class already «interns every description it holds» (Coder's page, point 4). Not
part of this slice.

## 7. What it means for the parser

The author, 18 December: «если парсер умудряется одновременно и строить сам граф-- это понятно. Я же не запрещал.
Но суть в том что парсеров может быть много запущено одновременно -- тогда наверняка придется отделять их от
построителя графа.» The write fifth found is the builder's (`Builder`, when the root is settled), made inside each
parser. With section 5 a parser that also builds writes only its own arena, so it may stay as it is; what it hands
over meets the accepting arena by section 6. Whether parallel parsers stop before the builder is then a matter of
cost, not of correctness, and no part of this slice.

## 8. Cases, each from a sentence

| # | Case | Result | Sentence |
| --- | --- | --- | --- |
| 1 | `parser_parallel` with the Reader | passes; the head of the prepared rows is the same address before and after | 1 |
| 2 | one arena interns `@char` twice | one address | 2 |
| 3 | two arenas of two Threads intern `@@long` | two addresses, each in its own chunks | 1, 2 |
| 4 | a value of `@@long` copied to an arena that has none | the destination gains one row; the copy's TypeRef is in the destination | 3 |
| 5 | the same, the source arena then released | the copy still reads its TYPE | 3 |
| 6 | attach, the accepting arena has no `@@long` | no record changes; a later intern there answers the incoming row | 4 |
| 7 | attach, the accepting arena has `@@long` and `@char`, the incoming has `@@long` over its own `@char` | after it one row of each; an incoming value's TypeRef equals the accepted address | 2, 4 |
| 8 | `@D` over a Structure `D` of the incoming arena | the row joins; `D` keeps its address; no pair is possible | 6 |

Case 2 is the base self-check «one TypeRef for equal normalized requirements» (`CORE.md:259`); case 7 is its new
half.

## 9. Documents

`docs/spec/LMX_semantics` :491 (both editions) and `KI:259` are aligned in the slice's commit: the prepared
descriptions are found in the process-wide tables, and a description not prepared is found or created in the arena
of the graph that needs it; where the accepting arena already holds an equal description, the references of the
incoming records are relocated to it. `CORE.md:359` keeps «prepare».

`html/LMX_semantics` :221 stays as the author wrote it (the lead's limit, and I agree): «the same mechanism finds
or creates its complete type description» does not say where, so it does not stand against the rule, and the
site's reader needs no more.

**No question for the author from me.** The choice follows from his rule of 18 December and three sentences that
stand; the heavier reading (section 4) is not taken. He is told in my report and can overrule.

## 10. «The same TYPE» across contexts (asked by the lead after fifth's rule for sealed records)

After an attach with a sealed record two descriptions of one TYPE can stand in an arena, and a value read in place
from another arena has a TypeRef of another address. Which operations may then compare by address?

**None may answer «another TYPE» from the addresses alone.** The documents define every one of them by the
requirements, and name the address only as a proof:

- «Reference identity proves the same type; directed compatibility can also admit values of distinct complete types»
  (`docs/spec/LMX_semantics.en.md:2940-2941`). Identity is sufficient, never necessary.
- The documents already have equal requirements at different addresses, and say what applies: «Its description is
  local to the frame, so equal requirements need not have equal TypeRef addresses» (:2827); «`[N]int` with the same
  obtained N | Each execution creates a local description; matching requirements use ordinary admission» (:2870).
- Admission: «A candidate type qualifies when its guarantees imply every requirement of the receiving type» (:512).
- `satisfies` and the choice of a `case` branch for Structures compare contents: «Two independently constructed
  Structures may supply all the same fields required by a consumer. For admission, `satisfies` checks their contents»
  (:493).
- Signatures: «The first two have the same type identity: two ordered int inputs and an int result» (:1758), and
  «the names are not keys of the comparison» (:2105, row C25): identity by what is required.
- Primitives through the conversion table: the author, 30 November 2026, one description is decided by its fields
  and not by the name of a row or the address of a TypeRef.

**D, the form.** One question of the kernel, «the same TYPE»: the same address; else, where neither description is
computed, equal by the key the interner uses (family, bytes, alignment, axes) with the same question asked of their
targets; a computed one goes to ordinary admission as today. The second step is reached only where the addresses
differ, so within one context it costs nothing. Every place of the kernel that now writes `a = b` for two
descriptions to DECIDE (admission of a primitive, the lookup of a conversion, the match of a signature, the
classification by family of a target) asks that question; a place that uses the address as a key of its own table
may keep it. fifth's rule for sealed records is then complete as it is: the two rows are one TYPE to every question.

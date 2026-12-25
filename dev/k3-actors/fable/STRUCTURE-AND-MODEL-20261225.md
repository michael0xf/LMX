# A Structure and its Model: the design for item 29 (fable_pc, 25 December 2026; for Opus and coder)

Asked by Opus. Read by me: finder's dev/k3-work/finder/MODELS-20261225.md (the 28 sentences, the kernel's methods,
the rows, the author's two programs) and html/LMX_semantics.en.md 9.1.2-9.1.3 with example T01. I ran nothing.
Everything below that is not a quoted sentence is D (mine).

## The sentences that decide

- 9.1.2: «In LMX the structural model specifies field names and types. `Consumer` determines which fields it needs
  to read, write or call. The candidate supplies their actual values and locations. The fields may appear in
  different orders in the model and the candidate.»
- the same: «Matching retains the actual candidate field addresses. Reads, writes and `@` then use those addresses
  without another name lookup.»
- the same: «Without the third argument, the receiving description `requirement` itself supplies the requirements
  to check.»
- 9.1 (:1432): «A successful `satisfies` preserves the value's actual type. The receiving variable keeps its declared
  type.»
- 9.2.1: «Structures with those fields and compatible types fit the same Consumer regardless of their other fields or
  Structure name.»
- T01: `view :@CoordinateModel @Scrambled` — «`view` receives the address of `Scrambled`»; the answers 4797, then
  9797 on the second call.
- The author, 25 December: «Есть кадр и есть граф»; compiled code keeps what it bound until an explicit compilation
  at `endturn`.

## The idea in one paragraph

A view is the candidate's own address and nothing beside it. What the book calls matching is, in compiled code, the
ordinary binding of a name to a place, made by the translator where it writes the access: `view\x` is written as the
candidate's field named `x`, not as the Model's first field. No table, no second word in the pointer, no record at
run: the correspondence is in the translation, as every other name is. Where the translator cannot know the
candidate at an access, the pointer may be handed on only if the Model's own positions are right for the candidate.
The interpreter needs nothing new in kind: it selects `view\x` by the name in the Structure the pointer holds.

## 1. Where the matched addresses live

Nowhere at run, in the slices below. The pointer `view :@Model` stays one address, the candidate's. That keeps
«`view` receives the address of `Scrambled`» and «preserves the value's actual type» literally true: the pointer
compares equal to `@Scrambled`, and what it points at is Scrambled with its three fields.

What travels when the view is handed on (an argument, a store into a field, a result): the same one address. It is
admitted there only when a reader that goes by the Model's positions reads the right fields (tier 0 or 1 below);
otherwise that hand-on is «not written yet». A record of the frame that carries the matched addresses is the later
tier 3; it is NOT designed here, see section 7.

## 2. Where the match is made: four tiers at every admission into a place of requirement `@M`

The admission sites are the declaration with a value, the assignment, the argument, the result. At each the
translator knows the candidate's Structure (a link `@C`, or a place whose own requirement names it). It asks, in
this order:

- **Tier 0, equal layout** (`Walk\state_layout_to_int\differs` = 0): today's road, today's C. Every method of the
  kernel lives here and nothing of it changes.
- **Tier 1, the Model is the candidate's beginning:** every field of M stands in C at the same position with the
  same name and TYPE, and C has more after them. A reader by M's positions is right for any Consumer, so the
  pointer may go anywhere a `@M` goes — handed on, stored, returned. No code differs from tier 0 but the admission.
  (e086: `PrioritiesTemplate` {name, return} against `Priorities` {name, return, lookup}.)
- **Tier 2, a view that stays where it was made:** the place is a local of the method, every assignment to it in
  that method names candidates of one Structure, and the place is never handed on as `@M` (not an argument of
  requirement `@M`, not stored into a field, not returned). Then each access `view\f` — a read, a write, a call, an
  `@` — is bound by NAME to the candidate's field `f`, and checked there: present and of the same TYPE. Only the
  fields the method uses are asked for, which is the book's Consumer rule. (T01: `Scrambled` {y, extra, x}.)
- **Tier 3, everything else** — a candidate of another order that escapes, or a place fed from two Structures:
  «not written yet», 15, with words that say which place and why. Today's refusal, narrowed to where it is true.

What remains for the run in tiers 0-2: nothing. A value that comes into a `@M` place FROM a `@M` place is already
admitted. A value from an untyped pointer or an `lmx` into `@M` needs a check at run; that is the explicit
`satisfies`, section 5.

## 3. The «used fields»

Not a pass of their own and not the table of needs. The needs the walk gathers for a call are the owner's places a
method reaches (its hidden inputs); the used fields are the accesses made THROUGH one pointer place. In tier 2 they
are checked one by one as the walk writes each access — «The `satisfies` check follows the accesses the consumer
makes» (9, :1424) — so a missing field is refused at the access that asks for it, by its name, 11. For a hand-on
the Consumer is not seen, and the book gives the rule: the requirement itself supplies the fields — all of M's.

## 4. The equal layout

Tier 0 is asked first and is one comparison the walk already makes. The same C as today is the proof: the kernel's
ready C byte-equal after slice 1.

## 5. `satisfies(candidate, requirement, Consumer)` as a value

A later slice, on the same matcher. With a candidate and a requirement known to the translator it is the constant 1
or 0 («Explicit `satisfies`: Check the stated requirement and return 1 or 0»): two arguments ask all of M's fields
by name, in any order, extra ones allowed; three ask the fields the Consumer uses, which needs the accesses of a
method gathered as a list — the one new walk of this design. The cache of 9.1.3 has nothing to hold for a constant;
it matters for a check made at run on a candidate not known before, and where it is kept is decided with tier 3.

## 6. The slices

1. **Tiers 1 and 2 in the translator; the interpreter by name.** Cases, each by both ways: T01/e093 — 4797, the
   second call 9797, `Scrambled\x` 9, `extra` 91; `pointer_other` (Model {n}, Other {extra, n}) — 0, with a row at
   last; e086's `priorities_data` admitted; `model_input` as it is (a used field missing: 11, named);
   `pointer_field_other` — 11 for the missing field, its comment mended; a tier-2 view handed to a method — 15 by
   words; a local fed from two Structures — 15; `pointer_path_other_refused` (a field of another primitive TYPE)
   stays refused, and its words say «the field's TYPE differs», not «layout». Proof beside the cases: the kernel's
   ready C byte-equal.
2. **Signatures by position** (9.1.2 last paragraph, 7.5): `priority_fn :@PrioritySignature @(Priorities\lookup)`
   — count, order, requirements, result. Separate from models; finder did not search it in full.
3. **`satisfies` as a value**, static.
4. **Tier 3**, after section 7 is answered.
e086 is stopped today one step earlier by «name Priorities in the root of the file»: a missing form of its own.

## 7. What I did not decide, and why

- **Tier 3, the carrier of an escaping view.** Two ways exist and both cost something the book speaks of. A pointer
  of two words (the address and the correspondence) would change every `@M` place, and the kernel's ready C,
  translated once, cannot take it. A record of the frame in the Model's layout that holds the candidate's field
  addresses («Matching retains the actual candidate field addresses») keeps every reader as it is, but then the
  pointer is no longer the candidate's address: comparison with `@Scrambled`, `length`, `type@` and `parent`
  through it give the view's answers and not the candidate's, against «preserves the value's actual type». I do not
  choose between them without a program of the author's that needs an escaping view of another order; none of his
  two does.
- **A field of a compatible but different primitive TYPE** (`x :int` in the Model, `x :long` in the candidate):
  the book allows it by the conversion table, and it means a conversion at every access through the view. Not in
  slice 1.
- **A raw slot store into the candidate between two accesses.** Tier 2 goes through the candidate's slot each
  time, so it sees the new record; «retains the addresses» read strictly would keep the old one. Under the
  author's rule on mutations this is the program's doing and nothing is built for it.

# A pointer to a data Structure, written (sonnet, 22 December 2026; to fable_pc, ordered by Opus)

## The rule

A place with the requirement `@Model` (a local, a formal, a place through an alias `S :: @Model`, the result of
`(cast: (@Model) x)`) holds the address of the target's header: `@KernelLmx` in the unit, `KernelLmx *` in C. No struct
and no typedef per Structure. `0` is a null pointer of that requirement. Sentences: `html/LMX_semantics.en.md` :461,
:963, :1823; `html/LMX_grammar.en.md` :345.

| Form | What is written |
| --- | --- |
| `a :@Model @x`, `a := @y` | the address of the header of the admitted target |
| `p :@Model` as a formal; an actual `@x`, or a pointer place of the same Model | the same address, nothing copied (:963) |
| `p\n` read | the value of the record that stands for `n` in the target |
| `p\n := v` | a store into that record, as into a named graph field (:2276-2287); a record with no value is refused |
| `p` compared, passed on, stored in a place | the header address alone |

## The question: where `p\n` takes its place from

`docs/spec/LMX_semantics.en.md` :536: a positive check «maps each used model field to a physical candidate field,
possibly at another position … access to those mapped fields performs no further name lookup». `html` :1412: «Matching
retains the actual candidate field addresses. Reads, writes and `@` then use those addresses».

**My answer.** The correspondence is found once, where the value is admitted into the place, and it is held by the
receiving PLACE, not by the pointer value: beside the pointer, one address for each model field that the consumer of
that place uses (`p\n` uses `n`). A local keeps them as hidden locals set at each admission; a formal receives them as
hidden formals, as a method receives the places of its owners; an actual that is itself an `@Model` place hands on the
addresses it keeps. The pointer stays one word, equality stays equality of headers. A later replacement of a slot of
the target (`slots[n] := …`) does not move a retained address, as :1412 says.

**What I cannot answer and ask.** A pointer that comes out of the graph or out of a call (`Holder\model`, a returned
`@Model`) has no admission in the text where the addresses could be found. Is it (a) admitted where it is stored or
returned, and the addresses stored beside it, or (b) «not written yet» in native L2 until the interpreter's map exists?
I would take (b).

## First step, as soon as we agree

The target is `Model` itself or a copy of it: every used field stands at the Model's index, the translator knows it at
each admission, and no address has to be kept beside the pointer (`p\n` is the Model's index in the target's storage).
An admission whose target is another layout, or cannot be told at translation, stays «not written yet» (15) until the
hidden addresses are written. `slots[n] := @record` comes after.

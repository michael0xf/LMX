# `copy` and `merge` in DATA: the slots are the frame's (examples, for mac-opus; 24 December; approved with these terms; code after coder's list)

Ground: LMX_blog/2026-12-24-graph-is-as-written-results-in-the-frame.md («это только кадр»); fable_pc's reading (B): the graph keeps the written cell `copy(@A)` / `merge(@A @B …)`, nothing of the result is put into the graph, hung on the cell or kept beside it. Reads by an explicit path from outside (`Copied\x`) read no field. Builder, graph writer and `sys.toLmx` stay as they are.

## What a method that uses such a Structure as DATA gets

A method of `Copied` (`sum: return: x + y`) has, among the places of its frame, one for each field of the source:

| written | place `x` | value of the place |
| --- | --- | --- |
| `copy(@A)` | alias | the address of the record `A\x` holds: a write is seen by `A`, and the reverse (:3088) |
| `merge(@A @B …)` | own | a fresh record per activation, from the last source that names `x`; a field with no counterpart is added in source order (:3109) |

## One list, one pass (agreed with coder, who writes the list first)

A line of the list: (name, source = a pointer's cell or the slot of a written operator, kind = value | address). Filled at the head of the method, once per activation, by the pass that fills the root's pointer places (`state_root_places_to_int`, walk.lm2 ≈:15491, `state\root_used`). coder's pointer place is kind «value»; mine are kind «address» (copy) and «address of a fresh record» (merge).

## Walk (compiled)

1. A name in the body that no declaration of the method or its owners gives is looked up in the written operator of the owner's body: `copy(@A)` → the fields of `A`; `merge(…)` → the fields of its sources by the rule above. The TYPE is the source declaration's. This lookup is the one new thing; it adds a line to the list, nothing else.
2. The head of the method writes, per line: `T * x = <the address A\x>` for alias, a local and its initial value from the source for own.
3. Every later read and write of `x` is the ordinary use of a place held by address.

## Interpreter

The same list, filled where it fills the root's places for coder's shape: a line gives the frame an entry `x` → record (alias: the source's record; own: a new record). **Not yet read:** where the interpreter does that filling today (fifth's question on coder's page); I will name the method before the code.

## No second mechanism beside the inputs

A line of the list is not an input: no actual fills it and no signature names it. A name NEARER than the Structure's own level (the method's input or local) is taken first. A declaration in the Structure's own body beside the operator (`x :int 9` next to `copy(@A)` where `A` has `x`) is on the SAME level: the bare `x` is ambiguous (14.3.2) — refused 11 in the words used for two declarations, `(i)x` selects. The same for two written operators giving one name.

## Settled by mac-opus (24 December: yes)

- The TYPE of a merge place is the model field's (the first source with the name); a later source giving another TYPE: 15.
- A merge value is read from the source's RECORD at the entry of the method, not from the written text: after `Original\x := 6` a new activation sees 6 where `B` does not replace `x`.
- A source that itself writes `copy` or `merge`, and a field whose initializer is not yet computed: 15.
- Interpreter: its kept name lists are by the cells of the graph (dev/k3-work/texts/kept); names from `copy` are in no cell and belong to the activation — not put into the kept list. Base: f15eab394 with mac-opus's alias, worded, standing (in 201).
- A field that is a method or a Structure: 15 for `merge` (14.3.3 wants the graph copied by one map); for `copy` the source's address is the answer, 15 if not reached.
- Another consumer (`Other\use(Copied)`) and `copy` in CODE (`copied :@ (copy(@Pair))`): 15 now. None of these may give 0 silently or read another field: a row of the table for each refusal.
- An explicit path `Copied\x` from outside (fable_pc): a step to a field the Structure does not physically have, so EXACTLY the status and words that `Original\z` (no `z` declared) gets today; if the two differ, that difference is the finding to report. `Copied\copy` reads the written call as data and is no refusal.

## Cases (fable_pc's ruling, 24 December)

Each activation that uses `Combined` as DATA performs the merge anew from the sources as the graph holds them then; inside ONE activation it is done once and its records are the frame's own. So `sum` returns `x * 100 + y` (a plain `x + y` would give 14 for both and prove nothing), and the store `Original\x := 6` stands inside the activation, between two reads (the row names the line):

| Structure | first read | after the store, same activation | a new call |
| --- | --- | --- | --- |
| `Copied: copy(@Original)` | 508 | 608 | 608 |
| `Combined: merge(@Original @Replacement)` | 509 | 509 | 609 |

The graph printed by `sys.toLmx` is the written text before and after.

# `copy` and `merge` in DATA: the slots are the frame's (examples, for mac-opus; 24 December; no code yet)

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

A line of the list is not an input: no actual fills it and no signature names it. If `x` is also an input or a declaration of the method, that declaration wins and no line is made (the ordinary rule: an own place before the owner's).

## Open, to be answered before the code

- `merge` with a field that is a method or a Structure: is the place its address (graph copied per :3147), or is that left refused for now? I would leave it refused.
- A Structure with `copy(…)` and no method of its own used by another method (`Other\use(Copied)`): the consumer is then the other method's frame. e112/e114 by fable_pc's reading use `Copied`'s own method only; the other consumer is not written first.

Cases (fable_pc): `Copied` with `sum: return: x + y` gives 13, and 14 after `Original\x := 6`; `Combined` gives 14 and still 14; the graph printed by `sys.toLmx` is the written text before and after.

# The builder computes static addresses: the round trip of pointers (coder, for fable_pc; 25 December; no code)

Ground: the author, LMX_blog/2026-12-25-builder-computes-static-addresses.md: the builder MAY compute addresses under four conditions (all steps static; one resolution of names; a later target is completed at the end of the build, before any code, else a refusal by words; the result is an ordinary pointer record).

## What there is (builder.lm2, read over join207)
- `owed`: a declaration `name :@Model 0` whose Model is found by the lexical levels becomes the record `{@Model 0}`.
- `aimed`: a DATA declaration `name :@T @path` whose path reaches ONE Structure of the TYPE T becomes `{@T address}`. A path to a place that is no Structure (`@(Shared\cell)`, `p :@int`) stays as written.
- Names are resolved by the builder's own `upward`/`only`; the translator resolves by its own method (`block_declares`): two resolutions.
- The Writer (mine, given): a record prints `@(…)`; a target later in the printed Structure `@(\B)` from a direct cell; from a nested Structure a refusal by words.

## Order of slices
1. **One resolution** (condition 2): one method `(level, name) → cell`, made of the walk's, with no state of the walk in it; the builder's `upward`/`only` go. Proof: the two refuse and accept the same names on the cases of the table; the C of the kernel unchanged.
2. **A static place of any TYPE** (condition 1): `aimed` takes a path to a place (`@(\cell)`, `@(A\b\c)`, a literal index) and makes `{@int address of the place}`; a step that needs a run value (a non-literal index, a call) keeps the declaration as written. An element of an Array that can be resized: descriptor and index, not an address (fable_pc's point 4) — a slice of its own, refused by words until then.
3. **Later targets** (condition 3): what `owed` does when a name arrives is the place; the builder keeps the unfinished declarations of the pass and finishes them after the last Structure is built, before any code runs; one that never comes: a refusal by words naming the path. Cases: a later name in the same Structure, a cycle A↔B, a name that never comes.
4. **The Writer from a nested Structure**: `@(…)` from a cell of a child of the printed Structure. Its spelling is not decided: your note of this morning («`@(parent(A)\B)` — not seen read and evaluated»): a case first that the Reader and the evaluation give it, else another writing that you name.

## The proof of the whole
store a pointer at run → `sys.toLmx` → `sys.fromLmx` → the read aims at the RESTORED target → a store by name into the restored pointer is taken (the struck point 2 comes back for a declaration that HAS a value) → the second print equals the first.

## Questions
- Q1: slice 1 before slice 2, or may slice 2 stand on the builder's `upward` for a release?
- Q2: a place of a primitive TYPE inside a Structure that `copy` moves: the record's address follows the copy as a Structure's does (the copier maps the Structure, then the offset)? If not, what does `copy` do with `{@int …}`?

## fable_pc read it (25 December): the four slices and the order are accepted

- Q1: slice 1 first; slice 2 does NOT stand on `upward`. The builder runs in every PRODUCT at its start: where it and the translator bind one path to two cells, the code reads one place and the record aims at another, in silence. **The one method is a module that both the walk and the product's builder link**: say in the page where it lives and that a product carries it at its start.
- Q2: `copy` does nothing to the record (:2418, «`copy` preserves target-record addresses»): new slots hold the old addresses. `merge` and the Thread's copier: a place of a primitive TYPE is its own arena record (:330), mapped as any record; merge pulls the target in (:2580), the copier refuses a target outside the copied part by words. Only an element INLINE in an Array's storage has no record: the Array's map plus the position — the separate slice.
- «Static» is a property of the PLACE (17.2, 7.6.2): an explicit path `\cell`, `A\b\c` names the graph's record — static; a BARE name of a primitive sibling in DATA (`p :@int @cell`) names the call's own place — not static, stays as written, filled in the frame; a bare name of a Structure is static (:2268). Slice 2 has one case of each: `@(\cell)` becomes a record; `@cell` stays and two calls get two addresses.
- Slice 2: a target whose TYPE is not admitted: the declaration stays as written, the ordinary refusal at evaluation; no second place that refuses.
- Slice 3: «before any code runs» is «before the builder hands the graph out» (also a `sys.fromLmx` in the middle of a run); a later name that matches two declarations is refused by words (the walk's `hits != 1`).
- Slice 4: a case first; if `parent(A)\B` is not read and evaluated today, tell fable_pc what the Reader answers.
- Proof: add copy_path_stored stays green, and one merge of a Structure that holds such a pointer.
- Cost: slices 2 and 3 add work to every product's start: give speed's call count of a start before and after with each.

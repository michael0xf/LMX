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

# Parser test selection

On 13 December 2026, [the P0 selection](current/expectations.json) contains 1,101 records for 1,043 distinct files, with 933 files in `current` and 110 in `imported`. A total of 1,006 records expect exit code 0 and 95 expect exit code 1. Some files have multiple modes. These counts include trees and diagnostics derived from the grammar. They do not represent a fresh test run.

**Quoted blocks.** Under the [current grammar](../../docs/spec/LMX_grammar.en.md#raw-quotes), the full opening run of N double or N single quotes determines the delimiter length, with 3 ≤ N ≤ 80. Exactly N matching quotes close the block; an internal run of M > N loses one character, leaving M − 1. Any characters are allowed inside, including code 0; internal indentation and newlines do not change outer levels. Historical fixture names `Q_triple_*` and descriptions of their earlier results do not restrict this rule to N = 3. Their sources and goldens are preserved; checking the current contract requires a separate actual run.

Current pending cohorts:

- `current/call_data_revision/pending.json`: structural DATA/CODE replacements and an explicitly retired receiver-specific negative.
- `current/prefix_revision_2026-12-01/pending.json`: complete prefix TYPEs and the structural catch contract.
- `current/imported_revision_2026-12-01/pending.json`: current structural counterparts for imported scenarios, with preserved conditional checks and explicit native dependencies.
- [DATA frames](current/data_frames/pending.json) and [typed context binding](current/dynamic_binding/README.md) have exact source mirrors and pending semantic observations.
- [`../catch_groups/pending.json`](../catch_groups/pending.json): nine additional pending observations for shared catch DATA, three named handlers, ordinary direct/reference calls, failure delivery and no implicit CODE-local capture. This separate cohort supplies no exact P0 output.

Only `::` declares signatures; implementations are named CODE structures with actual parent DATA. Pointer/array type constructors are prefixes in declaration and TYPE roles. Universal references with a genuine value initializer remain valid. Catch DATA is the parent of its named handler CODE. Pure P0 graph tests do not establish runtime type or call semantics.

Obsolete source versions, old lowering trees and their companion receipts have been removed, including historical/imported carriers. [The cleanup map](../syntax_cleanup_2026-12-01/changes.json) records hashes, concrete counterparts and removed-rule reasons. Remaining imported sources and previous-profile goldens are historical inputs, not current semantic authority. Do not restore an obsolete golden to conceal an implementation mismatch.

The integration repository's graph tool may consume the unchanged exact selection with `parser-suite`. This archive now includes `selfbuild` as an explicitly outdated implementation reference. Its parser, source manifests and native ABI are not current semantic authority; an observed result from that implementation cannot silently redefine these expectations. Source lists must be reconciled with the cleanup map before integration. Pending cases enter an exact-output suite only after a current production P0 has been observed and its full output reviewed.

P0 preserves the input graph. [Separate component tests](../primitive_graph/primitive_graph.lm2) inspect the builder output. `PrimitiveGraphCheck\names` checks numeric values and slot names. `PrimitiveGraphCheck\folding` checks the final record after folding. The [December review](../REVIEW_2026-12-02_DRAFTS.md) describes an earlier selection.

Production parser, compiler and runtime for changed sources: **NOT_RUN**. Static source/hash synchronization does not change that status.

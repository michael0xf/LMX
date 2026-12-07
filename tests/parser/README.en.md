# Parser test selection — reviewed 2026-12-02

`current/expectations.json` retains 544 exact historical P0 records for unchanged inputs and holds 18 records whose trees or codes are derived from the grammar and the diagnostic table (H26 and H27; see their authorities). These are expected observations, not a new passing run. Changed inputs and removed lowering rules were taken out of that exact-output selection; no tree or code was taken from a run.

**Quoted blocks.** Under the [current grammar](../../docs/spec/LMX_grammar.en.md#raw-quotes), the full opening run of N double or N single quotes determines the delimiter length, with 3 ≤ N ≤ 80. Exactly N matching quotes close the block; an internal run of M > N loses one character, leaving M − 1. Any characters are allowed inside, including code 0; internal indentation and newlines do not change outer levels. Historical fixture names `Q_triple_*` and descriptions of their earlier results do not restrict this rule to N = 3. Their sources and goldens are preserved; checking the current contract requires a separate actual run.

Current pending cohorts:

- `current/call_data_revision/pending.json`: structural DATA/CODE replacements and an explicitly retired receiver-specific negative.
- `current/prefix_revision_2026-12-01/pending.json`: complete prefix TYPEs and the structural catch contract.
- `current/imported_revision_2026-12-01/pending.json`: current structural counterparts for imported scenarios, with preserved conditional checks and explicit native dependencies.
- `current/data_frames/pending.json` and `current/dynamic_binding/pending.json`: exact canonical source mirrors and pending semantics.
- [`../catch_groups/pending.json`](../catch_groups/pending.json): nine additional pending observations for shared catch DATA, three named handlers, ordinary direct/reference calls, failure delivery and no implicit CODE-local capture. This separate cohort supplies no exact P0 output.

Only `::` declares signatures; implementations are named CODE structures with actual parent DATA. Pointer/array type constructors are prefixes in declaration and TYPE roles. Universal references with a genuine value initializer remain valid. Catch DATA is the parent of its named handler CODE. Pure P0 graph tests do not establish runtime type or call semantics.

Obsolete source versions, old lowering trees and their companion receipts have been removed, including historical/imported carriers. [The cleanup map](../syntax_cleanup_2026-12-01/changes.json) records hashes, concrete counterparts and removed-rule reasons. Remaining imported sources and previous-profile goldens are historical inputs, not current semantic authority. Do not restore an obsolete golden to conceal an implementation mismatch.

The integration repository's graph tool may consume the unchanged exact selection with `parser-suite`. This archive now includes `selfbuild` as an explicitly outdated implementation reference. Its parser, source manifests and native ABI are not current semantic authority; an observed result from that implementation cannot silently redefine these expectations. Source lists must be reconciled with the cleanup map before integration. Pending cases enter an exact-output suite only after a current production P0 has been observed and its full output reviewed.

The 562 records refer to 504 distinct input files (499 current and five explicitly selected imported inputs) and include deliberate rejection cases and multiple modes for one input. A graph-only fixture can also contain an expression such as `copy(Pair)` without being a positive runtime example: P0 records its graph, while expansion/admission are checked later. Their exact incoming bytes and goldens are retained. [The December review](../REVIEW_2026-12-02_DRAFTS.md) separates this evidence from pending source mirrors and native ABI debt. The count was 531 at the 2 December review; 5d2d70c2e (3 December) added one input, 7d2c6538b (4 December, strings part one) added 24 quoted-string inputs, and one whole-file refusal record was added for graph_refused_unclosed.lmx and one refusal record for the imported source of expr_str_fence (7 December). On 7 December (H27), twelve assignment trees were derived from §2.3, three call-form records were added by hand, and invalid_deref_target gained an exit-0 record with a hand-derived tree.

Production parser, compiler and runtime for changed sources: **NOT_RUN**. Static source/hash synchronization does not change that status.

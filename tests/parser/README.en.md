# Parser test selection — 2026-12-01

`current/expectations.json` retains 531 exact historical P0 records for unchanged inputs. These are expected observations, not a new passing run. Changed inputs and removed lowering rules were taken out of that exact-output selection; no new stdout tree or diagnostic was guessed.

Current pending cohorts:

- `current/call_data_revision/pending.json`: structural DATA/CODE replacements and an explicitly retired receiver-specific negative.
- `current/prefix_revision_2026-12-01/pending.json`: complete prefix TYPEs and the structural catch contract.
- `current/imported_revision_2026-12-01/pending.json`: current structural counterparts for imported scenarios, with preserved conditional checks and explicit native dependencies.
- `current/data_frames/pending.json` and `current/dynamic_binding/pending.json`: exact canonical source mirrors and pending semantics.
- [`../catch_groups/pending.json`](../catch_groups/pending.json): nine additional pending observations for shared catch DATA, three named handlers, ordinary direct/reference calls, failure delivery and no implicit CODE-local capture. This separate cohort supplies no exact P0 output.

Only `::` declares signatures; implementations are named CODE structures with actual parent DATA. Pointer/array type constructors are prefixes in declaration and TYPE roles. Universal references with a genuine value initializer remain valid. Catch DATA is the parent of its named handler CODE. Pure P0 graph tests do not establish runtime type or call semantics.

Obsolete source versions, old lowering trees and their companion receipts have been removed, including historical/imported carriers. [The cleanup map](../syntax_cleanup_2026-12-01/changes.json) records hashes, concrete counterparts and removed-rule reasons. Remaining imported sources and previous-profile goldens are historical inputs, not current semantic authority. Do not restore an obsolete golden to conceal an implementation mismatch.

The integration repository's existing graph tool may consume the unchanged exact selection with `parser-suite`. This archive contains documentation and tests; referenced external `selfbuild`, runner tools and `provenance` files are not included. Its source manifests must be updated from the cleanup map when integrating this edition. Pending cases enter an exact-output suite only after the real P0 has been observed and its output reviewed.

Production parser, compiler and runtime for changed sources: **NOT_RUN**. Static source/hash synchronization does not change that status.

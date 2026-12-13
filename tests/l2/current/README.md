# Current L2 source candidates

Revision 2026-12-02. The complete `migration.json` maps all 67 original L2 cases: **47 are current language source candidates**, **15 native scenarios require ABI rebasing**, and **5 former OS refusal rules are retired**. Definitions have real DATA parents and named CODE; signature-only declarations use `::`. Complete pointer/array types precede the declaration colon. Catch contains immediate DATA fields and named handler CODE, with explicit boundary closure where required.

The 15 sources under [`native_pending/`](native_pending/README.md) have status **BLOCKED_CURRENT_ABI**. Their intended conditions, constants, cleanup and return checks remain useful implementation scenarios, but old integer TYPE tags, foreign native fields and root/export protocols do not establish current conformance. The archive includes outdated `selfbuild` reference files; the migration records distinguish them from required current dependencies. Native exported names must eventually be bound to actual CODE paths and current entry signatures.

The 21 pending sources revised in this review have new content-bound revision IDs and exact incoming copies in [`history/array_link_revision_2026-12-02`](../history/array_link_revision_2026-12-02/manifest.json). Whole named Structure/callable arguments use `@`; an ordinary pointer variable keeps its own value. The callable factory uses deep `merge`, because shallow `copy` would not isolate its DATA. Intentional negative controls remain negative.

`assemble_migration.py` combines the three reviewed group maps. `check_migration.py` checks source/hash selection, explicit retirements and NOT_RUN metadata only. Historical TSVs and removed-source hashes are not a current runner selection.

`data_frames/` retains the 12 canonical DATA-reuse examples and 16 pending observations. [Typed context binding](../dynamic_binding/README.md) covers 12 source files and 22 pending observations. The DATA parent declares the inputs. Each call owns its parameters, including those filled from a visible caller value. A lexical reference to an outer variable still denotes that outer place. No implicit dispatch to a child named code or run is introduced.

The separate [`catch_groups` cohort](../../catch_groups/README.md) adds nine pending language observations for common catch DATA and several named CODE handlers. It distinguishes ordinary direct/reference calls from failure delivery and preserves separate CODE locals. Those sources are not silently added to this 67-case migration map or to a production runner.

[`array_pointer_revision`](../../array_pointer_revision/README.md) adds nine new sources and ten pending observations for storage copying, pointer assignment/admission, lmx-link target addressing and the different sharing contracts of `copy`/`merge`. Numeric-address admission has explicit environment prerequisites; no arbitrary process address is dereferenced during static review.

All changed parser, compiler and runtime cases remain **NOT_RUN**. `DATA_FRAGMENT` requires ordinary graph loading and the written explicit CODE call; `R0_CODE` executes the actual root. Missing arguments, unrelated parser errors, crashes and timeouts cannot stand in for a specified refusal.

[`tests/required_actual`](../../required_actual/README.md) adds 16 pending L2 observations for explicit actuals on every call. Defaults, caller visibility, retained DATA and prior recursive invocations do not satisfy required. Ordinary lexical DATA binding without required remains separately covered.

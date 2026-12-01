# Current L2 source candidates

Revision 2026-12-01. The complete `migration.json` maps all 67 incoming L2 cases: **62 have current structural source**, and **5 former OS refusal rules are retired**. Definitions have real DATA parents and named CODE; signature-only declarations use `::`. Complete pointer/array types precede the declaration colon. Catch contains immediate DATA fields and named handler CODE, with explicit boundary closure where required.

Of the 62 sources, 15 live under `native_pending/`. Their original conditions, constants, resource cleanup and return checks are retained. Real C entry/export shapes, separately constructed library instances, arena/thread/scheduler layouts or missing SHA modules are still execution prerequisites. Writing a structural source does not implement those dependencies; each map record says which are needed. Native exported names must be explicitly bound to the selected CODE paths listed in `required_native_exports`.

`assemble_migration.py` combines the three reviewed group maps. `check_migration.py` checks source/hash selection, explicit retirements and NOT_RUN metadata only. Historical TSVs and removed-source hashes are not a current runner selection.

`data_frames/` retains the 12 canonical DATA-reuse examples and 16 pending observations. `../dynamic_binding/` retains the ten canonical binding sources and 18 pending observations. DATA remains the selected CODE's actual parent; normal argument admission overlays retained DATA at any nesting depth, and own CODE locals remain separate. No implicit dispatch to a child named code or run is introduced.

The separate [`catch_groups` cohort](../../catch_groups/README.md) adds nine pending language observations for common catch DATA and several named CODE handlers. It distinguishes ordinary direct/reference calls from failure delivery and preserves separate CODE locals. Those sources are not silently added to this 67-case migration map or to a production runner.

All changed parser, compiler and runtime cases remain **NOT_RUN**. `DATA_FRAGMENT` requires ordinary graph loading and the written explicit CODE call; `R0_CODE` executes the actual root. Missing arguments, unrelated parser errors, crashes and timeouts cannot stand in for a specified refusal.

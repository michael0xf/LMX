# Native integration scenarios awaiting current ABI — repair 2026-12-14

The 15 `.lm2` sources in this directory are selected in
[`other_migration.pending.json`](../other_migration.pending.json) with
**`BLOCKED_CURRENT_ABI`** and `current_language_conformance: NOT_ESTABLISHED`.
They retain concrete integration scenarios and intended assertions, not
current language acceptance or successful execution. Parser/compiler/runtime
statuses remain **NOT_RUN**.

This archive includes `selfbuild` as an explicitly outdated implementation
reference. Each dependency record now separates its required integration path
from any matching file under `selfbuild`. Finding the old filename does not
establish a current callback signature, TYPE representation, allocator record,
library constructor or R0 launch protocol.

The principal unresolved contracts are:

| Sources | Rebase requirement |
| --- | --- |
| `native_closure_values.lm2` | Replace the integer `LMX_TYPE_*`/qualifier encoding with actual current TYPE descriptors and reconcile Array/value layouts and callback exports. Foreign graph-copy functions are not evidence that language `copy` is deep. |
| `call/status_transport.lm2`, `manager/running_values.lm2`, `native_closure_values.lm2` | Replace the old foreign `c.Lmx.native` field installation with the current call-table/native descriptor contract and actual generated entry signatures. |
| `child/reserve_values.lm2`, `settle/values.lm2` | Reconcile arena ownership, private prefixes, child/turn/settle record layouts and ordinary argument delivery. |
| `lib/*.lm2` | Supply actual current per-instance construction, separate-module exports and admission maps; preserve intended signature/qualification refusals. |
| `mail/post_transport.lm2` | Supply current native producer-thread exports and lifetime/join contracts. |
| `timing/values.lm2` | Supply current timing ports and target integer-width ABI. |
| `sha/*.lm2` | Supply the current SHA module callable/signature and an ordinary root driver; historical digest constants are expected data, not new execution evidence. |

All fifteen sources now use current singleton declarations, postfix
dereference, adjacent unary operators and grouped whole-path addresses.
Foreign type aliases remain ABI dependencies, not substitute type descriptors.
Those source changes do not solve the integration requirements. Incoming
pending bytes are identified by the historical manifest and
[`retired_source_files.json`](../../../retired_source_files.json); current
candidates have new source revision IDs. No old receipt is copied to them.

Before promotion, rebase each case against the current normative contracts,
record its actual source role and ordinary R0/setup path, obtain the current
production parser output and build result, and then observe its specified
runtime behavior. A legacy ABI mismatch or unrelated parser failure does not
count as the intended semantic rejection.

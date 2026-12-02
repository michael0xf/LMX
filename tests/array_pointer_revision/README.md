# Array, pointer and lmx-link acceptance scenarios — 2026-12-02

These are new **pending** LMX sources for the author's current contracts in
[the revision map](../../docs/spec/REVISION_2026-12-02_ARRAYS.md). They have no
inherited parser outputs, build receipts or runtime results. `pending.json`
records the exact source bytes, ordinary calls, preconditions and specified
observations. Parser/build/interpreter/native status is **NOT_RUN**.

Each source is an independent DATA fragment. An ordinary running R0 or test
handler must first admit that graph, then make the recorded ordinary call.
The method name is not a host entrypoint. The outdated `selfbuild` is a
reference for implementation work, not a parser or runtime acceptance oracle.

| Source | Specified property |
| --- | --- |
| `001_storage_copy.lmx` | Array assignment preserves destination descriptor, storage, TYPE, length and reserve; target aliases see its writes and source elements remain independent. |
| `002_pointer_store_and_rebind.lmx` | An Array RHS copies into the existing pointed Array; `@other` instead rebinds the pointer. |
| `003_declared_array_exists.lmx` | Fixed, dynamic and zero-length fixed declarations already have instance descriptors. Fixed storage is filled before any element is read; no zero-fill assumption is made. |
| `004_pointer_zero_and_value.lmx` | Ordinary zero-address admission preserves pointer TYPE; explicit dereference writes the int; a bare pointer accepts numeric address 16384 without dereferencing it. |
| `005_numeric_address_admission.lmx` | Numeric RHS is checked as an address. Two controlled address environments distinguish admission from refusal; there is no ordinary portable-run result for this source. |
| `006_link_target_address.lmx` | `@selected` for an lmx-link has the target's address and operates on that Structure, not a second pointer cell. |
| `007_fixed_capacity_refused.lmx` | A fixed Array has no capacity; querying it is an ordinary contract refusal. |
| `008_shape_change_refused.lmx` | Assignment cannot resize an existing Array to accept a different shape. |
| `009_copy_and_merge_targets.lmx` | Shallow `copy` preserves the referenced mutable field; two deep `merge` results have independent fields. |

For case 005, do not dereference arbitrary process memory or manufacture a
PASS by letting the process fault. The admitted scenario requires an actual
live, registered int value at address 16384, valid under the production
allocator/admission rules, with the initial value 42. The refusal scenario
requires that address not satisfy `@int`, and observes the ordinary refusal
before dereference. Until an actual runtime can establish these environments,
both observations remain `PENDING_ADDRESS_ENVIRONMENT`. A mapped plain C int
without the required type/lifetime contract does not meet the precondition.
The old `selfbuild` numeric TYPE-tag ABI does not meet it either.

These observations establish visible outcomes only after execution. Case 004
alone cannot prove that zero uses the same internal conversion-table path as
other addresses; that requirement also needs implementation review. No source
here hard-codes the width or offset of the runtime type prefix.

Negative cases succeed as tests only for their intended ordinary refusal.
Unrelated syntax errors, missing receivers, crashes, timeouts or unsupported
runtime behavior are not passes. New proposed descriptor/axis receivers are
covered as design drafts, not silently treated as installed runtime APIs here.

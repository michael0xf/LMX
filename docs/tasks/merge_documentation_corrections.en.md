# Composition: distinct copy and merge contracts

**Working revision · 14 December 2026.** This task follows the [latest author decisions](../../lmx-dev/redesign/astra/01-LMX-rules.ru.md). The date in its filename records its origin; the previous proposal remains in Git history. Requirements and expected observations below are not a runtime receipt for the repaired implementation. See the [migration report](../MIGRATION_2026-12-14_DRAFTS.ru.md) for checks actually performed.

**Current requirements.** Copy transfers stored addresses, merge rebuilds an admitted graph through its common map, and repeated declarations are legal. Ordinary calls use one selected target and one ordered actual stream; alternative W/E selection is absent.

Copy copies addresses held in storage slots into distinct receiving slots. It does not clone typed records or change target parents. Merge retains model-slot replacement within one operation; the receiving namespace is not an implicit model. Its resulting graph is deeply copied under the shared-map contract below. Independent mutable records can be built explicitly or produced by that admitted merge construction. Arena relocation under the independent/ownership protocol remains a separate operation.

Merge deeply copies the complete used graph, including required referenced values and lexical chains to a zero parent, with one common source-to-copy map across all its admitted sources. Shared targets remain shared within the result, cycles remain cycles, and ordinary references and parent links are redirected through that map. Mutable copied material has distinct storage. Required ancestors do not become extra visible fields. A collector has its own slots and does not become a copied method's DATA merely by receiving its reference. Qualified `independent: immutable` branches retain their original physical references under the existing preflight and lifetime rules; reusable native implementation references retain their terminal implementation role. This graph-copying contract belongs to merge, not copy.

Pass whole named sources with `@Source`. A reached nonoperator lmx, including a computed result, expands by the common sequence mechanism. Anonymous groups stay groups. Source count and result field count remain distinct; no alternative whole/expanded interpretation selects a target.

Distinct same-level variable and Structure declarations are legal. Select an ambiguous occurrence explicitly with `(n)name`; a path uses `S\(n)name`. Repeated execution of one declaration and reuse of active DATA retain their established behavior.

Acceptance must distinguish destination-slot replacement from shared-record mutation, preserve slot-name association, show unchanged parents after copy, verify corresponding copied parents and shared/cyclic graph topology after merge, and check explicit target resolution followed by ordered DATA filling. Host checks are not a runtime receipt.

[Normative composition](../spec/LMX_semantics.en.md#composition) · [current revision](../../lmx-dev/redesign/astra/01-LMX-rules.ru.md) · [storage](../spec/ARRAY_STORAGE.en.md).

# The 18 members of `FxKernel` in the language of today (opus, 27 December 2026)

`FxKernel` is declared nowhere: docs/core_catalog/core/kernel_bridges.lmx lists it as REQUIRED_KERNEL_INTERFACE_NOT_IMPLEMENTED, and the contracts stand in src/kernel_contracts.lmx. Calls are counted over the whole library (mac-finder, CAUSES.md). Book places from CAUSES.md section 3 (mac-finder).

| member | calls | names that reach it | the library wants | the language of today has | verdict | place |
|---|---|---|---|---|---|---|
| `signature` | 128 | 139 | a method's description: `inputTypes`, `resultType`, `hasResult`, `names`, `throws`, `declarations`, `explicitArity` | the graph of a method is an ordinary Structure: its input declarations and `return:` lie in it | a form, except that the description is computed (`explicitArity` by the analysed roles) | LMX_semantics.en.md:142, :499 |
| `arrayWrite` | 30 | 82 | write one element of an Array whose element TYPE is known only at run | `a[i] := v` where the element TYPE is stated at compile time | nothing for the unknown element TYPE | LMX_semantics.en.md:1009; L1_spec_en.md:453 |
| `normalizeType` | 24 | 10 | the canonical TYPE value of a token | `type(x)`, `types(@X)` | a form for a value's TYPE; nothing for a token made at run | LMX_semantics.en.md:301 |
| `frameSlot` | 10 | 6 | one input place of the running call: supplied, ready, value | none | nothing (activation) | — |
| `signatureData` | 8 | 21 | declarations made from inputs, result and labels | graph construction (`merge`) | to be checked | LMX_semantics.en.md:3155 (merge) |
| `acceptsRequirement` | 8 | 88 | 1 or 0: the candidate satisfies the requirement | `satisfies` | a form | LMX_semantics.en.md:178, :301 |
| `enter` | 4 | 20 | call the prepared operation | none | nothing (activation) | — |
| `callable` | 4 | 21 | a new method from contract, labels, body and state | none | nothing | — |
| `attemptAccepted` | 4 | 1 | run a form in the receiving activation (gate AE01) | none | nothing | — |
| `prepare` | 2 | 5 | a call with a list of entries made at run | none | nothing (activation) | — |
| `releaseCall` | 2 | 5 | release the prepared call | none | nothing (activation) | — |
| `attempt` | 2 | 137 | call with a list of actuals made at run, the failure caught: `{ok, value, failure, payload}` | `catch:` for the outcome; a call takes its actuals as written | nothing for the list made at run | LMX_semantics.en.md:2755, :2728 |
| `fieldNames` | 2 | 4 | the names of a Structure's fields | reading the graph | to be checked | LMX_semantics.en.md:440, :1394 |
| `renameFields` | 2 | 1 | new names for chosen fields of a copy | none found yet | to be checked | LMX_semantics.en.md:1394 (names follow the value address) |
| `arrayInfo` | 2 | 162 | `arrayType`, `elementType`, `elementBits`, `dense`, `maxLength` of an Array | `length(a)`, `type(a[0])` | a form for length and element TYPE; `maxLength` nothing | LMX_semantics.en.md:278, :301 |
| `arrayRead` | 2 | 161 | read one element, the element TYPE known only at run | `a[i]` where the element TYPE is stated | nothing for the unknown element TYPE | LMX_semantics.en.md:401 |
| `arrayAdmit` | 2 | 32 | check a value against the element's requirement before the write | `satisfies`; the conversion at an assignment | a form where the TYPE is stated | LMX_semantics.en.md:301 |
| `operandDepthContext` | 2 | 1 | the context of depth-dependent operands of the running call | none | nothing (activation) | — |

`arrayInfo` and `arrayRead` are called twice each but stand under 89 and 87 of the 92 names (every sequence goes through `FxSeqInfo\get` and `FxSeqRead\read`): after `signature`, `arrayWrite` and `normalizeType` alone none of the 92 is free (+arrayInfo 2, +arrayRead 19, +attempt 38, +acceptsRequirement 60, +signatureData, callable, enter 70, +arrayAdmit 82, the rest 92; counted by reachability of methods in the text, not by a compiler).

## Names that need each member without a form

- `frameSlot` (6): curry, uncurry, memoize, recover, trace, asOperand
- `enter` (20): curry, partial, uncurry, flip, compose, memoize, fix, lazy, once, recover, adapter, permute, overload, predicate, guard, trace, contract, allOf, foldr, scanr
- `prepare` (5): uncurry, overload, guard, contract, allOf
- `releaseCall` (5): uncurry, overload, guard, contract, allOf
- `operandDepthContext` (1): asOperand
- `callable` (21): curry, partial, uncurry, flip, compose, memoize, fix, lazy, once, recover, adapter, permute, overload, predicate, guard, trace, contract, allOf, foldr, scanr, asOperand
- `attemptAccepted` (1): iterateUntilStop
- `attempt` (137): curry, apply, partial, uncurry, flip, compose, map, filter, foldl, zipWith, scanl, bind, traverse, memoize, fix, groupBy, lazy, force, once, repeat, runUntil, retryCall, bracket, recover, adapter, permute, overload, predicate, guard, trace, … 107 more
- `arrayRead` (161): signature, ->, curry, partial, uncurry, flip, compose, map, filter, foldl, zip, zipWith, scanl, traverse, memoize, fix, select, omit, reorder, project, transpose, groupBy, lazy, once, repeat, retryCall, bracket, recover, adapter, permute, … 131 more
- `arrayWrite` (82): signature, ->, curry, partial, uncurry, flip, compose, filter, memoize, fix, select, omit, reorder, project, groupBy, lazy, once, bracket, recover, adapter, permute, overload, predicate, guard, trace, contract, slice, reverse, concat, compress, … 52 more
- `normalizeType` (10): ->, curry, partial, memoize, repeat, retryCall, predicate, satisfy, boundaryOf, allOf
- `renameFields` (1): rename

## fable_pc's answer, 27 December (it corrects the verdicts above; the record: dev/k3-actors/fable/FXKERNEL-CONTRACT-PARTIAL-20261225.md, last section)

- `arrayRead`, `arrayWrite`: in the language. An index is one operation on the Array descriptor, so both bodies are written in LMX (two branches by `dense`); the kernel owes the index through a place whose Array is known only at run, on both roads (kernel 228, mac-opus). Probes: ../fxkernel-probes/.
- `attempt`: in the language, book 7.2.2 `call(@A @C)` (`#structural-call`); the kernel knows no `call` on either road. I had missed it.
- `callable`: no new form (15.2.4: an ordinary owner → DATA → CODE structure, `sys.fromLmx`, `sys.changeParent`, `copy`, `merge`); runs in an interpreted Thread.
- `currentCall`, `frameSlot`, `prepare`, `enter`, `operandDepthContext`: views of the running frame; kernel bridge bodies over the interpreter's activation, no language form is due.
- `attemptAccepted`: book 7.7, a declaration passed for later execution.
- `releaseCall` and `renameFields` should leave the library (fable_pc's proposal, told to the author; the source is not changed yet).
- `signature`, `signatureData`, `fieldNames`, `raise` by value, `arrayAdmit`, the canonical TYPE of `normalizeType`, part of `arrayInfo`: the kernel's.


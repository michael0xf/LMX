# The bridge `FxKernel`: who writes which name, and in what order (28 December, by the order of opus)

Drafts, read before anything is written: Astra's docs/spec/patterns/LMX_Fn_Receivers/src/kernel_contracts.lmx (the nineteen signatures and what each must do), KERNEL_REQUIREMENTS.md, SEQUENCES_IMPLEMENTATION.md section 4, validation/bridge/README.md, docs/core_catalog/core/kernel_bridges.lmx. What answers each name in the kernel: fable_pc's dev/k3-actors/fable/FXKERNEL-CONTRACT-PARTIAL-20261225.md with his answer of 27 December (dev/k3-work/examples/library-files/FXKERNEL.md, the last section). Calls and names counted there too.

**Rules.** One module of the kernel's tree, the bodies in L2, a few lines each over what the kernel has. No second engine, no public name of `sys`, no method of the kernel renamed. The library's sources are not changed for the bridge; where a draft differs from the book it goes to fable_pc.

| Slice | Names | Library names that reach them | Who | Beside |
| --- | --- | --- | --- | --- |
| 1 | the module with the group `FxKernel` and all nineteen signatures as Astra wrote them; `fieldNames`; `acceptsRequirement` over `satisfies` | 88 by acceptsRequirement | mac-sonnet | a name whose body is not written yet throws `FxKernelFailure`, which the contract gives for "unresolved", and never answers a made-up value |
| 2 | `arrayInfo`, `arrayAdmit`; `arrayRead`, `arrayWrite` as LMX over the index | 162, 32, 161, 82 | mac-numbers | the index of an Array known only at run is the part `bareindex` of mac-numbers, not on main yet |
| 3 | `signature`, `normalizeType` | 139, 10 | mac-opus | read from the graph of the method, no second description |
| 4 | `attempt`, `raise` | 137 | mac, after his forms of 232 | book 7.2.2, `call(@A @C)`; a failure named by a value is the gap |
| 5 | `currentCall`, `prepare`, `enter`, `frameSlot` | 20 and fewer | mac | views of the interpreter's running frame |
| 6 | `signatureData`, `callable` | 21 | mac-opus with mac-sonnet | after 3; `signatureData` is the one that may be new |
| 7 | `operandDepthContext` | the operators over arrays (FxArrayDepth) | examples, right after slice 2 | the draft: PD01 in kernel_contracts.lmx |
| last | `releaseCall` | 5 | mac | only if the kernel cannot tie a prepared call to the exit of the activation that prepared it; if it can, an empty body, so that the library translates unchanged (fable_pc, 28 December) |
| - | `renameFields` | 1 | nobody | the draft differs from the author's rule of 25 December (a name goes with the record): it throws `FxKernelFailure`; when its turn comes both places of call go to fable_pc |
| - | `attemptAccepted` | 1 | later | |

**Measure of each slice:** the programs of the library that go further than before, by opus's KERNEL-STATUS; and one program for each name, on both roads where the name is for both.

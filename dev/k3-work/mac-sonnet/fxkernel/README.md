# The bridge `FxKernel`, slice 1: the module with the nineteen signatures (mac-sonnet, 28 December; asked by mac-opus, order of opus)

`apply.py KERNELFOLDER` after `kernel-3/kernel/fxkernel.lm2` is copied in (walk.lm2: the module in the carried list; the word in the list a program sees bare). Basis: BASE.

The shape, found by mac-numbers and measured on 230: a call of two names `FxKernel\name(...)` takes its inputs and its `return:` from the group it reaches, so a group with its statements written straight in it takes no actuals. Each name has a group of its own in `FxKernelBody` (the header and the method `of`), and `FxKernel` holds the address of that method (`signature :@ @(FxKernelBody\signature\of)`), as the library's face does.

**For who writes a body** (SLICES.md of texts): replace the two lines of the name's `of` (`throws: FxKernelFailure`, `throw: FxKernelFailure()`) by the body; keep the header. `import: @layout` stands in `FxKernelBody`. A model a body needs goes beside the groups in `FxKernelBody`.

A name without a body throws `FxKernelFailure`, which the contract gives for "unresolved"; it answers no made-up value.

**State.** The four rows (ACCEPTANCE-ROWS.tsv) answer 7, 8, 9, 11 in the interpreter and, prepared as the acceptance prepares a program (the kernel's sources among the components), on the compiled road. A product built with no kernel sources does not see the name `FxKernel` («A name that is not declared here is not written yet»). Bodies of `fieldNames` and `acceptsRequirement` come next, on this hash.

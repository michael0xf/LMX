# fxarray: `FxKernel` arrayInfo, arrayRead, arrayAdmit, arrayWrite

The bodies of the four names over mac-sonnet's module of signatures. Drafts: kernel_contracts.lmx :139-161, SEQUENCES_IMPLEMENTATION.md section 4.
A dense element is read into a record of its own TYPE; admission converts a value into the element's TYPE (else `SequenceElement`); a write copies an admitted value;
an Array of addresses and a Structure give the stored reference itself. An index beyond the length is `ReceiverIndex`.

    python3 -B mac-sonnet/fxkernel/apply.py TREE/lmx-dev/kernel-3 && cp mac-sonnet/fxkernel/kernel-3/kernel/fxkernel.lm2 TREE/lmx-dev/kernel-3/kernel/
    python3 -B fxarray/apply.py TREE

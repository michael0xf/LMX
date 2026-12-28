# The bridge `FxKernel`, the first part for 232 (mac-sonnet, 28 December; asked by mac-opus, order of opus)

One `kernel-3/kernel/fxkernel.lm2` with all nineteen names, and `apply.py KERNELFOLDER` after it is copied in, over clean 230: walk.lm2 (the module in the carried list; the word in the list a program sees bare) and tests/pair.lm2 (one counted rule more). Basis: BASE. The separate `apply.py` of mac-numbers is not laid after this: their four bodies are inside (mac-numbers' own script put them there).

**Bodies.** Written: `fieldNames`, `acceptsRequirement` (mac-sonnet); `arrayInfo`, `arrayRead`, `arrayAdmit`, `arrayWrite` (mac-numbers). The other thirteen throw `FxKernelFailure`, which the contract gives for "unresolved", and before it write their name to stderr (`FxKernel\attempt is not written yet`), so that the next count can say which port to write. No made-up value is answered; the contract and the library's sources are not changed.

**The shape**, found by mac-numbers and measured on 230: a call of two names `FxKernel\name(...)` takes its inputs and its `return:` from the group it reaches, so a group with its statements written straight in it takes no actuals. Each name has a group of its own in `FxKernelBody` (the header and the method `of`), and `FxKernel` holds the address of that method (`signature :@ @(FxKernelBody\signature\of)`), as the library's face does.

**`pair`.** The Builder resolves such an address when the module is read; read again from the text of `sys\toLmx` it is another address of the same method. The comparer now counts two addresses as one where they point to Structures that stand at the same names up to their roots (`addresses_to_the_same_path` in its census).

**What `acceptsRequirement` answers** (the rest is `FxKernelFailure`, not 0): a TYPE description — the same TYPE; a number against a number by the table of conversions; a number against a Structure — 0. A structural model — every named field of the model stands in the candidate by its name and TYPE, any order, extra ones allowed; a `return:` or a method in the model, a Consumer, and a candidate that is not a record of an arena (the address of a C local) are not observed. A missing or malformed requirement is `FxTypeToken`.

**`fieldNames`** answers a Structure of one `@[]char` per physical field, ready for a named field, the record of absence of that TYPE for a field without a name.

**Where it is seen.** A method of the connected library sees `FxKernel` on both roads. A program itself sees it in the interpreter, and on the compiled road only where the kernel's sources stand among its components; this is not the bridge's own rule, it is how a program sees any module of the kernel:

```
Probe:
    return: int
    run:
        return: (cast: (int) Memory\text\measure("abc"))
```
translated by a tool with no kernel sources beside: «the name is not declared Memory»; the interpreter answers 3 (measured on 230). Whose road is right is the lead's to say; nothing of it is changed here.

**Behind the bridge, the first word** (`foldl` through `lmx_library`, compiled road): «A call of a method reached through a path is not written yet. arrayInfo» in `lmx_library\FxSeqInfo\get`, the same for `arrayRead` in `FxSeqRead\read`; the interpreter says «a call of what is not one method of the program is not interpreted yet». `tools/kernel_status.py` pastes the library into the program, where `FxKernel` is not seen on the compiled road: its count moves only when it connects `lmx_library`.

Not in this part: the book pair s0211 (`graph.names(@Numbers)` — the name `Numbers` collides with the kernel's group, mac-opus's fix).

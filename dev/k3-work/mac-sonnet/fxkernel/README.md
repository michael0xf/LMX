# The bridge of the library of receivers: the kernel's package `fx` (mac-sonnet, 28 December; asked by mac-opus, by opus and fable_pc, plan item 53)

`python3 apply.py TREE` over clean 230 (TREE: the root of a checkout). It lays three things and changes nothing in the kernel's own tree:

1. `libraries/fx/fx.lm2` of this folder into `lmx-dev/libraries/fx/`: the package `fx`, at its root the group `FxKernel` with the nineteen signatures of `src/kernel_contracts.lmx`;
2. the one line `import: fx.*` at the head of the library's `src/failures.lmx` (every file that calls `FxKernel\` also takes a list of `FxThrows`, so it is seen by all of them; the 71 entries `FxKernel\…` stay), and the manifest of docs/spec;
3. `tools/lmx_dev/acceptance_by_tool_wsl.sh`: a row's note may name a package and a library together (`packages: fx; library: FOLDER; …`).

**Bodies.** Written: `fieldNames`, `acceptsRequirement` (mac-sonnet); `arrayInfo`, `arrayRead`, `arrayAdmit`, `arrayWrite` (mac-numbers, inside this file: their own `apply.py` is not laid after this). The other thirteen write their name to stderr (`FxKernel\attempt is not written yet`) and throw `FxKernelFailure`, which the contract gives for "unresolved"; no made-up value is answered.

**The shape**, found by mac-numbers and measured on 230: a call of two names `FxKernel\name(...)` takes its inputs and its `return:` from the group it reaches, so a group with its statements written straight in it takes no actuals. Each name has a group of its own in `FxKernelBody` (the header and the method `of`), and `FxKernel` holds the address of that method, as the library's face does.

**What `acceptsRequirement` answers** (the rest is `FxKernelFailure`, not 0): a TYPE description — the same TYPE; a number against a number by the table of conversions; a number against a Structure — 0. A structural model — every named field of the model stands in the candidate by its name and TYPE, any order, extra ones allowed; a `return:` or a method in the model, a Consumer, and a candidate that is not a record of an arena (the address of a C local) are not observed. A missing or malformed requirement is `FxTypeToken`.

**`fieldNames`** answers a Structure of one `@[]char` per physical field, ready for a named field, the record of absence of that TYPE for a field without a name. A program cannot yet read the text of an entry of it by itself (`label :[]char names[1]` has no conversion route for an element of a bare `@`); the row counts the entries.

**Who sees the name.** A program sees `FxKernel` only by `import: fx.*` with `fx` among the packages of its recipe (compiled road). The interpreter still sees it without the import: a leak of the interpreter, which mac-opus mends; the row `fxk_not_imported` asks the compiled road now, the interpreter later. A program that takes the library names `packages: fx` too.

**Rows** (ACCEPTANCE-ROWS.tsv, the 230 tool): nine of eleven answer as written, `fx_array` among them without field-owner-faults. The two with the library (`fx_library_names`, `fx_library_foldl`) are refused; they wait for a call through a face field from a method of the library.

**Behind the bridge.** `foldl` through `lmx_library` says «A call of a method reached through a path is not written yet. arrayInfo» in `lmx_library\FxSeqInfo\get` and the same for `arrayRead` in `FxSeqRead\read` (with the earlier kernel-module form; field-owner-faults does not change it). `tools/kernel_status.py` pastes the library into the program, where a package is not imported: its count moves only when it takes the library by `library:` with `fx`.

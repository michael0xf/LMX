# The bridge of the library of receivers: the kernel's package `fx` (mac-sonnet, 28 December; asked by mac-opus, by opus and fable_pc, plan item 53)

`python3 apply.py TREE` over clean 230 (TREE: the root of a checkout). It lays three things and changes nothing in the kernel's own tree:

1. `libraries/fx/fx.lm2` of this folder into `lmx-dev/libraries/fx/`: the package `fx`, at its root the group `FxKernel` with the nineteen signatures of `src/kernel_contracts.lmx`;
2. the one line `import: fx.*` at the head of the library's `src/failures.lmx` (every file that calls `FxKernel\` also takes a list of `FxThrows`, so it is seen by all of them; the 71 entries `FxKernel\…` stay), and the manifest of docs/spec;
3. `tools/lmx_dev/acceptance_by_tool_wsl.sh`: laid so that a row's note may name a package and a library together (`packages: fx; library: FOLDER; …`). On main the script reads each prefix only at the start of a note (lines 139 and 144), so the combined form works only after this lay, on 232 (`dev/k3-work/mac-haiku/fx-bridge/DRIVER-NOTES.md`).

**Bodies.** Written: `fieldNames`, `acceptsRequirement` (mac-sonnet); `arrayInfo`, `arrayRead`, `arrayAdmit`, `arrayWrite` (mac-numbers, inside this file: their own `apply.py` is not laid after this). The other thirteen write their name to stderr (`FxKernel\attempt is not written yet`) and throw `FxKernelFailure`, which the contract gives for "unresolved"; no made-up value is answered.

**The shape**, found by mac-numbers and measured on 230: a call of two names `FxKernel\name(...)` takes its inputs and its `return:` from the group it reaches, so a group with its statements written straight in it takes no actuals. Each name has a group of its own in `FxKernelBody` (the header and the method `of`), and `FxKernel` holds the address of that method, as the library's face does.

**What `acceptsRequirement` answers** (the rest is `FxKernelFailure`, not 0): a TYPE description — the same TYPE; a number against a number by the table of conversions; a number against a Structure — 0. A structural model — every named field of the model stands in the candidate by its name and TYPE, any order, extra ones allowed; a `return:` or a method in the model, a Consumer, and a candidate that is not a record of an arena (the address of a C local) are not observed. A missing or malformed requirement is `FxTypeToken`.

**`fieldNames`** answers a Structure of one `@[]char` per physical field, ready for a named field, the record of absence of that TYPE for a field without a name. A program cannot yet read the text of an entry of it by itself (`label :[]char names[1]` has no conversion route for an element of a bare `@`); the row counts the entries.

**Who sees the name.** A program sees `FxKernel` only by `import: fx.*` with `fx` among the packages of its recipe (compiled road). The interpreter still sees it without the import: a leak of the interpreter, which mac-opus mends; the row `fxk_not_imported` asks the compiled road now, the interpreter later. A program that takes the library names `packages: fx` too.

**Rows** (ACCEPTANCE-ROWS.tsv, the 230 tool). The eight of the bridge stand in `tests/` (there the program file is itself a package and `import: fx.*` brings the names); the four of the library and of the missing import are ordinary programs in `programs/`, as library rows are.

**Behind the bridge** (`foldl` through `lmx_library`, the package form, compiled road): the bridge itself is in no refusal now. Three remain, each in another's hands:
1. «a call through a field of a method that takes a place of an owner above it fold» — field-owner-faults (mac-opus, in the tree of 231);
2. «A statement that is a bare word is not written yet» for `FxCallFailure` and `FxKernelFailure` in `FxThrows\call` and `FxThrows\kernel` (src/failures.lmx) — examples;
3. «copy of an empty group in code out» in `FxTwo\make` (src/generic_runtime.lmx:29, `out :@ (copy(()))`) — mac-opus.

`graph.names(@Digits)[0]` is refused too: «a step after a call through a field that holds a method».

**`import: K.*` in an ordinary program** brings no name, of `fx` or of another package: `import: parts.*` with `Parser\read()` says «A name that is not declared here is not written yet. Parser», the same file as a package of its own answers 2, and `parts.Parser\read()` answers 2. By a letter the interpreter answers 2 to the first program too. The row `parts_import_program` holds it with its expectation; mac-opus has it for 232.

`tools/kernel_status.py` pastes the library into the program, where a package is not imported: its count moves only when it takes the library by `library:` with `packages: fx`.

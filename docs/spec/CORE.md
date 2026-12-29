# LMX core architecture

**Array assignment and declaration, 2 December 2026.** An Array receives its own instance descriptor in `value` when its place is filled; unused defaults are skipped. There is no `uninit:Array` payload. `A := B` copies admitted elements into A's `storage` and does not alias B. It preserves A's descriptor, `parent` and TypeRef. An A of a fixed length takes a B of exactly that length; an A without a fixed length takes any B and gets its length ([rule of lengths](ARRAY_STORAGE.en.md#array-lengths), 23 December 2026). The checks and the required RHS snapshot precede stores. References are passed as pointers.

If every axis length is specified at creation, storage for the complete fixed extent is allocated immediately; the Array has no capacity and never changes size. A zero extent is still specified. Any unspecified axis makes the Array dynamic; its reserve is proportional to the explicitly specified axes under the allocation policy. Initializer length and `capacity == length` do not turn a dynamic Array into a fixed one. Creating an Array does not promise zero values for unspecified primitive elements.

Static primitive, pointer and Array descriptions are shared across the process. A computed type retains the original structural expression, including its lexical context; each evaluation creates a description in the frame’s local type descriptor. No `[n0]`/`[e0]` name substitution or automatic process-wide interning is applied to that result. Local descriptions are ordinary Structures checked by `satisfies`. A type description remains available while a live value, returned result or admitted native binding needs it. An Array instance appears under the ordinary rules for filling its declared place. A supplied actual replaces the declaration’s own default; an unused default is not executed. A computed type is evaluated in the current frame before storage for that type is materialized. With no actual, available lexical/contextual source or permitted initializer, required filling fails under the common argument rules; writing an Array type alone does not invent a value. An explicit empty Array is a value. A materialized Array has its own `Lmx(parent/length/storage)` in `value`, not an `uninit:Array` payload. Creating a typed pointer description alone does not create its target Array. [TYPE materialization](ARRAY_STORAGE.en.md#type-materialization).

`lmx` is a typed pointer to any LMX Structure; `@` cannot say this, since `@Point` points to a `Point` only and a single `@` is a void pointer. Copying its value preserves the target without creating another `parent/length/storage` header. A **link** is another thing: the mention of a Structure by its name, the atom `Struct`; `@Struct` is the address of that Structure. Address taking follows one rule: `@ptr`, where `ptr :lmx @Struct`, addresses the variable’s place, just as `@p` addresses any other pointer variable. Postfix `@` dereferences, so `@ptr@` returns the pointer stored there. A reached data link retains its target as a group under the common expression rules. `[]lmx` stores such pointers, `[]@` stores raw pointers and `[]int` stores ints directly. [A link and a variable](LMX_semantics.en.md#lmx-link).

Typed pointers to structural data support target field access, indexing and calls. Assignment has its own contract, determined by the actual RHS type. Assigning an address to a pointer uses the existing conversion table and `satisfies` on that address. A numeric RHS is an address candidate: zero passes the same check, bare `@` admits every numeric address, and `p :@int; p := 16384` checks address 16384 for `@int` rather than rejecting its numeric spelling or writing 16384 into the target int. Addresses are stable and the TypeRef before `value` supplies the addressed value’s type. A pointer-valued RHS retains its TYPE. Failed address admission does not trigger a second interpretation as target assignment. When the target-assignment contract consumes an Array value through a pointer to Array, it copies elements into the existing target storage without replacing the descriptor. A bare link used as a value retains its group boundary; `@ptr` supplies the address of the variable’s place; `@Struct` supplies the directly named Structure’s address. [Pointer assignment](../../html/LMX_semantics.en.md#pointer-assignment).

The actual `parent(C)`, including `0`, determines the DATA declarations and argument order. Each invocation owns its formals, CODE locals, control and result, including recursion and calls through references. An explicit actual fills the new formal. For an omitted input the active lexical instance of the same declaration supplies its current value or description, even if the source declaration had no initializer. Otherwise apply the declaration's own data or default, permitted contextual filling and normal uninitialized-state rules. A free lexical name with no declaration in the callee's DATA or CODE denotes its active outer owner's place. A write there is visible immediately. Ordinary frame writes leave the graph unchanged.

Only a declaration operator introduces a variable: `x :int 1` creates the directly named field `x`; `int: a := 1, b := 2` creates a dense `[2]int` group whose fields are reached through `S\int\a` and `S\int\b`. A descriptor variable `T :lmx` permits `arg :T` and grouped `T:` declarations. An ordinary user Structure does not impose its own type on an unknown atom and does not declare variables by that fact alone. The namespace walk still visits declaration groups and modifiers; graph paths preserve the groups that are actually written. Repeated same-level declarations remain separate, and an ambiguous name requires `(i)name`.

`type(x)` returns the declared type from the frame record `{type value}` as an `lmx`. Static primitive, pointer and Array types use shared descriptors; a computed type retains its source expression and obtains a fresh description in the current frame’s local type descriptor. A user Structure is its own type. `type@(p)` follows the entire pointer chain and returns `nil` on a null link. Ordinary generic calls automatically supply the inferred descriptor to `T :lmx`; `arg :T` and `return: T` use that descriptor. `math\(choose(T))\sqrt(x)` computes a pointer to the first admitted direct branch marked by `case`. Structural requirements use `satisfies`; primitives compare their base types. `math\T` is a literal field step. `dispatch(methods, code, args)` selects and calls an implementation and returns its call result.

`type(a b)` produces an ordered group of types. Selectors accept a single value or an LMX Array. One array argument does not create additional path steps: each written computed step returns the pointer used by that step. In `S\(choose(type(a b)))\field`, `choose` is resolved in the current frame and receives the current `S` target implicitly. Multiple explicit steps remain multiple steps. [Branch selection](LMX_semantics.en.md#choose-type-branch)

**Kernel redesign.** The former source tree and implementation notes are preserved in `lmx-dev/old/`. The current documentation repair is described in [the Astra redesign map](../../lmx-dev/redesign/astra/README.md). The historical plan of 6 December below describes architecture obligations, not proof that a new implementation already satisfies them. [Section 0](#kernel-from-scratch) fixes its base contracts, its components and its first build; the order of work is the [work plan](../../work_plan.md). The kernel milestone completes one graph, Message, `satisfies`, the receiving `test`, the primitive conversion table reachable in each Message, and every project script on L3. All builds exclude `third_party` through kernel acceptance. Full runtime SLJIT and the remaining integrations follow. [Kernel acceptance](kernel-implementation.en.md#interpreter-jit-stages) · [Interpreter and JIT](INTERPRETER_AND_NATIVE.md#kernel-before-jit).


**Current extension:** [types, universal sequences, generic patterns, and callable adapters](CORE_SEQUENCES_REGEX.en.md).

This is the architecture map of the kernel. The author maintains the English documents under `html/` himself:
the [semantics](../../html/LMX_semantics.en.md), the
[semantics through examples](../../html/LMX_semantics_guide.en.md) and the
[grammar](../../html/LMX_grammar.en.md) define the language, and `docs/spec` duplicates their information. The
[L2 specification](L2_spec_en.md) and the [kernel implementation contract](kernel-implementation.en.md)
define the detailed machine and kernel contracts. The accepted requirements and supplements are
integrated into these documents.

This map describes the required architecture. Checkpoints, binary hashes and PASS/OPEN receipts of the
former kernel are not evidence about the new one. Acceptance of the documentation and acceptance of a
runtime implementation are recorded separately in [REVIEW_NOTES.md](REVIEW_NOTES.md).

<a id="kernel-from-scratch"></a>
## 0. The kernel is written from scratch (design of 2026-12-06)

By the author's order of 6 December 2026 the kernel is written anew, in a new source tree, directly in the
current semantics. The former kernel is not repaired in place. All of its code is carried over, section by
section, with the changes that make the current semantics hold at once: no definitions of functions or
procedures, no hidden part such as a second graph, one arena stream of `{type value}` records. Every carried
section is rewritten by the rules of the [coding instruction](L2_L3_CODING_INSTRUCTION.md#from-c-scheme).

The current [language rules](../../lmx-dev/redesign/astra/01-LMX-rules.ru.md) supersede conflicting historical assumptions in this plan. Active documentation and tools must use the repaired rules; the archived source tree remains an unchanged snapshot.
The reasons, the account of the removed bootstrap and the decisions that wait for the author are in the
[redesign project](../../design/redesign.md). The order of work is the [work plan](../../work_plan.md).

The kernel builds itself, with generations 2 and 3 equal; this alone does not prove every contract below. Sections 1–10 describe the required architecture.

<a id="base-contracts"></a>
### 0.1 Base contracts that hold from the first build

| # | Contract | Defined in |
| --- | --- | --- |
| 1 | **One graph.** The builder makes one clean graph from the source. The interpreter and the translator read that graph. A running program is the graph and a binary of native methods, and nothing else. | §1, §2.1 · [principles](kernel-implementation.en.md#principles) · [builder and consumers](kernel-implementation.en.md#contract) |
| 2 | **One arena stream of `{type value}` records.** Records of every type lie in one stream. The type of a record is read from the TypeRef that stands before its value; an address never tells a type. | §2.2 · [value records](kernel-implementation.en.md#value-record) · [arena](kernel-implementation.en.md#arena) |
| 3 | **One call mechanism.** A callable is an ordinary Structure. The DATA of a call is the actual parent of the called Structure, and `return` in that DATA describes the result. The handlers of `catch` are called the same way. The kernel has no definitions of functions or procedures and no separate data parameter, neither in the language it accepts nor in its own sources. | §3 · [structural call](../../html/LMX_semantics.en.md#structural-call) · [DATA frames](../../html/LMX_semantics.en.md#retained-data-frame) · [catch](../../html/LMX_semantics.en.md#catch-common-model) · [what is withdrawn](../../html/LMX_semantics.en.md#removed-builtins) |
| 4 | **One parser, one grouper, one reading of a TYPE.** P0 reads the square brackets as written structure. One semantic grouper serves every consumer of an Expression. A TYPE is read the same way at every place. | §1, §5 · [grammar](../../html/LMX_grammar.en.md) · [grouping](EXPRESSION_ALGORITHM.md#single-parser-and-grouper) · [type forms](TYPE_DECLARATION_FORMS.md) |
| 5 | **Names are canonical strings.** A name lives in the table `{address → name}`; the address is the address of the slot. There are no numeric codes of names or of operations. | [names](kernel-implementation.en.md#names) · [tables](kernel-implementation.en.md#tables) |
| 6 | **The Lmx header is flat:** `parent`, `length`, `storage`. Native descriptors and the reserve of a dynamic Array live in arena tables found by address. The compiler adds nothing to a compiled Structure. | §2.3 · [Lmx](kernel-implementation.en.md#lmx) · [native](kernel-implementation.en.md#native) |
| 7 | **Sizes come from counts.** Fields, formals, methods, paths and depths have no fixed limit. The number of axes of an Array is [bounded by `size_t`](ARRAY_STORAGE.en.md#array-limits). | [obligation K09 of the plan reference](../../work_plan.md#clean-gate) |
| 8 | **The sources are L2 and L3.** L1 and C are generated. C declarations are printed by receivers from records written in LMX. | [L2 machine contract](L2_spec_en.md#lowlevel-abi) · [§0.5](#c-declarations) |
| 9 | **One owner of memory and one root.** One logical arena belongs to a Message. R0 is the root of the launched text, which an actor under the supervising stub runs once: it has no DATA and no user arguments, the parameters of the launch come in [the first Message](kernel-implementation.en.md#launch-and-exit) to the actor that runs it, and the pointer to the graph is its local. The text is a Message to the interpreter and no actor; the actor that runs it is an actor like any other, only the stub that starts it is different. The first build has this owner and this root in their smallest form; mail, scheduling, saving of a Thread and collection extend them and replace nothing. | §7 · [program entry](../../html/LMX_semantics.en.md#root-entry) · [arena](kernel-implementation.en.md#arena) |

The [first build](#first-build) must demonstrate the author's five conditions of 18 November 2026.
Parse once. Build one clean graph. Each Lmx node is an array of void pointers with source-defined `parent`
and `length` and its reserve in an arena table. A running program consists of the graph and native methods
in the binary. Nodes have no native field. The graph pointer is local to the root method R0.

<a id="never-in-kernel"></a>
### 0.2 What the new kernel never contains

The [audit of former representations](kernel-implementation.en.md#audit) lists the carriers below. In the former
kernel they were to be removed. In the new kernel they are never written. Only the carrier itself is not carried
over: the code that worked through it is carried onto the mechanism that replaces it
([replacements](L2_L3_CODING_INSTRUCTION.md#carrier-replacements)).

- Numeric identifier codes and tables of name or port codes used as identity.
- Operation codes and generated selectors that form a second program.
- A type told by an address range, typed pools, chunks per type.
- An array embedded in the header, a reserve stored in the header, a native field in the header.
- Persistent concrete maps of field admission and of name resolution.
- Code links, reset generations and invalidation of native code after an edit.
- Loaded and dirty frame rows, flush, copying back at return.
- Executable function and procedure objects, their own call mechanism and the separate data parameter.
- Registration of operands and the single argument-array ABI of an operand.
- A one-source merge and an automatic outer container of a result.
- Expansion of the DATA receivers of the source into stored fields.
- The P0 tree kept as a second input of the translator.
- A second model of the program inside the translator: a frontend that keeps its own description of the program,
  lowers it by its own functions and feeds an execution route of its own. The graph tool
  is not such a model: it takes a ready graph and creates LMX code that builds an exact copy of it, whole; that
  code is translated as any LMX and calls the constructors of `graph`
  ([builder and consumers](kernel-implementation.en.md#contract)).

<a id="source-tree"></a>
### 0.3 The source tree

The author reserves `src/` for checked self-build sources. The former [kernel 2.0](../../lmx-dev/old/kernel-2/README.md), its [design](../../lmx-dev/old/redesign/finally/README.md) and the [earlier draft](../../lmx-dev/old/kernel-draft/HANDOFF.md) are preserved under `lmx-dev/old/` with their original evidence. Current repair work follows [the Astra map](../../lmx-dev/redesign/astra/README.md); archival source is not an accepted implementation of these rules.

```text
src/                    the source of the working self-build; the only input of a build
    kernel/<component>/ one folder per component of §0.4
    tool/               the build tool and the build recipe
    tests/              the self-checks of the kernel
lmx-dev/                the working directory of the new line
    <step>/<agent>/     working files of a step: probes, inventories, reports
    kernel-3/           the working tree: kernel/ and tests/, laid out into src/ by tools/layout_src.sh
    old/                the archive of the former kernel, draft and bootstrap
build/                  disposable build output, ignored at the repository root
seed/                   the tracked C snapshot, with the text of its graph, that starts a self-build on a clean clone
```

- `src/` holds `.lm2` and `.lm3` sources only. Nothing in it is generated, and nothing is copied from the former
  trees without the transformation of the coding instruction.
- Every file of `src/` passes the form gate at every commit.
- The former trees (`selfbuild/`, the overlay layers under `dev/`, `l1src/`, `l2src/`, `lm1/`) were removed on
  22 December 2026, after generations 2 and 3 became equal and the seed was restored on a clean tree; git history
  keeps them.
- The service `lmx-dev` (`tools/lmx_dev`: the MCP server for rule lookup and coordinated
  checks) uses its Python implementation. `check:syntax` is answered by the kernel's native parser;
  `check:static` and `check:translate` by the kernel's own tool built from `seed/linux`. None executes
  LMX. Native compilation and execution have separate evidence. The former LMX service is archived in `tools/lmx_dev/previous-lmx-implementation/`.
  The working directory `lmx-dev/` is a different thing with the same name.

<a id="components"></a>
### 0.4 Components

A component is one folder of `src/kernel/`. It implements the named sections of the contracts. The table gives the
order in which the first-build part of each component is written. It is not a strict order of dependencies:
`arena`, `types`, `records` and `names` are one base ([below](#base-bring-up)), and a later stage extends a
component that an earlier stage opened. A component uses another one through its public groups and records, by
path.

| Component | Holds | Contract |
| --- | --- | --- |
| `arena` | The arena of a Message: chunks, the one stream of records, stable addresses, mark and revert, attachment of a donor arena, the interval index that tells ownership only, the table of dynamic reserves. | [arena](kernel-implementation.en.md#arena) |
| `types` | Canonical type descriptions for primitives, pointers and Arrays, local Structure requirements, TypeRef, primitive profiles, the conversion table, the table of completed directed TYPE pairs. | [value records](kernel-implementation.en.md#value-record) · [TypeRef](TYPE_REFERENCES.md#type-reference) · [Array TYPE](ARRAY_STORAGE.en.md#type-descriptor) |
| `records` | The one writer and the one restorer of a leaf, `uninit` of a scalar or a pointer as a TypeRef alone, the instance descriptor an Array obtains when its place is filled, the flat Lmx header, storage of Structures and Arrays, fixed and dynamic allocation, resize. | [value records](kernel-implementation.en.md#value-record) · [Lmx](kernel-implementation.en.md#lmx) · [Array storage](ARRAY_STORAGE.en.md) |
| `names` | Canonical identifier strings and the table `{value address → name}`. The stored value address yields its name directly; the owner and occurrence number identify a particular occurrence among repeated references. | [names](kernel-implementation.en.md#names) · [tables](kernel-implementation.en.md#tables) |
| `parser` | P0: one parser that reads the square brackets as written structure, with Mix documents, literals, levels and written boundaries. It keeps every Frame and group as written; indentation determines nesting without waiting for semantic terminators. `return` and `end` are ordinary names. | [grammar](../../html/LMX_grammar.en.md) · [square contract](BRACKET_SUBPARSER.en.md) |
| `graph` | The builder of the clean graph, the constructors that the kernel's own start calls, `sys.toLmx` and `sys.fromLmx`. The builder uses the common grouper to fold known built-in expressions and records primitive values and slot names. | [builder and consumers](kernel-implementation.en.md#contract) · [codec](kernel-implementation.en.md#codec) |
| `expression` | The one semantic grouper, operator shapes and priorities, consumption by the operation's contract. | §5 · [grouping algorithm](EXPRESSION_ALGORITHM.md) |
| `binding` | The namespace walker, visibility, resolution of the target, DATA frames, the one actual sequence, admission by `satisfies`, `required`, `context`, logical places. Both consumers use it. | §3, §4 · [call and DATA](kernel-implementation.en.md#call-receivers) · [DATA frames](kernel-implementation.en.md#retained-data-frame) |
| `translator` | The same graph to L1: the general entry of a native method that takes a node of the clean graph, direct C entries for known calls and for machine L2 methods, native descriptors and their table, `sys.check`, `sys.translate`, `sys.compile`. | §8 · [native](kernel-implementation.en.md#native) · [interpreter calls native](kernel-implementation.en.md#interpreter) |
| `l1` | The translation of generated L1 to C. | [L1 specification](L1_spec_en.md) |
| `cdoor` | The records of the C interface and the receivers that print C declarations from them. | [§0.5](#c-declarations) |
| `interpreter` | Execution of reached operations on the clean graph: the three writes, control forms, `catch` and `throw` on the common call model, copy, merge, import, pointers, Arrays, the `sys.*` receivers. | §2–§6 · [interpreter](kernel-implementation.en.md#interpreter) |
| `thread` | Message as the owner of an arena, Thread, the start of R0 under the stub, roots; then mail, `sys.endturn`, saving of a Thread, collection. The first build has the first four in their smallest form: one Thread, one Message, the roots its own run needs. | §7 · [collection](kernel-implementation.en.md#arena) |

<a id="base-bring-up"></a>
#### The base is brought up in one finite sequence

A type description is itself a Structure of records, a record carries a TypeRef, and a service table of the
arena is, as a whole, one ordinary Lmx Array ([5.1](kernel-implementation.en.md#no-service-structures)). So `arena`, `types` and `records` cannot be finished one after another.

1. The arena of the first Message gives the first chunk.
2. The primary descriptions are placed at stable addresses before any other record: those that describe a type
   description itself, the Lmx header, and the address and the Array of addresses of which a service table is made. Their set is fixed and is listed
   in the component.
3. Their fields are filled, and the references between them are linked. The cycle is finite because the set is
   fixed.
4. The invariants are checked: every primary record has its TypeRef, and sizes and alignments equal those of
   the descriptions.
5. Only then the first ordinary record is issued.

At no moment is there a numeric registry of types, a second writer of a leaf or a separate world of C metadata.
Bytes under construction are not shown as ready records ([value records](kernel-implementation.en.md#value-record),
[TypeRef](TYPE_REFERENCES.md#type-reference)).

The same rule covers lifetime bookkeeping: the canonical type and name context and the state of an owner are
typed records of the graph. Native arena descriptors contain allocation plumbing and the link to that graph,
not a separate semantic owner model. The owner of an arena is a Message, and supervision is defined by
`Thread.parent` and `Thread.children` alone (§7, [contract 9](#base-contracts)): no count of children and no
supervisor link is kept beside them. The first build has these records in their smallest form, not a
stand-in that a later stage would replace. In particular, `independent: immutable` obeys the general
[owner rule](../../html/LMX_semantics.en.md#eternal): a borrowed branch keeps its physical address and
original arena, and the owner retains every created occurrence until its arena is destroyed.

Indentation determines block nesting in every context. A decrease through any number of levels completes
those levels; an explicit closing marker is optional in both DATA and CODE. A fence of 3–80 dashes keeps
its explicit structural role. The parser preserves `return` and `end` at their written positions.
The semantic consumer interprets a written `end` under the applicable context's contract, including Mix.

In CODE an ordinary Structure form is a call; a following sibling return acts in that enclosing CODE.
A return written in DATA describes a result. Return has no trailer role: the action that returns from
a method is written inside its body. Parser and semantic views preserve the original occurrence and
parent instead of attaching a sibling to the preceding Structure. The kernel
follows the same [author clarification](../../work_plan.md#parser-semantic-closure-20261206).

`src/tool/` holds the build tool. Its recipe is LMX data: the list of components, their order, their products,
and the checks of the build.
The tool reads the recipe; it does not carry texts of headers or of generated code inside itself.

<a id="c-declarations"></a>
### 0.5 Native code and C declarations

- Our design: the general entry of a native method is a C function that takes a node of the clean graph. The node is not a
  parameter of every variant: a known native-to-native call is a direct C call with the actual values and the
  hidden place arguments its contract needs, and an eligible machine L2 method also has a direct C-compatible
  entry with explicit arguments ([native](kernel-implementation.en.md#native)).
- Methods share a DATA declaration, and calls own separate formal places. Pass values where this preserves
  identity. Carry the actual owner for direct outer writes, addressable references and suspended calls ([activation and interpreter calls](kernel-implementation.en.md#interpreter)).
- A native local has no TypeRef before it. Its type follows from the contract of the call and of the place.
- The facts of the C interface are records written in LMX, as a tree of typed records in the order of the C
  layout: records, constants, function-pointer types and prototypes. The receivers of the block `sys.c\…` print
  the C declarations from these records as they are written. Nobody writes a C declaration by hand, in L1 or
  in C. The principle and the facts about the former headers are in the
  [header design](../../design/l1-to-l2/DESIGN-L1-TO-L2.md).

<a id="generations"></a>
### 0.6 Generations

| Generation | Produced from `src/` by | Role |
| --- | --- | --- |
| 1 | The tool compiled from `seed/linux`; the first time, the temporary bootstrap translator | A kernel that can translate `src/`. |
| 2 | Generation 1 | The first kernel built by the new kernel. |
| 3 | Generation 2 | The proof of the fixed point. |

The historical closure described here is archived in `lmx-dev/old/kernel-2/`; this plan does not certify it against the repaired language.
The temporary bootstrap stood outside that closure, and the development service stands outside it. The bootstrap
translated only the forms that the first build uses, and it was never an input of generations 2 and 3. "Throwaway"
named how long that first generation 1 was used; it allowed no other semantics in it. The tools of the former line
could not produce generation 1: its interpreter executed no C door, and its translators emitted no machine code for
the methods of a group ([probe of 6 December 2026](../../lmx-dev/old/redesign/fable/bootstrap-probe/REPORT.md)). The
author ordered the temporary translator in Python ([scope](../../work_plan.md#python-bootstrap-order-20261206)). It
emitted C without executing LMX; its source and necessary translator checks are in
[the archived bootstrap](../../lmx-dev/old/bootstrap/README.md). The exception changed neither the language of `src/`
nor the product: no former runtime or Python bootstrap was linked into generation 1 or used to build generations
2 and 3. The bootstrap was removed on 22 December 2026 (the commit of the removal).

The seed is the C snapshot of generation 2 and, beside it, the text of its graph, `lmx.lmx`: the binary compiled
from the C reads that text at its start; so the kernel's own binary starts today ([the start](kernel-implementation.en.md#start-modes)). The seed is no separate product, and no special tool makes it: it is the
same C that the kernel generates from its sources, L2 through L1, carried to another platform. It was restored on a clean tree that had neither `build/` nor the
bootstrap translator nor a product of the former line, and the self-build of `src/` was repeated from it; then
the bootstrap translator and the former trees were removed. A clean clone starts from `seed/`.

<a id="first-build"></a>
### 0.7 The first build and its gates

The first build is accepted when all of the following hold.

1. **The form gate is zero.** No file of `src/` contains a form or a carrier of
   [the gate list](L2_L3_CODING_INSTRUCTION.md#form-gate).
2. **Generations 2 and 3 are equal byte for byte** on WSL Ubuntu, in two different build directories. The first
   self-build is checked there directly, and every later full self-build runs only there; Windows makes only the
   shortest check builds ([rule](../../AGENT_RULES.md#full-builds-on-wsl)).
3. **The five conditions of the final check hold by facts:** one parse, one clean graph, the flat node with the
   reserve in an arena table, a running program that is the graph and native methods only, the graph pointer in
   a local of R0.
4. **The base self-checks pass:** the layout and alignment of a value record, `uninit` of a scalar and of a
   pointer as a TypeRef alone, the instance descriptor of an Array declared without an initializer, records of
   different types interleaved in one chunk, stable addresses when the arena grows, one TypeRef for equal
   normalized requirements, rows of the name table, the reserve of a dynamic Array in its table.
5. **The tests are written in the current forms only**, and every expected result is derived from a rule of the
   documents, never fitted to a run. The observations of the former kernel are not a criterion.
6. **Check call semantics in generations 1 and 2.** Matching generations alone cannot identify a
   binding error. Test a sibling reading a current value through an omitted formal, an uninitialized
   source filled in the active frame, a sibling overwriting its own formal with and without explicit
   supply, and a helper writing a free outer name. Check independent calls, recursion using its own
   input after return, the actual parent of a referenced body, frame versus graph and single evaluation
   ([first cases](../../lmx-dev/old/redesign/fable/bootstrap-probe/REPORT.md)).
7. **No check of a build is passed over.** Compilation has a phase after the L1/C generation and before machine
   compilation that interprets the accepted graph and runs the checks the build requires
   ([explicit compilation](../../html/LMX_semantics.en.md#explicit-compilation)). The forms of the first build
   contain no `test` and no other form whose translation needs execution, so the list of such checks of the
   first closure is empty, and the recipe of the build tool records the empty list explicitly. This
   is the state of a translator without an interpreter, not a rule: the build tool stops with exit 7 at a recipe
   that names an executed check. The test phase run in the interpreter replaces this stop.
   In the first build the build tool calls `sys.compile([@S])` for the entry of the program, and the operator ends
   with the C text: it returns the Structure of the descriptor that holds this text. The tool writes the product
   from it, and the build script runs the C compiler. The operator installs and registers nothing, since the
   product is another program. Machine compilation and registration join
   [`sys.compile`](kernel-implementation.en.md#runtime-backend) together with the path that loads its result.
8. **The seed restores on a clean clone** ([§0.6](#generations)).

After the first build every extension stage is accepted by the evidence table of the
[kernel contract](kernel-implementation.en.md#transition) for the area it adds.

## 1. Engineering boundary

L3 is the graph-level language. L2 adds machine operations and C99 interoperability.
An L3 graph can be interpreted or translated through the L2 implementation path.
A machine-only L2 operation does not become interpretable L3 merely because its
native address is available.

The hosted implementation materializes LMX machinery through the selected L1/C99
substrate. The source graph, namespace rules, and LMX contracts determine the
language. Generated L1/C is an implementation artifact; it is not a second
source implementation or the semantic definition of L3.

The program consists of the complete Lmx graph and a binary containing its
compiled native methods. There is no additional persistent program part holding
a second DATA image, callable graph, or expanded source. R0's compiled form is
an ordinary C method with a local pointer to the R0 graph. Interpreter execution
also uses this binary R0; it is not a separate graph-only launch without a binary
entry. Ordinary activation, arena, scheduling, name, and call-table state remain
runtime mechanisms rather than another representation of the program.

One parser builds the complete written receiver–arguments structure. Interpretation
and translation then apply the consumer's role and contract. A bare reference, a
call Frame, a declaration head, and an operator position are told apart by the consumer's role and the contract of the resolved
head, not by the parser: a call and the declaration of a Structure are one record, and `Producer()` calls in the role of CODE and declares a
Structure in the role of DATA. There is no parser branch for each receiver name and no
independent expression parser.

The walker recognizes a simple word head by its canonical pointer; composed heads use the common
expression/head resolver. After resolution, accesses use graph addresses and admitted correspondences.
A node's name lives in the address-to-name relation of the arena that holds the node. Execution does not
use it, with one exception: a step by name through a place whose Structure becomes known only at runtime
finds the field once, by comparing the addresses of the names, in the relation of the arena that holds
that Structure. Otherwise the relation serves printing the graph as text and the input boundaries. Equal
names in an arena share one string of its name table. The name table is not a permanent map of runtime
variable bindings. Prepared native dispatch does not repeat source-name lookup
merely to make a known direct call.

<a id="names-in-tool-threads"></a>
<a id="kernel-actors"></a>
**The names of a graph lie with the graph; text is read and printed in the tools' own Threads; the kernel is divided into actors.** A running native method
carries no name table for its own text. A graph that `sys.fromLmx` builds at runtime brings the names of its
fields into the arena where it is built, and the step by name reads them there, creating nothing. Reading and
printing text are done by `fromLmx` and `toLmx`, which the system tools do in their own L3
Threads: the parser, the graph builder and the translator are standard L3 Thread modules. Reading and
printing text, and the table of the texts of names they use, belong to the system tools in their own L3
Threads. The address-to-name relation of a graph lies in the arena that holds the graph. When an arena releases
a record, the row that names it goes with it. The kernel itself is divided into
actors, and no actor carries the whole kernel: each one holds only its own work. The kernel is no part of the
Thread of a program. The translator, the interpreter and the other parts are actors of their own, and a program
creates as many actors as it needs; an actor of the kernel and an actor of a program are of one kind. The kernel is written in the
multithreaded paradigm of actors so that no standard task later needs manual work with threads, and so that no actor
becomes an independent application in which everything is its own: an actor uses what another actor owns through
Message, or reads what is `independent: immutable`, and keeps no copy of it. Today calls are direct and native
is the default mode, because the interpreter has only its first forms; it is the first task after the self-build,
since the self-build includes `test` by the interpreter, and the interpreter will then call native methods
(the author's words, 18 December 2026).

<a id="interpreter-thread"></a>
**The interpreter is its own L3 Thread; the mode is chosen at `endturn`.** The choice to interpret or to run native
code is made at `endturn`. The interpreter is itself a separate L3 Thread, even when it starts many independent
copies of itself, one for each interpreted actor, so it cannot use the same graph at the same time as native code.
The interpreter will still call native methods, all the more because it is native itself; that waits for the
interpreter. The native part stays clean: it carries no API and no provision for the interpreter or for any
future extension. The interpreter is at least one separate actor, perhaps several, and the compiled native part
knows nothing of it. An earlier rule that chose the interpreter or native code at every method, from the time of a
`native` field in LMX, broke the actor architecture and is withdrawn. The principle: native code knows only
compilation at `endturn`; the interpreter is a separate actor, begun and not complete, needed at least for a full
compilation, because of `test`. Later every LMX program starts with interpretation, since its launch arguments are
LMX too
(the author's words, 18 December 2026).

## 2. Physical graph and identity

### 2.1 Source graph and namespace

The graph builder uses the common grouper and knows every kernel operator. Across DATA and CODE it folds every subexpression whose operands are known and whose built-in operations give a defined result. A finished primitive occupies a `{type value}` record. Thus `x :int (2 + 2)` yields a leaf `x` holding `{int 4}`. Both `x := 2 + 2` and `f(2 + 2)` already contain `4`. The write to `x` and the call to `f` await execution. In `f() + (2 + 2)` the remaining addition uses the call result and `4`. Variables and user operators are handled at execution. [Primitives in the graph](LMX_semantics.en.md#primitive-graph-values).

An unresolved numeric atom retains its typed spelling, including any suffix, and its own name in the clean graph; it is not made into a ready `double` in advance. When a place's TYPE is known, the spelling fills its value directly at that TYPE's precision: `x :ldouble 0.1` obtains an `ldouble` value without an intermediate `double` or second rounding. A ready value keeps its actual TYPE and follows ordinary admission and explicit-conversion rules without being reparsed from its spelling. A built-in computation can give its ready result a canonical name, such as `4` for `2 + 2`. In `Numbers: 7 7`, the ordinary `(i)name` selector distinguishes duplicates; `7` and `0x7` remain distinct names.

The interpreter and translator in separate L3 Threads prepare process-wide tables for primitive, pointer and Array types. The descriptors used by finished graph records must be available before compilation. Each user Structure serves as its own type in its graph. For Structures, `satisfies` checks the contents required by the consumer. [Shared descriptions and local Structures](LMX_semantics.en.md#process-type-context).

Modifier metadata does not multiply TypeRefs. For each modifier the arena stores only the addresses for which it is true; absence means false. `const` and `case` apply to direct children of their written group, not recursively to descendants. A direct `case` child with a type head is a branch, not a variable declaration; deeper declarations retain their normal role. The translator consumes these marks while preparing code. Native L2 neither reads them automatically nor checks names or tracks graph accesses at runtime.

The translator resolves names, applies modifiers and checks known requirements. Compiled L2 operates on addresses, offsets and ready values. Where the translator knows the Structure, it performs no runtime name lookup. A step by name through a place whose Structure becomes known only at runtime finds the field once, by comparing the addresses of the names, and then uses the address it found. It performs no modifier handling or automatic checks. For `const: a :int 5` the translator can substitute `5` directly in a computation. Reading `a` or its `const` modifier from the graph is unnecessary.

An explicit graph read or write in L2 becomes a memory access by address. Native L2 tracks neither reads nor writes. A newly compiled entry takes effect at `endturn` after explicit compilation. [Native L2](LMX_semantics.en.md#native-l2-addresses).

P0 preserves Frames, grouping, argument order, and lexical nesting. Binding,
expression evaluation, argument processing, import, copying, and composition do
not replace source receiver records with their computed results. An RHS that needs runtime evaluation
remains a written form. Serialization reconstructs a terminal primitive declaration
from its value record and name; it preserves other written receiver records.

A runtime operation can allocate the values and graph nodes required for its result. Its source record remains in the graph. An explicit path selects a place of the clean graph, and every place has a type. `S\x := v` is a write into the clean graph: the field receives the value and keeps its declared type. `slots[n] := p`, with `slots` explicitly viewed as `[]@`, stores the raw address held in a storage slot under the array rules of the execution mode. Use as an lmx element requires an address of a valid arena value record; writing an arbitrary or null address into a raw view does not establish that validity. An assignment stores a value into the selected place and does not change the type of the place; the translator checks the value's type once, when the code is compiled, and the interpreter checks it on reaching the assignment ([limit of automatic checks](LMX_semantics.en.md#automatic-check-limit)); native L2 checks nothing. Such a store checks no modifiers. A store by index is the physical write by the array rules: the value is assigned into the cell as is. The next traversal interprets the new content. An assignment to an activation's own local is a write of a frame variable: it updates its frame and is not published to the graph. LMX `const` protects the binding in that frame or namespace. [Graph assignment](../../html/LMX_semantics.en.md#graph-fragment-assignment).

A Structure is an ordered collection of fields holding references to values.
Lexical nesting forms a forest, while stored references may add sharing and cycles.
Placing a reference in another container does not reparent its target;
`sys.changeParent(@Struct, @Parent)` stores a new parent, and `moveField`
moves a Structure in the lexical tree. Names
belong to the existing address-to-name representation; they are not extra
fields inserted into every value.

### 2.1a Links, slots and declared Array elements

`lmx` is a typed pointer to any LMX Structure; `@` cannot say this, since `@Point` points to a `Point` only and a single `@` is a void pointer. Copying its value preserves the target without creating another `parent/length/storage` header. A **link** is another thing: the mention of a Structure by its name, the atom `Struct`; `@Struct` is the address of that Structure. Address taking follows one rule: `@ptr`, where `ptr :lmx @Struct`, addresses the variable’s place, just as `@p` addresses any other pointer variable. Postfix `@` dereferences, so `@ptr@` returns the pointer stored there. A reached data link retains its target as a group under the common expression rules. `[]lmx` stores such pointers, `[]@` stores raw pointers and `[]int` stores ints directly. [A link and a variable](LMX_semantics.en.md#lmx-link).

### 2.2 Value records and the arena

An arena contains a stream of typed records. For an initialized value, a direct
TypeRef immediately precedes its payload. This pointer-sized reference addresses
the shared description for a primitive, pointer or Array. A user Structure serves
as its own type. For scalar and pointer types that admit absence, `uninit:T` consists of a TypeRef to
the absence description alone: `sizeof(value) = 0`, with no reserved T payload.
The prefix width is `sizeof(TypeRef)` and both prefix and payload alignment are
maintained by padding before the prefix or between records. Physical access comes
from the type description; ownership ranges do not infer type. See the
[detailed TypeRef contract](TYPE_REFERENCES.md#type-reference).

[P01 is resolved by the author](implementation-notes.en.md#uninit-layout-conflict).
Assigning 5 to an explicit graph field holding `{uninit:int}` is impossible:
the record has no value place, and the translator and the interpreter reject it.
A field declared with a value takes it: with `i :int -1`, `S\i := 0`. Frame-local
initialization still changes only the selected execution place.

Chunks can be added without moving value records. The arena's mark/revert and
ownership-attachment operations retain their [L2 contracts](L2_spec_en.md#value-record).
One Message owns one logical arena, which may consist of several chunks. An
ordinary reference does not acquire a longer lifetime merely because another
namespace can see it.

A model is checked through `satisfies`. A normalized complete type description
may retain its model requirements without creating a different C layout for each
model. Merely admitting an existing ready value under a receiving model neither
retags it nor changes its TypeRef. Primitive cells,
reference cells, descriptors, and typed backing each retain their own access
contract.

### 2.3 Structures and variable-length Arrays

The common `Lmx` descriptor contains `parent`, `length`, and `storage`.
In the clean graph, `parent` and `length` are logically determined from the
written source relationships; the remaining contents are represented through
the Structure's array of pointers. This explains their origin, not a rule that
header fields have no storage or must be recomputed from source text on every access.
Native descriptors are found through the arena table `{Structure address → native implementation descriptor}`,
built like the name table; these are the call tables, and the compiler adds nothing to the compiled
Structure. Only dynamic Array instances have capacity; their reserve uses an optional arena association when it exceeds length. At equality no extra reserve descriptor is needed. Fixed Arrays have no capacity. Rank and written extents belong to the type description, shared for static types and frame-local for computed types,
without refinement from initializer rows or reserve. No header field is added. A pointer of type `lmx` admits the wider `[]@` requirement. A raw `[]@` address is not by itself such a pointer; reading it as one requires the ordinary arena-address and target-type checks. This shared address-array view does not remove the lmx arena-record invariant. A numeric `Array<T>` holds actual T elements.

Fixed and dynamic Arrays use the same primary descriptor layout, not separate Array/List kinds. Fully specified extents allocate fixed storage when the Array is materialized, without capacity. Incomplete extents select dynamic allocation and reserve. Only explicit dynamic reserve/resize may move backing; ordinary Array assignment preserves both the descriptor and its backing address.

Adjacent dimensions combine into one linear index. Interpreted L2 and L3
check the reached final element under the common Array contract; native L2
does not add an automatic bounds check. Deliberate raw negative offsets use
the pointer contract, not an alternative negative-Array-index rule. An L3
Array-element reference uses the descriptor and index under its existing
contract, rather than retaining a stale backing-storage address. An L2 pointer
remains a raw address under its existing lifetime and memory contract.

`a[i][j]` indexes a rectangular Array. `a[i]\[j]` follows ordinary indexed Structure fields through their stored
references; it does not introduce another array-of-arrays entity. `S\(N)field` selects the Nth occurrence of a declared name; it is
a different operation from either Array-index form.

`sys.descriptor` returns the actual header-field addresses for an ordinary
Array/Structure. Its more specific canonical system-TYPE contract returns the
same immutable type description when given TypeRef, including
`sys.descriptor(type(obj))`. This branch does not recognize user objects by
field-name resemblance. Writing a length field does not allocate backing. `sys.resize`, `sys.reserve`, and `sys.capacity`
perform their documented storage operations. `parent`, `length`, and
`sys.storage` read their corresponding values; `sys.native` queries the call
tables. No-argument forms use the current data role where that role exists.

## 3. Callable graph representation and activation

### 3.1 Structural call and lexical context

A callable is an ordinary Structure `C` selected for execution as CODE. Every call takes its DATA and result description from the invoked target’s `parent(C)`. Explicit actuals fill the target’s inputs. A modifier in DATA preserves the root declaration role of its contents. [DATA traversal and namespace](../../html/LMX_semantics.en.md#data-root-declaration-execution).

| Form | Executed Structure | Explicit actuals |
| --- | --- | --- |
| `call(@C)` | C | None |
| `call(@A @C)` | C | The supplied actual-argument Structure A |
| `C()` | C | Empty written tail |
| `C(args)` | C | Written actuals admitted by the common algorithm |

The parameters of `call` are `args` and `code`. Its one-argument form requires
`code`; its two-argument form requires both. `call` executes the selected
Structure itself and does not search for a child named `code`.

A call does not substitute a separate DATA object. To obtain another combination
of data and code, construct the required structural relationship first under the
normal declaration/copy/composition rules. `NewContainer: ExistingCode` merely
stores a reference and leaves the referent's `parent` unchanged.

A leading `\` selects the lexical scope above the running method; `node` and `up` are ordinary user names.
This scope is fixed during that activation; entering a nested control body does not
rebind it to that body's immediate parent. Neither a dispatcher nor a stream
consumer substitutes its service context for the program's lexical context.

The special builtin name `data`, a separate DATA argument of `call`, `fncall`,
and executable `sub`/`fn` definitions are withdrawn. `data` remains the name of
a semantic role and may be an ordinary user name.

### 3.2 R0 and return

The stub parent starts an actor that runs the launched text. The text is no actor: it
is a Message to the interpreter, and its root, R0, executes once as CODE from the
beginning; the same holds when the text is translated. R0 has no DATA and no user actual
arguments. It receives no artificial `D = C`, empty DATA Structure, or synthetic
`data` field. Internal Thread launch parameters and access to the graph remain
runtime details, not user signature inputs. The Thread's parent relation does not
create a source-graph DATA parent.

The common activation mechanism skips only the absent DATA/input pass. R0 keeps
ordinary CODE namespace preparation, local variables, arbitrary ordinary calls,
dispatch, cleanup, and exits. Reached executable declarations and resolved
receivers use their common contracts; a form passed to a DATA-consuming argument
uses that argument's ordinary receiving contract. No `Main` discovery, selected
service function, alternate source profile, or automatic invocation of every
declared Structure replaces startup. A named test case is an ordinary call made
after R0 has started. The stub starts the actor that
runs the text as any other actor and sends it the first Message with the parameters of the launch as an LMX
graph; a program that has something to report answers with a final Message.
The parameters are not actuals of a root call. The [kernel contract](kernel-implementation.en.md#launch-and-exit)
states both Messages and what the kernel does not do yet. See the
[implementation sketch](kernel-implementation.en.md#root-activation) and
[derived review cases](REVIEW_NOTES.md#open-questions).

A result is described by `return` in DATA. This declaration assigns no result
and creates no shared mutable result cell for recursive calls. In CODE,
`return` is the return receiver. Reaching the end of code does not synthesize
a return. A structural call can supply a value when its DATA describes the
result.

### 3.3 Namespace and places

The actual `parent(C)`, including `0`, determines the DATA declarations and argument order. Each invocation owns its formals, CODE locals, control and result, including recursion and calls through references. An explicit actual fills the new formal. For an omitted input the active lexical instance of the same declaration supplies its current value or description, even if the source declaration had no initializer. Otherwise apply the declaration's own data or default, permitted contextual filling and normal uninitialized-state rules. A free lexical name with no declaration in the callee's DATA or CODE denotes its active outer owner's place. A write there is visible immediately. Ordinary frame writes leave the graph unchanged.

Unused computed inputs do not execute. Entry does not walk arbitrary graph references.

LMX provides storage for returned locals automatically. `return: @x` preserves the selected local place. `return: @(right@ / 2)` evaluates the expression once and returns the address of a typed result record. References in a returned value that reach the same local target must keep that identity after the call. This guarantee covers neither unrelated frame state nor foreign machine addresses.

The binder resolves a name to a logical place:

| Case | Meaning of the place | Effect of an allowed write |
| --- | --- | --- |
| Explicit actual, own initializer, autofill | Own activation place | Changes that place |
| Transparent caller binding | The caller's existing local place | Changes the caller's place immediately |
| Recursive or sibling call with the same header | Own formal even for an omitted input | The caller retains its own value |
| Active outer lexical DATA | Existing place of that owner | Changes the outer place immediately |
| Source fallback without an active owner | Own working value/description | Changes the fallback copy |

Only explicit supply satisfies `required` in DATA or a reached `required` in CODE. Inherited values, defaults and local writes leave the supply status unchanged.

For a used external name without an active own declaration, the visible receiving declaration controls whether the caller namespace participates. Unmarked receiving names stay lexical. A visible `context` declaration in a lexical ancestor outside the current DATA/CODE permits the nearest available caller place, then the inherited caller context; ordinary lexical resolution then preserves the applicable active DATA owner; only source fallback without such an owner supplies an own working value. A `context` declaration in current DATA or CODE is an own formal/local instead.

`x` retains its LMX type T on every path. A hidden native `T*` used to transport
a caller place does not require `\x` in source code or add a pointer level to
the user variable. `x`, `x := value`, and `@x` act on the selected logical
place. A temporary plus copy-out is not an implementation of the transparent
place contract.

For a receiving name marked with `context`, reachability through A → B → C remains available even if B does not consume
the name. If B owns a copy, C can receive B's place; if B already denotes A's
place, forwarding preserves that selected place. A new caller at `yield`
resumption does not rebind the suspended invocation's dependencies.

### 3.4 Receiving `context` and visibility

The receiving declaration opts into contextual lookup. An ordinary caller field needs no modifier for reading or own-place filling. A direct contextual write to a selected caller place requires `context` on that source field and the same conditions that permit the corresponding lexical write. Without a visible receiving `context`, name resolution remains lexical and an ordinary empty input is not filled by a same-named caller field. The caller namespace overlays lexical sources only for names marked with `context`; the common resolver and ordinary place ownership remain unchanged.

`context` replaced the former implicit dynamic binding and the earlier modifier names `private:` and `dynamic:`; a write to a caller's place requires `context` on both sides.

The `context` modifier requires a typed declaration. In `context: x :int` the type is explicit. In `context: x :T` it comes from the previously declared `T :lmx`. In `context: type(sample): x` it is the declared type of `sample`. Finding a same-named source never defines the type of `x`. Without the modifier, `x :T` and `type(sample): x` retain ordinary lexical visibility.

In the actual parent's DATA, `x` occupies an input position. In CODE it declares a local place. Signature matching, reflection and `partial` preserve the input position and its type requirement. [Types and binding](LMX_semantics.en.md#context-binding).

Supplying a typed place follows ordinary admission rules. The translator rejects known incompatibility. The L2/L3 interpreter and native L3 check the operands of the operation they reach, within the [limit of automatic checks](LMX_semantics.en.md#automatic-check-limit). Compiled L2 uses addresses and performs no automatic checks. An explicit call to `satisfies` remains an ordinary program operation.

Filling an own typed or computed-type place gives it the current value or description without aliasing the source place. An explicit pointer can still reach the same target. A visible `context` declaration above the actual DATA can describe an external name. There the immediate caller's place may be selected transparently, or retained fallback supplies a working value. Moving that declaration into current DATA or CODE gives an own formal or local. Contextual lookup alone never extends a place's lifetime.

Explicit arguments, lexical access through `\` and graph paths retain their contracts. The original `context` receiver stays in the clean graph; a physical path through its record is `S\context\x`. There is no separate source export flag or second graph of permission flags. Source `context` permits direct contextual writes only; it does not filter ordinary contextual reads or own-place filling. New inner declarations determine their own receiving policy; permission does not spread by spelling or by copying a value. Native and interpreted execution must preserve these same choices.

**Write permission.** Receiving `context` permits lookup. Source `context` permits a direct contextual write to the selected caller place only where the corresponding lexical write would be allowed; a plain source still supplies reads and own-place filling. The usual admission, `const`/`immutable`, initialization, and lifetime conditions apply to that execution place. Missing write permission refuses that write without selecting another place, creating a copy or adding copy-back. Own formal/local writes remain own. Explicit paths and explicitly passed references retain their ordinary write rules without requiring source `context`. A write into the clean graph `S\x := v` assigns a value to the field, and the field keeps its declared type; it differs from a write of a frame variable in that the latter is not published to the graph. `slots[n] := p`, with `slots` explicitly viewed as `[]@`, stores the raw address held in a storage slot under the array rules of the execution mode. Use as an lmx element requires an address of a valid arena value record; writing an arbitrary or null address into a raw view does not establish that validity. An assignment does not change the type of the place; the translator checks the value's type once, when the code is compiled, and the interpreter checks it on reaching the assignment ([limit of automatic checks](LMX_semantics.en.md#automatic-check-limit)).

Only declarations introduce names into the namespace, including named Structure declarations in DATA. DATA variables, const, named Structures and callables are visible on their own level from their declaration onward, and from the levels below whole: a name is sought backward, and through the level above in any direction (the author, 29 December 2026; [the decision](../DECISIONS.md#initial-value-names-what-is-above)). CODE locals remain within that activation and its nested control blocks. A name is visible at a use when the walker has passed its declaration by the time that use is reached. The walker passes the whole DATA of an owner before it calls its CODE, and the translator builds the code accordingly; so a method may call by its short name a sibling method described later in that DATA. A reference atom inside DATA, such as `A: B` before the declaration of B on the same level, does not get the later B. A nested declaration
shadows the outer same-name declaration. Same-name declarations at one level of
DATA or CODE retain separate places. An ambiguous reference uses an explicit
[occurrence prefix](EXPRESSION_ALGORITHM.md#occurrence-selection), including in
a frame or named actual. Reaching one source declaration again follows its own
initialization and place rules.

An early use before a later own declaration can resolve through the ordinary
outer context. A pre-scan of future declarations must not suppress that use.
After the inner scope ends, the previous outer binding is visible again.

The [negative declaration control](../../html/LMX_semantics.en.md#inline-declaration-control) declares `missing` without an actual, initializer, or available lexical/caller source. Ordinary int admission rejects `uninit:int` when that value is consumed. The positive frame-value control keeps a source-graph declaration uninitialized while its active lexical DATA place supplies a value without an actual. An empty graph record does not cancel that binding.

## 4. Declaration, assignment, call, and admission

### 4.1 Source forms

A bare atom reads a value or reference. It does not invoke a method. An explicit
Frame invokes its resolved head in CODE; the corresponding structural form
declares in DATA. A failed call is not reclassified as an assignment.

A type group such as `int: a := 1, b := 2` is a dense `[2]int` under the name `int`; today the kernel keeps the group as written and does not make this Array yet. In `i :int 5` the new atom `i` gets type `int`.
In `ptr :@ @myModel` the new `ptr` is a void pointer. `ptr :@Model @myModel`
requires the same target to satisfy `Model`. The outer-head form
`i: int: 5` does not declare the primitive place i. Ordinary structural
declarations do not become assignments to their names.

Known writable places use `:=`. A reference variable may be assigned a new
reference; an intrinsically constant structural declaration is not made into
a variable by this syntax. Same-name variables, heads and methods remain separate
occurrences. In an assignment, `(1)a := 9` writes to the selected existing place.
Two declarations `a :int 1` and `a :int 2` introduce separate initialized places.
With DATA `x :int 3`, the reached CODE declaration `x :int touch()` also introduces a second place at the same frame level. The declarations may have different types, as in DATA `i :float` and CODE `i :int 5`. After the declaration, `(1)i` reads 5. A bare `i` is ambiguous even if the receiving place requires int. `fresh :int 5` declares the local place `fresh`. A shared TYPE in `return: int` is resolved independently of the physical occurrence selected by `S\(i)int\x`.

### 4.2 Named signatures and structural templates

`Name :: DATA` is the ordinary signature operand: its left occurrence names the declaration and its one right DATA description gives the positional call signature. It creates a constant signature name, not an executable method. For example:

~~~lmx
SumSignature :: (int: first second; return: int)

SumContext:
    int: a b
    return: int
    sum:
        return: a + b

sumPtr :@SumSignature @(SumContext\sum)
~~~

A call through `sumPtr` is by position: `sumPtr(2 3)` passes 2 to `a` and 3 to `b`.
The names `first` and `second` take no part, and `sumPtr(first := 2, second := 3)`
is refused.

`satisfies` checks used fields at every nesting level explicitly accessed by Consumer and primitive compatibility under the actor's conversion table. A child actor inherits that table. A specified `test` executes after interface checking and supplies the analytical part of typing. The result is cached, including results established during compilation. Compiled L2 calls `satisfies` afterward only when user code explicitly requests it; the interpreter and native L3 check within the [limit of automatic checks](LMX_semantics.en.md#automatic-check-limit).

The requirement determines how fields are matched:

| Requirement | Compared material |
| --- | --- |
| Ordinary structural model | Fields used by the receiving expression, matched by name |
| Named signature | Number and ordered types of explicit inputs, plus presence/type of result |

Input names, initializers, method-body trees, and other non-input DATA do not
become signature identity keys. Defaults, requiredness, throws, and hidden
binding retain the actual candidate's contracts. A template does not supply
missing fields by merely being checked.

### 4.3 Declaration-form actuals

A typed declaration passed as an actual is read as DATA and retained as a
form, according to the [declaration-argument rule](../../html/LMX_semantics.en.md#declaration-arguments).
It is an ordinary Structure actual, not a call executed during passing or a form
eagerly reduced to its initializer value.

Without an outer named assignment, the declaration is supplied to the current
positional input under ordinary admission. An outer `formal := declaration`
selects that formal and supplies the whole declaration under its ordinary contract.
The internal declared name is never searched among receiving inputs, even on a
name coincidence; it neither selects another formal nor redirects positional
supply. Only an explicit outer label names a destination. Interpreter reception
and native lowering use this same rule without a found-name/absent-name branch.
The common actual-sequence mechanism preserves expression and group boundaries. Anonymous groups are LMX Arrays; the selected consumer determines whether to obtain their values or read their fields.

When the accepted form is executed, its root-level declaration participates through
the ordinary namespace mechanism without changing physical source parents or copying
fields into the written graph.
Executing the supplied form creates or updates its declared local place. Repeated
execution repeats its initializer as specified, enabling the user `iterate`
example. The associated body uses that same place and does not execute the
iterator initializer a second time merely by being entered.
Its other source-context places remain live: an accumulating demo's `total += item`
writes that demo's `total`, while `item` is the established place in the receiving
iteration execution. This is the existing associated-body relation, not a generic
fallback copy of total or a new closure representation.

An ordinary structural Frame in CODE remains a call. The exception for a passed
declaration head is not a blanket rule turning calls into unevaluated DATA.

### 4.4 Target resolution and DATA filling

Resolve the explicit target first. An ambiguous target name requires an occurrence prefix, as in `S\(1)func()`. The actual types do not choose a declaration. Extract its DATA variable places in their known order, including computed declarations such as `x :int f()` and excluding ordinary Structure definitions. Allocate the invocation’s own formal places.

The call has no actuals or one ordered actual sequence. Each expression retains its boundary. An operator named by a link follows its template; a link used as a value is grouped within its target Array, and a variable of type `lmx` gives the address it holds. A computed lmx is grouped within its target Array, including after computation. Producers run once when demanded. Named and anonymous groups are LMX Arrays; explicit `@Struct` supplies a whole pointer. There is no second actual reading or overload search.

Fill the known places positionally. With two inputs named `a`, `f(10,20)` and `f((0)a := 10, (1)a := 20)` select the same positions. Naming the next input in order keeps positional supply; once an argument breaks the order, all remaining arguments must be named. Unknown names, duplicate supply and excess actuals fail. The selected target retains its default, required and `context` contracts. A write to an own formal affects only the current invocation.

Checks available before effects run first. The operation's contract determines VALUE/PLACE/DATA/retained-expression consumption; unneeded occurrences are not evaluated and obtained values are not recomputed. Common `satisfies`, explicit tests and the existing interpreter/native admission rules remain in effect. Build tests still run in their separate established phase, not during graph construction.

## 5. Expressions and ordinary operator methods

The one main parser, which reads the square brackets as written structure, and the shared semantic grouper serve all receivers. P0 preserves written groups and never performs signature-based grouping. The grouper selects occurrences without executing them; the operation consumes each as a value, place or unevaluated expression according to its contract.

User operators are explicitly registered in `sys.operators`. Registration describes a prefix, suffix or two-sided form and, for a unary form, the attachment side. A unary operator adjoins its operand; a two-sided operator is separated by spaces. The translator reads these registered descriptions. User operators have the highest expression-precedence class. DATA field names do not determine registration, and an `operatorPriority` marker is not used. Each side consumes at most one occurrence; an Array or group may occupy that occurrence. The same ordinary method can be called directly.

A storage record in `sys.operators` contains `operation :@`, the ordinary method’s address, and `template :lmx`, a reference to its form Structure. Template fields `left :int` and `right :int` describe the sides: 0/1 is prefix, 1/0 suffix, and 1/1 two-sided; 0/0 is not an operator. One method may have several registrations. Automatic type and depth arguments are not operand sides. The translator obtains registration addresses before execution; native L2 does not look them up by string names.

Determine the common operation type by the ordinary rules, including contextual literal types, and supply its descriptor to the method’s type input. This automatic type argument also applies to an ordinary generic call. Supply each present operand in its own position; on every operator use reset a missing declared side to `nil` and mark it unsupplied. A written numeric zero is supplied. Pass `depth := val` last only when depth is explicit, evaluating it once in its source context. Conversion, admission and consumption follow ordinary calls. DATA `required` checks supply before entry; CODE `required` checks the current invocation when reached. There is no `isArgument` operation.

A reached link denoting an operator uses the same grouping rules. A data Array retains its group boundary: with `S: 2 + 3`, `10 * S` means `10 * (2 + 3)` and yields 50. When S1 and S2 are data, the space between them in `1 + 2 + S1 S2 + 4` separates two expressions; for `S1: 3` and `S2: 5`, their results form the LMX group `(6 9)`. The remaining spaces are inside those expressions. Every group is an LMX Array/Structure; no different container or textual splice is introduced. Computed results use the same grouping rule without replaying their producers. When evaluating an Expression, the runtime removes single-element wrappers: `(((1)))` → `1`, `(((1 2 3)))` → `(1 2 3)`. The graph retains all Structures as written; nothing is unwrapped in it. The resulting multi-field group remains one occurrence; a typed Array retains its dimensions.

Ordinary LMX precedence extends C: every operation with a C counterpart preserves exactly that operation's relative precedence and associativity. LMX `:=` corresponds to C assignment `=`, while LMX `=` corresponds to C equality `==`. Additional operations extend this ordering, including right-associative power with priority 131 and its established unary boundary. `linear` is the method for left-to-right evaluation without priority comparisons at that level. Short-circuit consumption and assignment's single PLACE evaluation remain intact.

`.(depth)op` passes the existing depth input. Absence preserves the selected contract; standard Array depth 0 means maximum, positive d selects d outer axes and checks the applicable rank. A custom operation can interpret its depth argument under its own contract. No automatic second lifting of selected cells is added.

`::` consumes one DATA signature description and extracts frame-variable type requirements, ignoring names and initializers for identity. A computed declaration still contributes its type; a nested ordinary Structure does not. Public `->` keeps inputs first and final TYPE as result, with several right-side TYPEs written as one group. `int -> (double int)` describes inputs int,double and result int.

[Full grouping contract](EXPRESSION_ALGORITHM.md) · [operator shapes](../../html/LMX_semantics.en.md#operand-receiver) · [signature DATA](../../html/LMX_semantics.en.md#fn-signature).

## 6. Import, copy, merge and stored addresses

Use explicit whole sources such as `copy(@A)` and `merge(@A @B)`. Copy requires one source; merge at least two; import at least one. The common actual-sequence and receiver-role contracts apply in DATA and CODE alike. Computed source material is obtained once when demanded; computed lmx continues through the common processing mechanism.

Copy copies addresses held in storage slots into distinct receiving slots. It does not copy slot addresses, clone `{type value}` records, recursively clone target graphs or reparent methods. The target remains shared. Replacing a destination slot leaves the source slot unchanged; graph lookup reads the name associated with the new target value, without a separate slot-name binding. A permitted write to their shared record is visible through either alias.

One merge retains its model positions, replaces admitted matching slot values and appends unmatched fields in source order. The surrounding namespace is not an implicit model. The output field stream may contain repeated names. Same-name declarations remain distinct where the composition retains distinct places. Replacing a model slot within a merge updates that slot. An ambiguous reference requires an explicit occurrence prefix.

Merge deeply copies the complete used graph, including required referenced values and lexical chains to a zero parent, with one common source-to-copy map across all its admitted sources. Shared targets remain shared within the result, cycles remain cycles, and ordinary references and parent links are redirected through that map. Mutable copied material has distinct storage. Required ancestors do not become extra visible fields. A collector has its own slots and does not become a copied method's DATA merely by receiving its reference. Qualified `independent: immutable` branches retain their original physical references under the existing preflight and lifetime rules; reusable native implementation references retain their terminal implementation role. This graph-copying contract belongs to merge, not copy.

Import selects eligible root constant declarations, preserving original identities and parents. Its result goes to its surrounding consumer without a duplicate hidden import elsewhere. Ordinary groups preserve boundaries. A constructed lmx result retains its group boundary; the surrounding consumer reads its fields under the applicable field-stream contract.

A copied method pointer still uses its original parent/DATA. Independent mutable state requires explicit new records and correctly constructed DATA/CODE relationships. `sys.changeParent` changes the existing target explicitly and is visible through every alias. Copy does not create a fresh callable owner, capture frames, extend lifetimes or compile native code. Explicit arena relocation by the independent/ownership protocol retains its separate contract.

[Composition contract](../../html/LMX_semantics.en.md#composition) · [storage identity](ARRAY_STORAGE.en.md).

## 7. Message, Thread, mail, and ownership

`LmxMsg` is the closed record `{running, success, handoff_ready, graph}`.
Its graph is the language root, not a container for scheduler settings, mailboxes,
or children. `Thread` starts with the Message prefix and owns mail, scheduling,
and its single children collection. Equal prefix addresses do not turn an
ordinary Message into an executable Thread.

One executor runs a turn for a Message identity. Successful finalization publishes
prepared mail and child reservations; failure discards unpublished work without
rolling back earlier explicit graph changes. Stop requests, success, cleanup,
waiting, delivery, and entry counts remain distinct under the
[Thread/Message API](../../html/LMX_semantics.en.md#thread-message-api).

`Thread.parent` and `Thread.children` define supervision. They are not
`Lmx.parent` and do not create lexical visibility. A parent settles direct
children, each of which follows the same rule for its own children.

`post`, `send`, and `receive` share one transport. An inbox item carries its
target and donor arena together. Taking it attaches the donor under the existing
ownership contract; refusal preserves the pair. Owner-local staging/outbox and
the successful publication boundary remain distinct from the inbox monitor.

<a id="mail-only-synchronization"></a>
**Mail is the only synchronization.** No lock exists anywhere in the kernel except in the mail. Kernel code
does not use C multithreading: it is written directly with Message, the layer over the chosen C
implementations. The kernel's Threads share data only for reading: several Threads may read the same arrays, and none
writes them. Mail costs little against the work it carries, because asynchrony is appropriate only for
fairly large Structures that are actors themselves. When mail seems to slow execution down, the cause is
investigated; a lock or a C thread primitive is never a substitute
([the author's words, 16 December 2026](../DECISIONS.md#mail-is-the-only-synchronisation)).
This is how the kernel and our libraries are written. The language itself has synchronization tools: the mail is
built with them on L2, and a program may use them; a program that shares data between its Threads and writes it
does so at its own risk, and the kernel neither tracks nor forbids it.

<a id="post-between-threads"></a>
**Another L3 Thread is reached only by post; system operators are of two kinds.** Communication with another L3
Thread and with its parts that are not `independent: immutable` goes through `post`. The other Thread makes the calls
itself and returns the result by mail; there is no direct call into another Thread, and this path involves no
interpreter. The mail implementation that an L3 Thread uses receives the data of other L3 Threads correctly.
System operators are of two kinds. An operator that changes a graph of its own is not `independent: immutable`: it
lives only in the arena of the L3 Thread that uses it, or in another L3 Thread, which is then never called directly.
An `independent: immutable` operator cannot change its graph, and every L3 Thread may use it at the same time
([the author's words, 18 December 2026](../DECISIONS.md#another-thread-is-reached-by-post)).

<a id="child-end-control-cells"></a>
**A parent learns of a child's end from its control cells, not from a letter or a wait.** In its own turn
the parent's scheduler checks the control state of its direct children
([completion and supervision](../../html/LMX_semantics.en.md#lifecycle)); it sends no Message to read that
state and does not wait synchronously. `running` and `success` do not prove the end. The cell for settling is
`handoff_ready`: the child's Message writes 1 itself, as the last action of the lane that ran its last turn,
when nothing native uses its arena any more. Where no turn of the child runs, the same write is the last action
concerning the child of what drove it: the driver that stops an inline child and gives it back, or the Message
when it drops a queued turn that no lane took. Nothing reads or writes the child after that write except the
settle of the parent. That write follows every other use of the arena (release
order), and the parent's read sees everything before it (acquire order); a child that is not ready is settled
at a later step. A control cell belongs to the Message mechanism and is not a lock
([one owner, one active turn](../../html/LMX_semantics.en.md#messages)). Kernel code does not wait for an OS
thread with a join.

A Thread that waits for a letter waits with an upper limit: the wait ends at the letter or at the limit, whichever comes
first. The one that posts wakes the one that waits; the limit is there because a child marks its control cell at the
parent periodically and cannot sleep long. This belongs to the mail and is not a lock. A Thread whose box is not empty
does not sleep between its turns. The author's words of 23 December 2026, «Если есть ход с выигрышем -- делайте именно
их» ([the page](../DECISIONS.md#waiting-wakes-where-it-pays)), replace the short sleep without waking of
[17 December](https://github.com/michael0xf/LMX/blob/f0e384b29d0e/LMX_blog/2026-12-17-waiting-endturn-short-sleep-no-wake.md).

*Sources of this paragraph.* The cell is the source book's `handoff_safe`
(`provenance/semantics-sources/l1.txt`, `struct LmxMsg`; the book records that the author confirmed the flag on
15 September 2026): «1 is written by the Message itself when it has left its last turn and nothing native uses its
arena: the arena may be attached». The semantics adds that one flag such as `running` «does not prove that storage is
safe to hand off» ([completion and supervision](../../html/LMX_semantics.en.md#lifecycle)). The other sentences — the
last action, the settle as the only later access, the release and acquire order, the inline driver, the later step and
the absence of waits — are derived from that cell and from the rule that mail is the only synchronization; they are
design, not quotations.

Collection follows the live graph, Message/Thread state, mail targets, and the
single children collection. Its ownership unit is an arena chunk. Retained
`independent: immutable` branches stay in their owner's arena. Adoption must
preserve the required ownership ancestry; a refused adoption preserves the
hierarchy. The explicit preparation operation for an adoption copies obstructing
branches into the adopting Message's arena without itself changing supervision.

<a id="running-check"></a>
**The `running` check in translated code.** The translator puts the check into program code itself, at two kinds
of places only: the back edge of a loop and the entry of a method that lies on a cycle of the call graph.
Execution that does not end passes one of them without end; straight-line code and non-recursive calls end by
themselves, so a call, an ordinary method entry and a return carry no check. The checks are spaced evenly by
work: the translator weighs the loop body and reads the flag once per fixed amount of work. A loop runs in two
levels: the outer level reads the flag when the work budget of the activation is spent, the inner level runs a
span of turns without a read. The read is a direct relaxed load of `running` of the current Thread, not a call.
When the flag is 0 the method leaves by its failure path, so registered `finally` actions run; the check is not
a turn boundary. Machine modules of the kernel carry no check
([decision](../../design/plan-first-item/REVIEW-FIXES.md#p6)).

## 8. Native execution, editing, and explicit compilation

Methods and ordinary Structures use the same execution machinery. Known
native-to-native calls remain direct machine calls with the required explicit
and hidden parameters. An activation's native locals need not carry arena
value-record headers. Hidden caller-place transport preserves the observable
LMX type and write destination.

There is no load-dirty publication cycle, flush receiver, copy-back of own
locals, automatic executable-tree copy, automatic graph-edit invalidation,
or implicit compilation on a failed native lookup. The current
[call-frame contract](../../html/LMX_semantics.en.md#call-frame-20261115) and
[editing API](../../html/LMX_semantics.en.md#edit-api) define the detailed boundary.

<a id="no-graph-as-code"></a>
**The graph is data.** A program's graph is built from its text by `sys.fromLmx`, then walked, and changed only by the program's explicit operations; the
translator generates the code of the methods and never turns a program's graph into code that builds it node
by node. There is no static mirror of the graph
([one graph, methods in the binary](../../html/LMX_semantics.en.md#graph-and-methods-binary)). One tool of the
kernel, written in LMX, takes a ready LMX graph and creates LMX code that builds an exact copy of it. That code
is ordinary LMX: the translator translates it with the rest, and compiled it builds the graph without parsing.
The tool repeats the graph it is given, whole. At startup the builder reads the graph text directly.
Both builds ship with the full kernel graph and keep it in memory. The compact library embeds the text.
Commander reads it beside the executable. Removing the kernel graph from both distributions has been deferred
([startup and packaging](kernel-implementation.en.md#start-modes)). A graph built by the tool differs in nothing from the graph that `sys.fromLmx` gives
([the author's words, 20 December 2026](../DECISIONS.md#graph-tool-repeats-a-graph-whole)). A translation
whose output grows with the size of the graph instead of the size of the methods is a defect; the class that this tool creates is the exception, since it repeats a graph. Translating
the kernel, tens of thousands of lines, takes seconds, as a single-pass compiler does; minutes mean a walk
repeated where one pass suffices, and that walk is found and removed
([the author's words, 16 December 2026](../DECISIONS.md#graph-is-data-not-code)).

<a id="one-pass-reader"></a>
**Elementary structures, a one-pass parser and the graph builder.** Data in memory are elementary Structures
(`parent`, `length`, `storage`) and `{type value}` records. The parser is one pass with visibility back (the
elements already read) and up (the stack of open lists). It reads names, numbers, signs and groups and builds its
own LMX graph, which is material for the clean graph; it may use any temporary tables of its own and may build as
much of the graph in the same pass as it manages. Many parsers may run at once, each on its own memory. So a parser
never writes what has another owner: neither the names of another graph nor another Thread's arena. Its names are
data of its own graph, not rows of address-to-name: their values have no address yet, and the rows arise when the
records of the clean graph receive their addresses. Expressions are grouped in one pass: a value fills the empty operand of the
last operation or is appended; a prefix sign appends an operation with an empty operand; a postfix sign wraps the
last operand in place; a binary sign descends the right side of the open expression while the operation there has a
lower priority (also an equal one for a right-associative sign) and wraps what it reached as its left operand; a
comma or the end of the list closes the expression. `:T` after a name finds `T` back and up and writes `{T value}`;
a user operator is resolved through the operator table; its operators are registered and compiled before the graph
that uses them is built, so a definition never serves the build it stands in (the author, 17 December:
[the graph and the expressions without translation](../DECISIONS.md#graph-is-built-before-translation));
an operation of finished records and a built-in sign becomes its value when it closes. One walk over the finished
graph then writes a method, looking names up back and up and returning each node's TYPE to its caller. Besides the
parser's material there is no working graph, no log beside the graph, no second grouping, and, outside the tool
named [above](#no-graph-as-code), no code that writes code that builds the graph. Checks are elementary: the parser refuses only what it cannot read, the walk only where
it cannot write code, the checks of native L2 while running are cheap, and interpreted L2 and L3 check no more than the JVM does; that is
the maximum ([the author's words, 18 December 2026](../DECISIONS.md#graph-is-built-before-translation)).
The temporary bootstrap translated the documented language; its limits never
shaped the kernel ([the author's words, 16 December 2026](../DECISIONS.md#one-pass-parser-sees-back-and-up)).

`sys.compile([@S])` passes the address of Structure `S` as the sole element of its one Array argument. `sys.compile` and `sys.translate` each take one Array of entrypoint addresses. Compile explicitly checks/prepares the selected graph, translates through L1/C, runs its required
build/test phase in interpretation mode on the graph being accepted, and only after the tests pass invokes the host toolchain and installs
successful native descriptors in the call tables. That check phase may execute
checkers and their candidate calls; compile does not launch the selected graph's
application entry. `sys.translate([@S])` produces L1 text and diagnostics, and
`sys.check`/`sys.checkL3` return diagnostics; these check/translate operations
do not execute application code or `test` merely to obtain a source representation.

A successful compile does not rewrite already compiled direct callers. Compile
the required unit when those call sites must change. `sys.endturn` unwinds
registered finally blocks to the ordinary turn boundary; catch does not intercept
it, it does not return to its call site, and it does not itself compile, detect,
or publish edits. The documented compile-plus-endturn boundary controls when
the update is guaranteed for the next entry.

Serialization of a selected Thread includes the needed arena/call-table state.
Same-platform native restoration uses module/entry identity under the existing
serialization contract rather than serializing raw host code addresses as
portable program semantics.

## 9. Translation and acceptance surfaces

Implementation acceptance applies focused cases to the relevant parser, namespace, copying, calling, and interpreted and native execution. A successful translation is distinct
from linking, reached execution, expected refusal, or actual self-replacement.
Record the observation that a test establishes.

For binding changes, exercise native→native, interpreter→native, and interpreter→interpreter where applicable. Check values, types, addresses, initialization
state, and write destinations. A check of one returned integer cannot by itself
establish all of those contracts.

For field streams, check source preservation, separate input/output counts,
lmx expression boundaries, empty output, explicit grouping, shared targets, and the
absence of destination-as-model behavior. For declaration actuals, check retained
DATA forms without execution during passing, positional supply despite an inner-name
coincidence, explicit outer labels, ordinary admission, repeated execution, namespace
contribution, and body access to both the created item and live source-context total.

A full self-build is a separate implementation acceptance: generation 1 translates the
sources of `src/` into generation 2, generation 2 translates them into generation 3, and the
two are equal byte for byte, with actual source, toolchain and artifact evidence
([first build](#first-build)).

## 10. Document map

The detailed core library contracts are part of this specification:
[generic operations and profiles](GENERIC_OPERATIONS.md),
[generic equality/unique](GENERIC_EQUALITY.md),
[monadic constructors and bind](MONADIC_OPERATIONS.md), and
[receiver/operand lowering](OPERATION_FORMS.md). They include full reference
algorithms and acceptance observations rather than relying on external plans.

| Concern | Primary document |
| --- | --- |
| Physical records, descriptors, arenas and ABI | [L2_spec_en.md](L2_spec_en.md) |
| Parser, Frames, levels and grouping | [LMX_grammar.en.md](../../html/LMX_grammar.en.md) |
| Roles, namespaces, calls, admission and runtime semantics | [LMX_semantics.en.md](../../html/LMX_semantics.en.md) |
| Shared runtime implementation algorithms | [kernel-implementation.en.md](kernel-implementation.en.md) |
| Worked examples | [LMX_semantics_guide.en.md](../../html/LMX_semantics_guide.en.md) |
| Developer work and focused acceptance | [L2_L3_CODING_INSTRUCTION.md](L2_L3_CODING_INSTRUCTION.md) |
| Implementation provenance and historical distinctions | [implementation-notes.en.md](implementation-notes.en.md) |
| Requirements and acceptance notes | [README.md](README.md), [REVIEW_NOTES.md](REVIEW_NOTES.md) |

<a id="unified-20261122"></a>
## Unified types, sequences, and patterns

The current built-in facilities share one type normalizer, one actual-array access path, one call preparation mechanism, and the existing Expression ABI. Public prefix type constructors are []T and @T; general [] and @ declarations retain their different receiving requirements. Pattern values and callbacks remain ordinary structures. The directed checked-type table is permitted metadata, without a second graph or persistent environments. [Current integrated contract](CORE_SEQUENCES_REGEX.en.md).

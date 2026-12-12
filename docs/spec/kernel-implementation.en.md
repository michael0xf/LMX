# LMX kernel implementation specification: graph, namespace, storage, and execution

<a id="graph-records-and-execution"></a>
Written receivers, operators, modifiers and expressions, including square-bracket contents, remain ordinary LMX graph Structures. They acquire their effects in the executing CODE/frame context under the selected receiver contract. Raw graph `\`/`[]` reads and writes use the ordinary Structure/Array rules without restrictions inferred merely from those semantic roles. Uninitialized scalar/pointer places and terminal primitive declarations refer directly to arena `{type value}` records; an uninitialized payload has zero bytes, not numeric zero. An Array declaration always has its instance descriptor in value and is never such an uninitialized record. All of that information remains reachable from the graph. [Representation and execution](LMX_semantics.en.md#pure-graph-and-execution).

<a id="interpreter-jit-stages"></a>
## Shared interpreter operations and the runtime SLJIT stage

Complete the common parser and Expression grouper first. The kernel then completes one program graph, Message/Thread, directed `satisfies`, the Message-local primitive conversion table, the `test` receiver and the migration of every project script to L3. Share target selection, argument reception, physical places, owner/root lifetime, result and exit handling. Keep actor-local data out of shared machine code. Preserve level-specific checks, hidden ABI arguments, calls with a known target, and cleanup on `return`, failure, `finally` and `endturn`. The interpreter visits the chosen arm; a generator emits both control-flow arms without executing user code. Choose a walker before body entry so effects are observed once.

Every build excludes `third_party` until kernel acceptance. Full runtime SLJIT follows that boundary. Its acceptance covers all four interpreter/native call directions, explicit compilation with interpreted build tests before installation, direct known calls, fallback on unsupported targets, and separate measurements of generation time, code size, memory and run time. [Interpreter/JIT design](INTERPRETER_AND_NATIVE.md#kernel-before-jit) · [Runtime implementation and checks](../../projects/kernel-runtime.md#jit-rollout).


**Shared implementation requirement, 2026-11-27.** The target has one main LMX parser, which reads the square brackets as ordinary structure together with every expression and `{...}` region. Semantic analysis at compilation or interpretation resolves each square Structure from the graph, by its position and content, operation first ([bracket contract](BRACKET_SUBPARSER.en.md)). After parsing, every Expression consumer calls one shared implementation of semantic grouping. Duplicate parsers, independent binding algorithms and their tables are removed; independent scale adapters do not satisfy this requirement. Backend emission and actual preparation consume the common grouping result. [Architecture contract](EXPRESSION_ALGORITHM.md#single-parser-and-grouper).

**Current extension:** [types, universal sequences, generic patterns, and callable adapters](CORE_SEQUENCES_REGEX.en.md). The root specifications of this uploaded archive govern this edition; old contradictory spellings are superseded.

This is the implementation target for the standalone Fable acceptance package, reconciled through
2026-11-21. It describes required observable behavior and preserves the established machine,
arena, ABI, ownership, and explicit-compilation contracts. It is not a report that a particular
repository build implements or has passed these requirements. Dated implementation receipts are
kept separately in [implementation notes](implementation-notes.en.md).

The language contracts are the [semantics](LMX_semantics.en.md), [grammar](LMX_grammar.en.md),
and [L2 specification](L2_spec_en.md). They have priority for complete source representation, the graph-plus-method-binary program model,
R0, zero-payload uninit, and ordinary graph-fragment replacement.
The 2026-11-21 field-stream rules, with the latest author correction that import/copy/merge
always take ordinary CODE arguments, control conflicting earlier composition examples and
role-dependent source rules.
Accepted earlier contracts are retained except where these rules explicitly change them.

<a id="binding-callables-20261119"></a>
## Current call and graph baseline

Receiver and Expression spellings enter one role-aware lowering path.
P0 already carries all receiver forms; the backend resolves the canonical
operation and consumes its original actual occurrences without re-parsing
exact-name content. Attached updates normalize to `++var` / `var++` and
`--var` / `var--`, one PLACE each. The [lowering reference](OPERATION_FORMS.md)
specifies one place resolution/read/update/store path, preserved source context
and exact pre/post results. It is a reference algorithm, not a claim of a
completed production runtime run.

A callable is an ordinary selected executable Structure C. Its actual parent performs the DATA
role. `call(code)` and `call(args code)`, as well as ordinary `C()` and `C(args)`, use the common
selection, reception, binding, execution, and result mechanism. Program startup always starts
R0 as an ordinary L3 Thread beneath the stub parent, without DATA or user actuals, and executes
its CODE from the beginning. `name :: data` declares a named positional signature, not an executable
implementation. The special data name, separate data call parameter, `fncall`, and `sub` are
removed; `node` remains lexical.

**The clean graph is the full literal source, including terminal primitive leaves. All receivers
remain as written; computations and transformations are performed in the namespace.** Terminal
primitive declarations are stored directly as `{type value}` at the address held by their
Structure cell. This is their source representation, not an omission from the graph. It does
not authorize evaluation of arbitrary RHS expressions during parsing or graph construction: the
builder computes at the build stage only the final value of an expression whose every operand is
known to it and whose every operator is built in — in a type counter and in a declaration value
alike (`int: i, 2 * 3` becomes `int: i 6`) — and does not compute a value with a variable, a call
or a custom operator (the author, 12 December 2026; [the note,
section 2a](../../design/stage-3-translator/TYPE-TEMPLATE-STRUCTURE.md#type-template-general-and-concrete)).
Import, copying, merging, argument binding, and expression planning do not rewrite their source
receiver records. Ordinary explicit graph assignment can replace any receiver structure,
including `for`, `if`, `merge`, `copy`, and `import`; required recompilation uses the existing
explicit compile/endturn restart boundary rather than a separate graph-editing protocol.

The program has two parts: this complete Lmx graph and a binary containing compiled native
methods. It has no further persistent DATA copy, callable graph, or expanded program store.
`parent` and `length` in the clean graph are logically determined from the source; the remaining
contents occupy the Structure's pointer array. This does not remove the ordinary descriptor
fields or require source-text recomputation at every access.

R0 is compiled as an ordinary C method with a local pointer to its R0 graph. The interpreter
also runs with that binary R0: walking a method without a suitable native variant does not imply
a binary-free R0 or another program representation. Runtime frames, arenas, call/name tables,
mail, and scheduling remain the existing execution mechanisms, not additional program parts.

<a id="principles"></a>
## 1. Principles

1. **One source graph.** Lmx Structures and primitives represent source forms, values, expressions,
   methods, and containers. There is no second executable AST, hidden transformed program, or
   permanent resolved graph. Working activation values belong to the namespace and are not
   automatically published into source data.
2. **Record identity and record type are distinct.** An arena address identifies an object; its
   physical type is read from its record. Address ranges establish ownership, not type. A model's
   complete requirement is normalized to a canonical type description; compatibility uses
   directed `satisfies`, not object addresses or names. Normalizing a model adds no C layout.
   For a TYPE form whose counter is an expression, the builder makes one Structure with a
   system name — the written prefix sequence with every expression counter replaced by `n`
   numbered from zero in the written order, literals kept, the base under its real name — and
   the template name is duplicated in the canonical type description; different descriptions
   of one type unify to the internal (the shortest) variant, and the draft does not build
   this Structure yet (the author, 12 December 2026; [the
   note](../../design/stage-3-translator/TYPE-TEMPLATE-STRUCTURE.md)).
   A counter computed at run time — an expression with a variable, a call or a custom
   operator — makes the type general, and the general computed type has a descriptor of
   its own; the concrete type need not store the general one, and at run time the
   computed type becomes concrete (`[n]int` at `n = 4` is `[4]int`). `@(N)type` is the
   analog of `[N]type`, not of `[]type`; only an axis size can be undefined, and the
   nesting of pointers is never undefined. The graph builder knows the operators built
   into the kernel — all of them, without exception, including those written with
   letters; an expression whose every operand is known to the builder and whose every
   operator is built in is final and computable at the build stage, in a type counter
   and in a declaration value alike: `int: i, 2 * 3` becomes `int: i 6`, and the
   final primitive `{int 6}` enters the graph; numbers are untyped constants, and
   special TYPEs were created for them. A custom operator is a method of the program:
   the builder knows that it is an operation — its PRIORITY comes from the DATA of its
   target — but not its computation, so an expression with a custom operator is not
   computed at the build stage even when all its operands are numbers, and a value with
   a variable is not computed either; both stay in the graph as expressions and are
   computed when the program runs. A constant word whose record is its value, a number
   under const, is not a variable: its value is known to the builder. A value with a
   variable, a call or a custom operator the builder does not compute: it stays a
   Structure with a head executed in a frame — arrays whose sizes come from a variable,
   a call or a custom operator activate only in a frame, and in the graph they are
   structures.
3. **Stable values and canonical names.** Issued record addresses and canonical identifier strings
   do not move. A spelling has one process-local canonical string address; resolved identifiers
   compare those pointers. A native local may use ordinary machine storage and is not thereby a
   graph record.
4. **Uninitialized scalar/pointer means no payload.** For a T admitting absence,
   `uninit:T` is only its TypeRef: `sizeof(value) = 0`. Array is excluded: its
   declaration creates an instance descriptor in value.
   It contains neither a reserved T cell nor an inner T record. Frame assignment changes the
   selected execution place without changing source; a write into the clean graph into such a record is
   impossible: there is no value place. Its receiving type remains T, and absence does not mean zero.
5. **Scoped service tables.** Name resolution, selected actual maps, expression results, and copy
   maps live for the traversal, call, or operation that needs them and are released on its exits.
   They are not mandatory persisted preparation. Existing arena ownership, name, capacity, and
   call/native tables retain their own distinct lifetimes.
6. **One binding rule with receiving dynamic permission.** For a visible dynamic declaration, ordinary
   caller-namespace fields override same-named lexical sources. The caller needs no modifier for reads or filling; direct dynamic writes require source dynamic and ordinary lexical write rules. Unmarked receivers stay lexical.
   Ordinary binding kinds also apply to the selected dynamic source: an own place receives a
   value, while a binding to an external place denotes that place. Autofill, a transparent place,
   and a retained own fallback value therefore differ in ownership; they are not independent
   dynamic-binding mechanisms. Equal reads do not permit changing write ownership.
   [The common rule](LMX_semantics.en.md#dynamic-lexical-overlay).
7. **One source-to-graph boundary and two consumers.** The interpreter and translator consume the
   same clean graph. P0 and temporary construction data are not retained as a hidden fallback.
   Generated loading code initializes that same graph through common constructors.
8. **Role-directed consumption.** DATA and CODE are roles assigned by ordinary receiver contracts,
   not alternate memory kinds or parsers. `import`, `copy`, and `merge` always consume ordinary
   CODE arguments and supply fields through the surrounding namespace consumer. Their placement
   inside DATA does not change their argument role or create another argument algorithm.
9. **Explicit native updates.** Graph edits do not invalidate native or trigger compilation.
   Successful explicit compilation followed by the endturn boundary makes the prepared update
   effective at the next entry. Known native calls may remain direct C calls.
10. **Observable behavior controls optimization.** Types, selected places, initialization state,
    effects, lexical links, privacy, and lifetime must agree across native/walker combinations.
    The [zero-payload `uninit` rule](LMX_semantics.en.md#uninit-zero-payload)
    resolves P01 and supersedes the former reserved-cell and first-write retagging descriptions.

<a id="contract"></a>
## 1a. The builder and the two consumers

| Stage | Responsibility | What survives the stage |
|---|---|---|
| P0 and graph construction | Preserve written Frames, groups, order, source positions, and lexical links; construct terminal primitive records; intern names | The clean Lmx graph, typed records, ordinary address-to-name rows |
| Interpreter | Use the binary R0 entry and read the graph under current roles/namespace; execute reached operations | Program-authorized graph changes and ordinary live execution state |
| Translator | Analyze the same graph and emit L1/C/native; use common admission and expression rules | Generated code and successful explicit call/native installations |
| Generated loader | Allocate records and restore the same links/names through common constructors; restore native bindings in existing call tables | The restored clean graph and legitimate arena tables |

The functions are distributed as follows: 1) the parser; 2) the graph builder; 3) the compiler and the
interpreter — the interpreter runs before the compiler, because the acceptance implies executing `test`
statements. Types and values are created by the graph builder, not the compiler (the author, 12 December
2026; [the note, section 2a](../../design/stage-3-translator/TYPE-TEMPLATE-STRUCTURE.md#type-template-general-and-concrete)).

The loader does not need to embed P0 or keep source text as an execution reserve. A generated
initialization method constructs or restores the graph through the common mechanisms; it does
not leave a static DATA replica or a second prepared program alongside that graph. Construction
from text, `sys\fromLmx`, copy/merge results, child reservation, and mail uses the common graph
allocation and ownership mechanisms. It does not execute arbitrary initializers or `test` to
prepare future calls. Constant property acquisition, admission, or DATA consumption uses its own
ordinary namespace operation; its results do not replace source receivers.

The common P0 closing mechanism recognizes a blank physical line outside escaped content as a
complete close to the current document root, at virtual level −1. It closes open vertical and
short forms immediately, resets continuation to that root, and creates no field, call, or return.
A whitespace-only line has the same effect regardless of indentation; a comment-only line is
not reclassified as physically empty. Repeated complete closes are idempotent. LF, CRLF, and
standalone CR retain their original byte widths in diagnostics. A missing internal `)`, `]`, or
`}` is not synthesized. Mix is a separate document with a local root; a blank line there does
not close the outer document or replace the Mix terminator. EOF retains ordinary final closing.
This is a check of the shared level/closure contract, not a new parser subsystem. Serialization
and source formatting must not insert blank lines inside a block intended to continue.

<a id="arena"></a>
## 2. The arena

<a id="value-record"></a>
### 2.0. Value records

Every graph value record begins with a TypeRef, the direct reference/address of
its canonical immutable system type Structure. This applies to every primitive,
reference, Structure, Array and callable requirement. It replaces the former
integer counter/index; the pointer contains no packed flags. `value` may contain
the value itself (for primitives), an LMX header with a pointer to `storage`, or
a pointer directly, depending on the `type` field of the `{type value}` record
and the specific way the arena is organized. For Array, value contains its instance descriptor; a pointer-to-Array value
contains a pointer instead. The payload has exactly its described size. Logical size is `LMX_POINTER_SIZE + payload_size(type)`.
`uninit:T` contains only the TypeRef to its absence description, with zero payload
and no future T cell or inner record reserved. The layout is not a C union.

There are three kinds of a `{type value}` record and no others (the author's clarifications of 2026-11-30):

1. All names of the sources of an L3 Thread go into the «address -> name» table; brackets, commas and everything
   purely syntactic do not. Such a record needs a single TypeRef: `sizeof(value) = 0`; a variable without a value
   is written the same way. The address in a row of the table is the address of the slot itself in `storage`; it
   does not lie in `type`. `name` is a direct pointer to the name: an equal name is always one and the same, and
   the table reuses it.
2. A value is stored directly in `value` for a variable initialized with a final primitive (`int: i 5`) and for a
   number. A variable's type is the one declared by the receiver: `{int value}`, `{long value}`. How the value
   was written in the declaration is not kept: formatting is not preserved. For a number in an expression the
   type tells how it is written in the text: `{typeDecimal value}` or `{typeHex value}`; it is not to be confused
   with a variable's type. A number lies as a value so that the interpreter does not convert text into a number
   at every execution.
3. LMX Structures themselves, of every kind, custom ones and arrays included; the contents of `value` depend
   on the `type` field of the `{type value}` record and how the arena is organized, as described above.

A pointer to a Structure points at the Structure itself, a pointer to a primitive points at its value. Pointers
do not point at a slot.

The kernel creates as many types as it needs: a type is the address of a common description, the description is
an LMX Structure too, and its parent is not a leaf. A typed Array is a kind of Structure with a separate
description for every type of an array of primitives; it differs from a leaf in having a parent.

A leaf's value is written by one general writer and read by one general restorer: the description of the type
gives the number of bytes of `value`. There is no code special to `int` or to any other type: a ready
declaration of any primitive type (`double: d 1.5`, `long: n 7`) lies as the same kind of leaf as `int: i 5`
(the author's order of 2026-11-30).

For initialized payload address p, the prefix cell is at
`byteAddress(p) - LMX_POINTER_SIZE`. One load obtains the descriptor address.
Illustrative C notation (not a new LMX type spelling):

```c
typedef const Lmx *TypeRef;
#define LMX_POINTER_SIZE (sizeof(TypeRef))
TypeRef type = *(TypeRef const *)
    ((unsigned char const *)p - LMX_POINTER_SIZE);
```

The pointer width B = LMX_POINTER_SIZE is platform-dependent, in bytes.
Its C projection is sizeof(TypeRef), without a width constraint on size_t.
The slot contains one direct TypeRef pointer; size_t is used for sizes/lengths
and adds no field to this prefix. Align p for its payload and TypeRef. Padding precedes the prefix,
between records; no padding separates TypeRef from payload. With eight-byte TypeRef,
four-byte int and eight-byte double/reference, logical sizes are 12 for int and 16 for
double/reference. When a 24-byte Lmx header is stored directly in `value`, the record
has 32 logical bytes. The next record determines allocation
padding; uninit has only the eight-byte TypeRef in that example.

| Address | Meaning |
| --- | --- |
| `byteAddress(p) - LMX_POINTER_SIZE` | Prefix cell storing a TypeRef |
| The TypeRef loaded from that cell | Canonical system Structure describing the complete type |
| p | Initialized payload bytes; the primary Lmx when its header is stored directly |
| `descriptor.storage` | Dense elements/slots outside the primary record |

No T-payload address exists for uninit. Native locals and dense numeric Array cells
have no individual graph tag; obtain their types through their call/place/element
contracts. `@D\field` can address a genuine ready graph place, while a bare field
expression, reference-variable cell or computed declaration has its ordinary separate
meaning. Never subtract a prefix width from an arbitrary foreign pointer or local.

Type-sensitive readers, `sys\typeof`, admission, copying and GC follow TypeRef.
Former type-by-range helpers cannot classify types by ownership intervals. The
common interner maps the complete normalized LEFT to one immutable description;
names, initializer lengths/rows and reserve do not specialize it. Equivalent
`[][]int` and `[](2)int` share one reference; `[2][3]int` and `[3][2]int` differ.
Qualification and absence remain part of the complete type. A ready admitted value
is not retagged merely because another requirement accepts it. Type descriptions
have a finite bootstrapped meta-description; ordinary cycles handle their own types
without infinite allocation or a second registry. Retain every description while
live records, saved TYPE values or native entries depend on it.

The [TypeRef migration](../../projects/kernel-runtime.md#type-layout) lists old int-code sources.
Existing C teaching-runtime/native receipts are prior-ABI evidence only; production
implementation and acceptance of this pointer-prefix contract are **NOT_RUN**.

### 2.1. Chunks, ownership, and attachment

Each Message owns one logical arena with a single stream of records across its chunks. Chunks
are not grouped by value type and are never reallocated. Growth adds chunks while already issued
record addresses remain stable. The interval index identifies which arena and chunk own an
address, for lifetime, attachment, collection, and finding the owner of a name. It is not a type
index and supplies no semantic declaration role.

Within a common canonical type context, `lmx_arena_attach` transfers donor chunks
without moving records or TypeRefs and retains type-metadata ownership after the
donor is released. Existing optional capacity associations transfer with identity.
A different context/process restores complete type descriptions through interning
and relocates TypeRefs; it cannot reuse stale numeric addresses. One arena is not
accessed concurrently by several threads. Message/Thread/mail govern transfer.
`mark`/`revert` releases failed construction while preserving metadata still needed
by other live records; it does not undo unrelated prior effects. Simple mode keeps
stable addresses and does not collect.

### 2.2. Physical types and service storage

| Category | Physical payload and interpretation |
|---|---|
| Number primitive | The corresponding target-machine T value; exact scalar layout and numeric semantics follow the machine profile |
| `uninit:T` | Its TypeRef only; zero payload, no reserved T cell and no inner T record (§3.2) |
| Word | A pointer to the canonical identifier string; operators and receiver words use this same representation |
| Reference | A typed reference cell containing an address, or zero under its ordinary contract |
| Ordinary/immutable Structure | One flat Lmx descriptor with the corresponding complete TypeRef |
| Array of T | The same Lmx descriptor; its TypeRef supplies the complete element requirement T; numeric storage is dense T and reference storage is `void *` |
| Text and canonical strings | Character storage under the existing ownership and string rules |
| Address-to-name rows, capacity, call/native tables, ownership indexes | Existing service data, not hidden user fields or alternative program representations |

There is no physical executable-fn/sub category. `Name :: DATA` creates a named signature requirement interpreted by
the common requirement mechanism, while executable C remains an ordinary selected Structure.
Source roles are not inferred from a special code-memory region or from a resemblance of fields.
An already published ordinary Structure cannot become immutable in place merely by relabeling it.

### 2.3. Array allocation and element writes

An Array declaration immediately creates its instance `Lmx(parent/length/storage)`
in `value`; `type` refers to the shared canonical Array TYPE description. There
is no uninitialized Array. Primitive-element initialization is separate: allocation
does not promise zero-filled elements. Every consumed Array TYPE is materialized
or interned even when used only as the target of `@[]T` or another pointer TYPE.
A pointer TYPE refers to its target description; a pointer-only declaration does
not allocate a target Array instance and may retain ordinary uninitialized pointer
state.

If all axis lengths are specified, declaration immediately allocates fixed storage
for their product, including a zero product. This fixed Array has no capacity and
its length cannot change. If any axis length is unspecified, the Array is dynamic;
reserve is proportional to the explicitly specified axes without a prescribed
unknown-axis factor. Only dynamic Arrays have `sys\capacity`/`sys\reserve` and
admitted resize. A dynamic instance may omit its extra reserve entry when capacity
equals length, but it remains dynamic. Fixed Arrays do not obtain synthetic capacity
from length. Rank/axis constraints belong to shared TYPE; reserve and access/lifetime
context belong to the instance and do not create a reserve-specific TYPE.

Array `:=` copies elements into the existing destination storage. Exact shape,
element admission and the pre-write RHS snapshot remain required. Descriptor,
parent, TypeRef, length and storage pointer remain the destination's. Resize is
separate; passing the same Array by reference uses pointers. All ordinary pointer types support admitted target operations transparently.
For assignment, obtain RHS once and use its type and the existing conversion/
`satisfies` contract. A pointer RHS assigns the pointer itself under its pointer
TYPE admission. A numeric RHS is an address candidate: bare `@` accepts every
numeric address, and a typed pointer checks that address against its target
requirement. Addresses are stable; the TypeRef immediately before the target
value supplies the type used by `satisfies` and the conversion table. Zero is
admitted by this same address contract and resets the pointer; it is not a
separate assignment rule. Failed address admission does not fall back to writing
the numeric value into the pointee. A nonpointer, nonnumeric Array RHS instead
copies elements into the existing target Array storage. Never dereference a
pointer RHS to find another assignment interpretation or obtain RHS twice.
Repeated pointer depth preserves the full receiving requirement. An absent/null
target cannot supply a write-through place. `lmx-link` has a distinct TYPE and
translation contract; use explicit `@link` for the target address supplied to an
ordinary pointer. [Pointer assignment](LMX_semantics.en.md#pointer-assignment).

See [declaration](ARRAY_STORAGE.en.md#array-declaration),
[fixed/dynamic](ARRAY_STORAGE.en.md#fixed-and-dynamic),
[TYPE materialization](ARRAY_STORAGE.en.md#type-materialization) and
[element assignment](ARRAY_STORAGE.en.md#mutation).

Equal normalized requirements share one TypeRef: `[][]int` equals `[](2)int`,
while `[2][3]int` differs from `[3][2]int`. Initializer rows validate rectangularity
and flatten in order; they do not specialize TYPE or persist hidden shape. TYPE
plus length can determine one unknown extent by exact division by a positive
known product. Multiple unknown extents remain unknown. Flat access remains
available; only an operation needing missing dimensions diagnoses them.

Type admission is directed and does not retag an actual value. It is separate
from copying elements into an existing Array, which additionally checks its
prepared destination shape and keeps its destination TYPE. `[2][3]int` can satisfy
the flat requirement `[]int`; six elements in `[]int` do not establish the reverse
requirement. Pointer passing preserves the original object. Neither admission
nor assignment replaces an Array header.

Copy preserves stored addresses in distinct graph slots without cloning their
targets; merge retains its separate deep-copy/internal-reference/parent-map
contract. Fresh construction and restoration create instances under the same
fixed/dynamic rules. Restoration interns TYPEs and relocates references; same-
context attach preserves identities. Only a dynamic instance transfers/releases
an optional reserve association. Fixed storage never acquires capacity. Cached
backing addresses still require valid ownership/lifetime after a permitted move.

An L3 Array-element reference retains the descriptor and index, deriving the
current element address from them. An L2 pointer remains a raw address. Neither
representation adds per-element TYPE prefixes to dense storage. Production
P0/translator/runtime acceptance of this revision remains **NOT_RUN**.

### 2.4. Collection

GC follows reachability from the live graph, Message/Thread state, mail, and live execution roots,
including call-local places, pending actuals/results, and the state needed by active cleanups or
continuations. It reads graph record types rather than classifying addresses by type. It follows
Structure/reference-Array slots, reference cells, parent links, and necessary ordinary metadata.
Dense numeric Array payloads are not scanned as pointers. A transient mark bitmap belongs to the
collection pass; it is not an initialization-state bitmap for language places.

Address-to-name rows survive for live named records and are removed for dead ones. TypeRef-only
uninit records have no payload to scan. Graph-field replacement follows ordinary reachability;
an old fragment is not retained or transformed merely because it previously occupied that field.
Required model dependencies of an admitted live value
remain live for the operations needing that correspondence, without retaining an expired admitting
frame. Typed scalar metadata and source/profile dependencies remain live where their physical
objects require them. An `independent: immutable` branch is retained by its owner under the ordinary
contract until that ownership ends; a separate allocation pool alone grants no retention right.

Collection does not compact live records. Chunks with no live records may be released; reuse of
free storage must preserve every still-live address. Temporary borrowed spans detach before their
owning scratch storage is rewound or freed; scratch words are not assumed to be graph edges.
Unloading a module with externally retained branches needs its own existing ownership contract,
not an invented global store.

<a id="lmx"></a>
## 3. The Lmx graph

### 3.1. The flat descriptor

| Field, in order | L2 type | Meaning |
|---|---|---|
| `parent` | `@Lmx: parent` | Actual structural parent, zero at a graph root |
| `length` | `size_t: length` | Structure field count or Array element count |
| `storage` | `@: storage` | Address of element storage |

No VoidArray, native reference or capacity is embedded in the header. A reference
points to the header start, preceded by its record TypeRef. Structure storage
holds `void *` addresses of typed arena values; Array<@> stores raw pointers.
Equal width does not imply bidirectional type compatibility. Numeric Array<T>
holds T directly; pointer slots cannot be cast into numeric storage. An lmx link
stores the target Structure's address without allocating or copying its header.

An L2 slot/element address is `void **`/`T *` and remains valid only while its backing storage is
not relocated. Native L2 indexing emits its offset without automatic bounds checks; interpreted L2 uses the checked wrappers. Negative Array indexing is not a valid from-end access. Relative negative offsets belong to pointer arithmetic under its allocation/lifetime contract. L3 reduces
adjacent indexes to one linear index and checks it against current length. An L3 Array-element
reference holds the descriptor and index, never a stale storage pointer. The distinct L3
primitive-pointer type uses the common typed-reference/uninitialized foundation. Arbitrary finite
pointer depth and Array rank do not require separate algorithms for each depth or rank.

`lmx` is the distinct **lmx-link** TYPE referring to the Array representing an
existing LMX Structure. It is neither that Array value nor an ordinary pointer
TYPE. In code, both the link and explicit `@link` have the same value: the address
of the target Structure. Their TYPEs and translation rules differ. `@link` yields
an ordinary pointer to that target, not the address of the link cell and not an
extra pointer level. Ordinary `@p`, where p is an ordinary pointer variable,
continues to address p's cell. A consumer that explicitly accepts a link value
copies that reference without allocating another `parent/length/storage` header.
In an argument list, a data link is processed within its own region under [the common Expression rules](EXPRESSION_ALGORITHM.md#expression-data-group).
`[]lmx` stores lmx-links; `[]@` stores raw void-pointer values and `[]int` stores
ints directly. Dense elements have no individual `{type value}` prefix.
Structure storage holds addresses of the value parts of typed arena records.
Its name table maps names to **slot addresses**, not the addresses held there.

`lmx` → `[]@` exposes target storage. `lmx: entries myArray` links the same
Array; `[]@: entries` copies its elements into destination storage. Raw `[]@`
slots remain pointers; reading one as `lmx` checks its arena address and target
type. A typed Array pointer yields its target in Array context and its value/TYPE
in pointer context. Indexability alone does not validate a graph record.
Named Array writes copy admitted elements into existing storage; ordinary pointer writes
use pointer/address admission or target-write behavior from the obtained RHS type,
including numeric-address conversion under `satisfies`. Raw `[]@` element
writes replace the stored address while preserving the slot's name. Dense int
element writes store ints. [Storage contract](ARRAY_STORAGE.en.md#direct-storage).

<a id="get-descriptor"></a>
### 3.1.1. Actual header addresses

`sys\descriptor(S)` for an ordinary Structure/Array value returns an ordinary Structure containing its three live primary field addresses:
`Lmx **` for parent, `size_t *` for length, and `void **` for storage. With no explicit S it selects
the current launch's DATA under the ordinary default-argument contract, including inside inline
control bodies; code must be selected explicitly. R0's lack of DATA is not repaired with a
synthetic self binding or empty Structure.

Dereferencing a returned address writes S's actual field; assigning a field of the returned
Structure changes that result's pointer. There is no proxy, copy-back, or duplicate descriptor.
Writing length alone allocates nothing; coordinated resizing applies to dynamic Arrays. A fixed Array length cannot change, including through the returned raw address.
The result has no native/capacity fields. The address of S.parent may numerically equal S, but a
`Lmx **` access still addresses that field, not another standalone Lmx. Taking an address neither
extends lifetime nor transfers ownership.

`@x` addresses the selected logical place: the current activation's own cell or a transparent
caller place. `@D\x` addresses an explicitly selected ready graph field. A computed declaration
`int: x getValue()` is the Structure `int`: the path `@D\int` addresses the declaration record and
does not execute getValue. By contrast, addressing an own computed input obtains the value under
its normal consumption rule and uses its local result cell. `node` is the lexical operation; it
is not a substitute spelling for every explicit DATA path. [L2 addresses](L2_spec_en.md#lowlevel-address).

`sys\typeof(obj)` returns the direct TypeRef to its canonical immutable system
Structure. The more specific canonical system-TYPE contract makes
`sys\descriptor(sys\typeof(obj))` return that **same description**. It takes
precedence for canonical TYPE objects, not for a user Structure selected by name
or a similar field layout. There is no integer-code lookup, cast of an arbitrary
int to metadata, copy or per-object descriptor allocation. The common description
contains the complete normalized LEFT, declared dimensions, actual storage rules
and compatibility. It contains no instance reserve or initializer-inferred extents.
For a dynamic Array, `sys\capacity(obj)` reads the optional reserve entry or returns
length when it is absent. Fixed Arrays have no capacity. Missing dimensions stay unknown unless TYPE plus
current length determines them.
Saved TypeRefs remain valid and immutable; reserve/resize does not change them.
The ordinary object overload and no-argument DATA default remain intact.
[Normative TYPE contract](ARRAY_STORAGE.en.md#type-descriptor),
**DOC_SPEC_ADDITION_ONLY**, production acceptance **NOT_RUN**.

<a id="header-receivers"></a>
### 3.1.2. Header and service queries

Here `S` is a variable holding a pointer to a Structure or an Array value accepted by the query. For a named Structure `Tree`, write `parent(@Tree)`.
`parent(S)`, `length(S)`, and `sys\storage(S)` directly read the three fields. `sys\native(S)`
queries the existing call tables for the ordinary descriptor of native variants, or zero when
absent. For dynamic Arrays, `sys\capacity(S)` reads the optional reserve entry
or returns length when it is absent, without allocation or a different TYPE.
Fixed Arrays have no capacity and this query does not apply to them. These queries execute no target
code and create no auxiliary descriptor. Their zero-argument forms select current DATA by the
ordinary contract; they do not give R0 artificial DATA.

For dynamic Arrays, `sys\resize(S,n)` changes length and provides storage;
`sys\reserve(S,n)` ensures reserve only. Fixed Arrays have immutable length and
no reserve/capacity contract.
Ordinary source paths `S\parent`, `S\length`, and `S\storage` select written fields;
there are no pseudo-fields. Renaming a header's size/data to length/storage does not rename every
unrelated technical structure. Call takes args/code, and `node` retains its lexical context.

<a id="change-parent"></a>
`sys\changeParent(@Struct, @Parent)` stores `Parent` into the `parent` header field of `Struct` and
changes nothing else. Merge initializes parents of copied Structures through its common map; copy retains original targets and parents.
`moveField` moves a Structure in the lexical tree: it stores its address
into the element `Parent[index]`, changes `parent` and empties the element of the former parent.
Both methods are thin operations over the header and the elements; they introduce no new field,
table or mechanism. In the array role a Structure is assigned as is, directly by indexes and
addresses: `myStruct[0] := templates[0]` stores an address without a copy, and a `{type value}`
record has no parent (the author's clarifications of 2026-11-30).
[Norm](LMX_semantics.en.md#system-change-parent).

<a id="system-indexof"></a>
### 3.1.3. A field's physical index

`sys\indexof(field parent)` returns the physical index of the unique reference occurrence among
parent's immediate elements. Absence or multiple occurrences fails under the ordinary failure
rules. `sys\indexof(field index parent)` selects zero-based occurrence index of that same
reference and returns its physical index. If the reference occurs at positions 2 and 5,
occurrence 1 returns 5. Both forms require parent explicitly; neither has a zero-argument form.

Lookup compares field identity, not an equal name or primitive value, and follows no nested
Structure or graph reference. Structure and Array<@> share immediate-element access. This needs
no reverse-index registry or per-write maintenance.

<a id="primitive-storage"></a>
### 3.2. Primitive places and exact scalar ABI

A terminal `int: x 10` inside S is an int record with value 10; S's slot points at the value and
its address-to-name row names x. It is not a receiver Frame with an extra int child. Thus its
path is `S\x`. A nonterminal declaration with a computed RHS retains its written receiver record
in the source graph; ordinary namespace consumption obtains its result separately. Modifier and other receiver records are
never flattened just because they contain a primitive declaration.

**P01 — resolved by the author, 2026-11-21.** `uninit:T` is its TypeRef alone:
`sizeof(value) = 0`. There is no inner T record, preallocated T cell, unwritten T payload, or
extra pointer to such a cell. The logical receiving type remains T, and absence is distinct
from an initialized T value.

The clean graph is the complete literal source representation, including terminal primitive
leaves represented directly as `{type value}`. An assignment in an execution frame changes the selected
namespace place and leaves this source graph unchanged. In contrast, a write into the clean graph
stores the value into the `{type value}` record of its addressed field. For source `int: novalue`, the write
`struct\novalue := 5` is impossible: `{uninit:int}` has no value place, an assignment does not change a type,
and the translator and the interpreter reject it; such a write would break the printing of the graph by
`sys\toLmx`. With `int: i -1` the write `struct\i := 0` is possible. Only the physical write
`struct[0] := 0` replaces the reference in `storage`.

This follows the [semantics](LMX_semantics.en.md#uninit-zero-payload)
and [L2 representation](L2_spec_en.md#uninit-record-control). The old question's
[anchor](implementation-notes.en.md#uninit-layout-conflict) is retained as a resolved decision.
Stable Structure descriptors and descriptor/index Array-element references are independent
contracts; they do not turn an absent primitive into allocated payload storage.

The ordinary typed-absence value is `nil: T`, or `nil` where inferred; nil checks observe the
place's real initialization state. `required` separately demands the current call's explicit actual. No initial zero, random value, or special blanket error is
invented, and no nonexistent payload is read merely to inspect absence.
An omitted input is not automatically required solely because its description has no default:
requiredness is the receiving declaration's ordinary contract.

An assignment to an own call-local place does not write the source graph. An assignment through
a transparent caller place updates the caller's selected execution place and initialization state immediately.
`D\x := value` replaces the fragment at the explicitly selected graph place. None of these is copy-out on return.
Signature descriptions themselves are not mutated when a call fills its own actual places.

The existing exact scalar carrier `LmxScalarABI {size, init, copy}` describes access to a C
scalar object. Generated type aliases and typed init/copy callbacks come from the primitive
source description. Equal C spellings may share access callbacks while retaining distinct LMX
source requirements. None/void has no cell; an opaque FILE is not assigned a guessed scalar ABI.
ABI size and callbacks are representation data, not an LMX model or a substitute for source type.

Preserve the separation of `scalar_abi`, `physical_profile`, and `source_type` from ordinary
model/reference/referent information in the existing value transport. A typed machine object
must have a known lifetime and owner when retained; an automatic C local's address cannot be
made persistent merely by storing it in a reference. A suitable immutable cell can keep its
identity, while a copied scalar requires the correct destination ABI and protection checks before
typed copy. An absent value is transported by its TypeRef without reading or reserving payload bytes. A source fact
or equal C spelling alone does not prove physical storage compatibility, and an ABI match is not
semantic conversion. Ordinary graph slots remain `void *`; aliasing them through `Lmx **` does
not change the actual stored representation.

### 3.3. Source expressions and operation results

For `x + 1`, the ordinary structural representation retains the written name x, operator word +,
and primitive value 1. Heads and path/name components retain canonical word strings; no numeric
opcode, `LmxOp`, or special code-memory type is introduced. Written Frames, groups, and their
parent/order/length relationships survive parsing. A path-head call and a path assignment are
distinguished through the common structural form and consuming role, not a private parser.

**Numeric power clarification, 2026-11-27:** `sys\priority("**") = 131`, with derived RHS minimum `131`; the common grouper admits equal-level power on the right. This value is `max(110, 130) + 1`, strictly above multiplication and the prefix-sign argument threshold. `2 ** 3 ** 2` is `512`, `2 * 3 ** 2` is `18`, and `2 ** 3 * 4` is `32`; existing unary asymmetry and low assignment priority are retained. [Derivation and implementation status](EXPRESSION_ALGORITHM.md#power-priority).

After P0, common expression analysis determines grouping, priorities and value
dependencies in the namespace. LMX precedence is a superset of C precedence:
all corresponding C operations have identical relative precedence and associativity.
LMX `:=` corresponds to C assignment `=`, and LMX `=` to C equality `==`.
The additional power operation `**` groups to the right and retains its directed
relation to unary operations. Assignment has low priority and associates right.
When a consumer needs the result of an embedded assignment, the assignment
executes with its full grouped RHS before the consumer without gaining a higher
priority.

`f(1 + (v := 2) + 3)` therefore writes 2 to the receiving call's v and supplies one positional
actual 6. A standalone named actual
occupies its own position; an embedded assignment does not. Available destination/shape checks
precede effects, and needed places exist when actual expressions access them. Effects occur once
per operation occurrence in that dynamic evaluation; the result is retained for its consumer,
not replaced by a later read of a mutable destination. `v := v + 1` reads the old right-hand v
normally and does not recursively demand the assignment itself.

Short-circuit consumers request only their reached operands. There is no eager pass over all
groups or assignments. A new invocation, iteration, condition check, or `sys\eval` performs a
new evaluation. These temporary results are not cached as fields of the source graph. Native
emission uses this same analysis and may order statically known dependencies directly.

<a id="operand-contract"></a>
### Ordinary operand methods and demand

The resolved method's actual DATA is checked against the operator templates.
Check the bilateral template first, then the unilateral templates:

| Form | Supplied inputs |
| --- | --- |
| Infix | left, depth, right |
| Prefix | depth, right |
| Suffix | left, depth |

`right` is one argument, possibly an Array or a group. After single-element
wrappers are simplified, an empty or multi-field group goes to the operator
as one argument; the operator determines how to consume its contents. There is no variadic right tail
or `PASS_ARGS_AS_IS` field. `PRIORITY` remains the ordinary ready metadata for
priority grouping. The `linear` receiver processes from left to right without
priorities; the former `prefix` and `infix` notation switches have been removed.

Grouping selects source occurrences without executing them. Each operation
consumes values, places or unevaluated expressions under its contract. A data
link S is grouped within its own region: with `S: 2 + 3`, `10 * S` means
`10 * (2 + 3)` and yields 50. In `1 + 2 + S1 S2 + 4`, the space between
S1 and S2 separates two Expressions when S1 and S2 are data, not operators.
With `S1: 3` and `S2: 5`, their results form the LMX group `(6 9)`.
Each result occupies one position, even when it is itself an Array.
Every group is an LMX Structure and Array. During runtime Expression
evaluation, the grouper removes single-element wrappers: `(((1)))` → `1`,
while `(((1 2 3)))` → `(1 2 3)`. An empty or multi-field group remains
one occurrence. The source graph stores every Structure as written. Known material is analyzed without execution; a computed result
retains its occurrence. Unused inputs are not evaluated and completed
producers are not replayed. Pass a whole Structure address as `@Struct`;
TYPE, DATA, WHOLE and source contracts are retained.

The method keeps its declared result type. Addressable scalar results use the
existing typed storage bridge where required; dense elements/native locals do
not acquire mandatory per-value wrappers. Explicit `sys\eval(fragment)` runs
the same evaluator in the source occurrence's original active context. Each
explicit invocation is a new evaluation; dereferencing is not execution.
Passing a fragment does not extend its activation's lifetime. `sys\name` and
`sys\priority` keep their existing name/metadata query contracts.
[Grouping](EXPRESSION_GROUPING.md) · [Depth](OPERATOR_DEPTH.en.md).

### 3.4. Callables and namespace

<a id="call-receivers"></a>
### Structural call and filling DATA

Resolve the target Structure first; its actual `parent(C)` supplies DATA and
result requirements. An ordinary method call is `C()` / `C(args)` or the
receiver form `C: args`; a bare atom is a `lmx` link, not an implicit call.
Same-named Structures remain distinct and require explicit occurrence selection,
for example `owner\[1]method()`. Actual types or alternative readings do not
select another same-named method.

The built-in launch forms retain their explicit inputs:

| Form | Target | Explicit target actuals | DATA |
| --- | --- | --- | --- |
| `call(@C)` | C | None supplied | actual parent(C) |
| `call(@A @C)` | C | Supplied argument container A | actual parent(C) |
| `C()` | C | Empty argument sequence | actual parent(C) |
| `C(args)` | C | Commonly processed written arguments | actual parent(C) |

`call`'s parameters are `args` and `code`; `call(code := @C)` supplies the
required target explicitly. No call substitutes another DATA parent. `NewContainer: ExistingCode`
retains a link to ExistingCode and its original parent; copying that link does
not clone or reparent the method. `node` retains its actual lexical source.

The frame already contains the DATA variable places in declaration order before
actuals fill them. The common grouper first identifies separate Expressions,
then processes each group within its own region. A data link and a computed
result retain their occurrence. Every group is an LMX Structure and Array;
during Expression evaluation, single-element wrappers are removed until an
atom or the empty or multi-field group itself is reached. The source graph
stays as written. [Rule and examples](EXPRESSION_ALGORITHM.md#expression-data-group).
The resulting actuals fill the known DATA places in the established order.
An operator consumes exactly its declared sides; types, WHOLE and source
contracts are unchanged. Explicit `@Struct` passes the whole Structure address.

A standalone `name := value` maps to that named DATA place. If it is the current
position it also advances the positional counter; otherwise it disables further
positional supply. Unknown names, duplicate supply and excess actuals are
errors. Demanded operations execute once in the original context and order;
unused arguments are not executed to decide a target. The active DATA frame
is reused under the existing rules, while every CODE activation retains its
own locals/control/result. [Full call contract](LMX_semantics.en.md#call-receivers).

<a id="fn-signature"></a>
### Named positional signatures

`name :: data` consumes DATA only: one declaration identifier and one complete
description. It extracts ordered **frame-variable type requirements**, not
just terminal leaves of the source graph. Thus `int: x f()` contributes one
int input although its declaration is a nonterminal Structure; f is not run.
An ordinary nested Structure definition contributes no input. `return` is the
result, not another formal. Names and initializer values are ignored for
signature identity; complete pointer/Array requirements and computed-type DATA
positions remain present.

```lmx
SumSignature :: (int: a; int: b; return: int)
SameSignature :: (int: first 7; int: second defaultValue(); return: int)
f :: (int -> (int int))
```

The first two have the same ordered int/int→int requirement without executing
defaultValue. The `->` constructor reads input types first and the result type
last: its left TYPE is followed by one right TYPE or by the types in one right
group. Thus `int -> (int int)` describes two int inputs and an int result.
`::` retains assignment priority and `->` addition priority. The grouped right
is one operator argument; neighboring ungrouped types are not extra right inputs.

A signature-constrained callable keeps the established public-label-to-position
mapping. Names may label explicit actuals, but neither names nor defaults reorder
or change the signature's type positions. Defaults, requiredness, dynamic policy
and body belong to the selected implementation. An ordinary structural model
matches only used fields, by name. This is one `satisfies` engine, not target
overload selection or an evaluator for DATA. [Signature contract](LMX_semantics.en.md#fn-signature).

<a id="declaration-selection"></a>
### Target resolution and the prepared actual sequence

The visible name/path selects a concrete target; same-named Structure
occurrences require an explicit index. The target's DATA variable places and
order are known before filling them. Two same-named variable declarations at
one level are an error, not a last-wins overlay. Reexecuting one source
declaration in a loop or another call is distinct from duplicate declaration.

There is one common argument sequence, not W/E candidates. Type-driven `lmx`
expansion and operator consumption adjust that sequence at the current position.
A produced `lmx` is processed after demand obtains it; the grouper must not
execute unused actuals to precompute its final shape. Named/positional filling
uses the prepared DATA positions and preserves source-order effects. Required
admission and existing implicit binding act on that selected target; they do
not search for another declaration. [Current rule](LMX_semantics.en.md#declaration-selection).

<a id="binding-places"></a>
<a id="dynamic-binding"></a>
### Receiving `dynamic` and ordinary logical places

The receiver opts into contextual binding: **a visible `dynamic` declaration permits fields of the caller namespace to override same-named lexical sources. The caller needs no modifier for reading or own-place filling; a direct dynamic write to its selected place additionally requires source `dynamic` and the ordinary lexical write rules.** Unmarked receiving names are lexical; an ordinary omitted input is not auto-filled merely because the caller has the same name. This is the existing common resolver and the ordinary declaration/place model. [Full contract](LMX_semantics.en.md#dynamic-binding).

`dynamic: int: x` combines dynamic permission with an ordinary explicitly typed declaration. `dynamic: x` is a full declaration with a computed type. In the actual DATA/parent either is an argument position; in CODE either is an ordinary own local. Reflection, signature matching and partial application retain that position and the written type computation. They must not omit it, pretend it is a free-name-only mark, or substitute universal `@`. Types are determined by the ordinary admitted actual/source rules, using the original declaration and its context.

`dynamic: x` has no separate non-dynamic counterpart with a computed type: type computation and receiving dynamic permission form one declaration. `dynamic: int: x` keeps dynamic permission and fixes int. This does not restrict computed values of explicitly typed variables or ordinary type expressions.

For `dynamic: x`, `type` in the received `{type value}` gives the actual type. Translation rejects a use if its required `satisfies` is known to return `0`. The interpreter checks the reached operation against the actual type. Native L3 checks any outstanding type requirement before that operation. Both setters and the operation methods for a declaration with no written type belong to `sys`. The interpreter at both levels and native L3 use the same checked wrappers with `satisfies` and `throws`. Native L2 calls the method core without those checks and uses the actual type to perform the action. [Computed type and admission](LMX_semantics.en.md#dynamic-binding).

<a id="binding-autofill"></a>
**Own input/local.** An already available place of an applicable active lexical DATA is retained; an uninitialized source-graph record does not cancel that binding. For a new own place with no such source: explicit actual → own data/initializer → filling from another caller namespace only for receiving dynamic → uninitialized/unresolved state if no admitted source exists. A computed initializer is not absent because it has not run. Own places keep their own writes. An explicit actual and a default are not replaced by a same-named caller local. Input `required` demands the current call's actual before CODE; neither an own default nor a retained value nor hidden binding replaces it.

<a id="required-explicit-actual"></a>
### Explicit supply for a required input

The author's clarification of 2026-12-05 makes `required` demand the corresponding input's explicit actual **on every call**. A default or other declaration data, an initialized retained DATA place, lexical or dynamic sourcing, and assignment do not replace supply in the current call. DATA checks this before CODE; reached CODE `required: x` checks the same current call's input-supply fact. An own CODE local receives no input actual: its initializer cannot satisfy `required`. This is not a value-readiness check. Ordinary unmarked inputs keep their optional/default/binding contract; ordinary type admission detects invalid consumption of `uninit:T`. An uninitialized source-graph field and an initialized lexical place in an active frame are distinct. [Full rule and observations](LMX_semantics.en.md#required-receiver).

<a id="binding-caller-place"></a>
**External place.** A dynamic declaration in a more distant lexical ancestor can be external to the current call's own DATA/CODE. Its reached use may bind to the immediate caller's place; then an admitted direct dynamic write acts on that cell, and `@x` addresses that cell. The direct write requires dynamic on the source declaration as well as ordinary lexical write rules. A declaration inserted in the current CODE is instead own, even when written without a type. Type spelling does not decide ownership. The target's admission and const/immutable contracts remain in force; address-taking extends no lifetime.

<a id="binding-fallback"></a>
**Retained value.** A dynamically enabled external name without a selected immediate caller place follows the available caller chain, then lexical lookup. Lexical lookup preserves the existing place of an applicable active outer DATA owner ([DATA frames](#retained-data-frame)). Only source fallback without such an active owner produces an own working value rather than an alias. For reference values the reference is retained, not a deep copy of the referent. Unmarked receiving names do not search the caller chain.

<a id="binding-chain"></a>
**A → B → C.** A supplies ordinary available fields. C's receiving declaration controls whether it searches the chain. B need not declare a name just to forward it. If B does not consume it, C's retained fallback value does not write into A; if B holds an own copy, C may address that copy; if B already addresses A, C may address the same place. Each consumer needs its own applicable dynamic declaration. No separate source export marks for reading or transitive descendant-requirement closure are introduced; a direct dynamic write still requires dynamic on its selected source declaration.

**Modifier change; ordinary calls and places.** Receiving dynamic permits lookup. Source dynamic permits a direct dynamic write to the selected caller place only where the corresponding lexical write would be allowed; a plain source still supplies reads and own-place filling. The usual admission, `const`/`immutable`, initialization, and lifetime conditions apply to that execution place. Missing write permission refuses that write without selecting another place, creating a copy or adding copy-back. Own formal/local writes remain own. Explicit paths and explicitly passed references retain their ordinary write rules without requiring source dynamic. A write into the clean graph `S\x := v` assigns a value to the field, and the field keeps its declared type; it differs from a write of a frame variable in that the latter is not published to the graph. The physical write `S[n] := v` follows the array rules for the execution mode. An assignment does not change the type of the place; the translator, the interpreter and native L3 track it by `satisfies`. This inverts the old modifier policy without changing call selection, namespace/frame construction, place ownership or the common resolver.

<a id="private-binding"></a>
<a id="private-examples"></a>
**Removed receiver.** The former `private` receiver is removed; these anchors remain only for old links. The current default is lexical receiving, with explicit `dynamic` opt-in. Do not replace the old modifier mechanically with dynamic. Removing its wrapper also changes source-graph paths; new dynamic wrapper records retain their ordinary written paths such as `S\dynamic\x`.

Source lookup does not merge namespaces or modify the lexical graph. Explicit paths retain their targets, and actual parent links are unchanged. Interpreter and native use the same declaration, source and place rules; native bridge locals do not become an extra language caller.

<a id="retained-data-frame"></a>
### Reusing DATA while invoking CODE

DATA is the selected CODE's actual `parent(C)`, possibly `0`. Every invocation has separate CODE locals/control/result. At any call depth, when the retained execution context already has an active frame for that DATA, its DATA places are reused; otherwise the ordinary call creates them. Same-level methods with the same active DATA are one example of shared argument places. A source-graph pointer alone does not share an activation across unrelated contexts or Threads.

Every call repeats the existing ordinary actual-selection, evaluation, binding, admission according to the execution mode, and applicable `required` mechanism over those places. An admitted explicit actual updates the shared DATA field in the namespace/frame, not its source-graph declaration/default. An omitted actual keeps an existing value or retained computed description; it does not reinstall a source default. Default, dynamic-fill and uninitialized rules apply where no source/value is established. Signatures, arity and optional inputs are unchanged; all DATA fields need not be passed explicitly. Only a `required` input demands a new explicit actual on every call, regardless of its ready DATA place. Calls do not restore old DATA values at return or copy them back into source graph. Recursive calls follow this same reuse rule, without a fresh-DATA exception; a caller can explicitly keep a needed old value in its own CODE local.

Active outer lexical DATA owners are retained at arbitrary depth and across descendant branches. Own declarations still shadow farther owners; inactive intermediate DATA is not initialized. A saved CODE reference does not keep an ended frame alive, and an independent later call does not reuse an ended activation. Executable CODE declares no nested functions and implicitly captures no non-dynamic CODE locals. Explicit values/references/addresses and passed RAW/body source contexts keep their established contracts. See the [full DATA-frame rule](LMX_semantics.en.md#retained-data-frame) and [paired witness](examples/data_frames/README.md#own-and-retained-outer).

<a id="call-frame-20261115"></a>
### Call-local declarations and passed forms

Each independent call has its own namespace. At method entry the runtime only binds the arguments and starts CODE.
The walker resolves bare names in order in both DATA and CODE, including the names of Structures and callables.
Direct paths from already available Structures can link to later fields and form cycles during clean-graph construction.
A variable, including a reference to a callable, is visible from its declaration.
Until an inner declaration is reached, ordinary outer lookup applies.
A variable declaration in a genuinely nested scope creates its own place and
shadows an outer name. A call rejects two distinct variable declarations of the same name at one level in its DATA or CODE. Reaching one original declaration again in a loop or a
later call follows that declaration's ordinary initialization/update contract;
it is not a second source declaration. On leaving the inner scope the outer
place and its binding policy remain. A future local declaration does not mask
an earlier outer-name use. Same-named ordinary Structure definitions may coexist
and require explicit occurrence indexing; this does not admit duplicate variables.
Explicit graph paths retain their visibility/access and do not execute a selected
initializer merely by reading its record.

<a id="declaration-arguments"></a>
A place-declaration receiver supplied in CODE arguments is read as DATA and preserves the form,
not as a call to execute while passing the argument. The declaration is an ordinary Structure
actual, not its initializer's computed value. Without an outer named assignment it is supplied
at the current positional input under ordinary admission. An outer `formal := declaration`
selects that formal and supplies the same whole form. The internal declared name is never
looked up among receiving inputs, even if it matches one, and does not redirect positional
supply or replace another input's description by name. Only the written outer actual label uses
the public-name/position map through signature interfaces. Interpreter reception and native lowering
have no found-name/absent-name branch for the declaration's internal name.
Common sequence processing and the parser remain; passing the DATA form executes no initializer.

Executing the accepted form logically supplements the receiving execution's root namespace. Its
first reached execution establishes its typed place; subsequent executions reevaluate its RHS
and update that same root place. The stored form stays callable again. An associated body from
the same original argument Structure uses the established place rather than creating a computed
copy or evaluating its initializer merely on entry/read. The body's physical parent remains the
source argument Structure, not the library method. Truly nested scopes still shadow normally,
and independent receiving calls do not share mutable locals through the source graph. The
associated body also retains its original active source-context places: in a demo that accumulates
`total += item`, `item` is the established receiving-root place and `total` is the live place of
that demo. The body does not replace total with a generic fallback copy or a new closure; the
existing associated-body context and its lifetime rules carry these two bindings.

This rule is determined by the resolved declaring head. Ordinary `Producer()` and
`Producer: argument` remain CODE calls when Producer is not a place-declaration receiver.
Ordinary Structure/reference values do not automatically publish all their fields into the root.
For the exact inline-shadowing case of the [control example](LMX_semantics.en.md#inline-declaration-control), the inner no-RHS place is `uninit:int`:
an inline lexical scope adds no callable caller, and the stated actual caller has no x.
Ordinary type admission rejects a reached use of `uninit:int` as int; the distinct outer x remains 5. This is
derived in the [notes](implementation-notes.en.md#inline-declaration-control), without a new
initialization source or global outer-local copying rule.

### 3.5. Names, receiving views, and source facts

Word occurrences in heads, paths, expressions, and actual labels remain words in the source graph; a composed head retains its complete written structure. The
consumer resolves them through its current namespace and lexical/dynamic contracts. The builder
does not bake a hidden future binding into a word or expand a mention of a known Structure.
`Struct1: Struct2` contains its written mention/reference rather than copied fields; Struct2's
parent does not change. Ordinary explicit graph reference values remain legitimate graph edges.
Recursive calls reuse applicable active DATA places in the namespace/frame and keep separate CODE locals. They do not treat the source-graph formal/default record as their mutable argument cell.

Borrowed receiving views may use the existing `declaration_parts` interface to retain the source
root, leaf/model/candidate, presence, and known-role information. They must preserve qualifier
order, group boundaries, and the complete receiving description. A DATA logical name is established
by the resolved declaring contract, not by a head whitelist or the number of arguments. Model and
default descriptions are not evaluated merely to classify them. A raw declaration form is not
misrepresented as its ready result, and a named signature is not misclassified as an implementation.

The existing operation-local source reader can provide names and requirement facts to common
satisfies traversal. Keep source interface identity distinct from physical type/cell/ABI. Equal
C spellings or sizes do not unify language requirements; unproved evidence stays unproved rather
than turning into a positive result. C-door source spelling is one role projection of an actual
C declaration, not proof inferred from an arbitrary `c.` prefix. Querying a candidate does not
run it, a converter, or test; a subsequent actual admission retains its ordinary checks. No
persistent name/type permission table is created beside the graph.

<a id="names"></a>
## 4. Identifier strings

One identifier spelling has one stable canonical string address per process. The existing
process-owned string table and its byte lookup index serve input boundaries: parsing, unit
loading, `sys\fromLmx`, and restoration from another process. The translator's pointer is not a
pointer valid in a later process, so a loaded unit normalizes spellings once to the new process's
canonical addresses. After that, identifier comparisons use pointers; no numeric spelling codes
or string comparisons are inserted into normal resolved-name execution.

A source identifier is interned from every byte of its token. Bare `x` and the token `` `x` `` get distinct canonical addresses in the same context. User string
values are ordinary char Arrays and are not universally interned. The explicit `sys\priority`
string-to-name boundary resolves equal contents through the existing mechanism; it does not
require pointer identity from a caller's arbitrary string. `sys\name` uses existing canonical
name storage and service names to return ordinary string content; it creates no new name table.
Language operator and receiver words use these same canonical strings and ordinary word records.

<a id="tables"></a>
## 5. Tables and correspondences

### 5.1. Address to name

Each arena has rows `{address, name}`. Address is that of the named primitive or Lmx itself;
name is the canonical string pointer. It is not a separate occurrence-plus-port identity, owner
and ordinal key, or incremental code. A TypeRef-only uninitialized declaration is still named;
it does not need a nonexistent T cell to carry the name correspondence. Replacing a graph
fragment preserves the selected declared name through the ordinary construction/name mechanism,
without promising that the old record address or its name-table row stays the same. Copying a
named record creates its corresponding row with the same canonical string. Collection removes
rows for dead records.

<a id="names-not-at-execution"></a>
A node's name is not used during execution: the table `{address → name}` serves printing the graph as
text and the input boundaries, and execution works with addresses and indexes. The name in a table row
is a pointer to a string of the common name table (§4), so equal names of different records share one
string. The address in a table row is the address of the slot in `storage`. A system method retrieves the name for a known address. Searching the compilation catalogue by name returns all matching occurrences. A pointer to a Structure holds the address of the Structure itself, not of the slot, so when
the source `@Struct: ptr @Struct` is printed the name of the Structure is found through a second table
`{address of the Structure → address of the slot}`. It stays valid: declarations of Structures do not change and
addresses do not move. The arena does not move in memory: addresses of live records do not change, and table rows
stay valid. The elements of a Structure start directly at element zero of its `storage`; there is no
hidden service element before them (the author's clarifications of 2026-11-30).

<a id="native-table"></a>
Native descriptors live in a table of the same kind: its row is
`{Structure address → native implementation descriptor}`. Explicit compilation enters the row and adds
nothing to the compiled Structure; `sys\native(@S)` reads the row by the address of S ([§7](#native)).

<a id="no-service-structures"></a>
There is no service data outside Lmx data: the clean Lmx graph holds any data, including service data
about itself. Service tables and structures — names, native descriptors, capacity, traversal maps — are
built on the same Lmx and are part of the graph. The graph copies the structures written in the source
completely; the only service items in them are the header fields `parent` and `length`, which are
computed from the source (the author's clarifications of 2026-11-30).

<a id="named-field-lookup"></a>
Named lookup follows the physical slot/name association. Same-named ordinary
Structure definitions retain their occurrences: `S\[N]field` selects the Nth,
counted from zero. A call rejects two distinct variable declarations of the same name at one level in its DATA or CODE;
there is no last-variable or same-level-update declaration rule. Reexecuting one
source declaration remains distinct from adding another declaration. The raw
pointer-array store changes the address held in a slot, so its existing field
name remains with the slot. A named typed-place store retains type and changes
value. Ordinary admission reads the current graph and does not grant a stale
requirement merely because the slot previously addressed another record.

### 5.2. Service tables for concrete work

`satisfies` checks used fields at every nesting level explicitly accessed by Consumer and primitive compatibility under the actor's conversion table. A child actor inherits that table. A specified `test` executes after interface checking and supplies the analytical part of typing. The `satisfies` result, including executed `test` checks, is cached; results established during compilation are already in the cache. After compilation, native L2 executes `satisfies` only when explicitly called in user code. The interpreter and native L3 perform maximal checks at reached operations.

Namespace mappings and local places belong to the actual traversal/call. Construction, expression,
copy, and concrete traversal-correspondence tables live for the operation that needs them and are
destroyed on its exits. Concrete field maps and value-dependent admission facts owned by
`satisfies` remain scoped to the established operation or reception. Separately, the common kernel
maintains the required table of completed directed TYPE-pair checks. Stable full requirements
reuse their completed result under the applicable type/conversion context, including between
calls. An in-progress recursive pair is not a completed positive result. This type metadata is
not a permanent namespace, all-environments admission cache, or arena resolution registry.
The prepared DATA/actual map remains until the chosen call is executed; it is not recomputed with another
reading. An satisfies correspondence maps required model fields to physical candidate fields,
including reordered layouts, for the reads, addresses, and explicit writes it serves. The next
independent traversal rebuilds its correspondence from the graph. An ordinary explicit model
matches used fields at every nesting level explicitly accessed by Consumer; a signature requirement uses the positional rule of §3.4.

The correspondence neither copies the candidate, publishes locals, nor waives a new receiving
site's checks. No persistent arena store of all resolutions/admissions, automatic invalidation,
or separate map for a removed data call parameter is introduced. The arena's name, capacity,
call/native, and ownership tables retain their distinct required purposes. Physical slot writes
through `S[n]` store the actual slot representation; they do not preserve a frozen historical
field requirement merely because that slot once contained a different value.

`sys\check`, `sys\checkL3`, and `sys\translate` reuse the necessary common builder/checker parts.
Checking executes neither arbitrary user initializers nor `test`. Construction establishes known
candidate interface facts; reached interpreter calls invoke standard `satisfies`, including the
required receiving checks and its scoped correspondence. A prepared call reuses an established match within its scope. At a use of `dynamic: x`, native L3 checks the operation's type requirement if it depends on the received value. For both transfers and operations on `dynamic: x`, the interpreter at both levels and native L3 use the same checked `sys` method wrapper with `satisfies` and `throws`. Native L2 calls the method core without that wrapper and uses the value's actual tag. An explicitly written `satisfies` executes in either path. Actual-value
conversion/range checks remain in force. A separate build/test phase, run in interpretation mode on the graph being accepted after clean-graph construction and L1/C generation and before machine compilation, runs
checks reached through ordinary build/test receiver contracts, without a recursive DATA-test scan.
Neither phase introduces blanket rechecking after every primitive write or graph mutation.

<a id="interpreter"></a>
## 6. The interpreter

<a id="direct-access-cache"></a>
The interpreter walks the same source graph consumed by translation. Call-local own places and
transparent caller places have the distinct ownership of §3.4. Direct graph paths and dereferences
use actual addressed places. There is no shared direct-access cache, load-dirty coherence, flush,
or automatic publication/reload of suspended callers' locals.

### 6.1. Traversal and control

Reached CODE forms execute in written order under their resolved head contracts. Bare atoms do
not implicitly call methods. An applied ordinary Structure or reference to it uses the common
call path; an unresolved/inapplicable head fails when its contract requires resolution. A colon
form does not assign a known value place. Standalone anonymous CODE blocks execute in place in
the current activation under their ordinary block contract. Control-body selection preserves
written groups, source parents, and the enclosing activation; it does not recursively unwrap
all single-field groups or flatten nested scopes.

Activation preparation separates per-invocation CODE state from the active DATA frame that is reused or created at any call depth. All four native/walker call directions transport the same selected DATA owner and places through ordinary dispatch bridges. Repeat existing argument binding, admission and requiredness even when DATA is reused; signatures and optional-argument rules are unchanged. Explicit actuals update shared places; omitted actuals preserve established values/descriptions. Recursive calls use the same rule. A process-global lookup keyed only by source DATA must not merge independent contexts. Do not replace shared DATA places with fallback copies or restore their old values on return. Inactive intermediate descriptions need no initialization. The [norm](LMX_semantics.en.md#retained-data-frame) defines ordinary lifetime without automatic capture by CODE references.

<a id="root-activation"></a>
Program startup always starts R0 as an ordinary L3 Thread beneath the stub parent
and executes its CODE from the beginning. R0 has no DATA or user actuals and is
never launched over itself as artificial DATA. `Thread.parent` records the stub
relationship; it does not create a source-graph parent for R0. Internal Thread
launch parameters and the native method's local graph pointer are runtime
concerns, not user arguments or hidden graph fields.

The existing common activation preparation accepts the selected CODE C and its
optional **actual** DATA parent. Absence of that parent skips only the DATA/input
pass; it does not suppress the CODE-local namespace or execution. The following
sketch names existing stages, not new exported operations or a root-specific API:

1. Select CODE `C` and its actual parent DATA, if present. Pointer calls and calls with actuals use that same parent.
2. Prepare the invocation’s separate CODE state and ordinary Thread/control context; retain the applicable active DATA-owner links.
3. If actual DATA is present, reuse its active frame in that context or create it if absent. Repeat ordinary argument binding and admission over those places, without an initializer pass.
4. Execute reached records of `C` in written order through the ordinary dispatcher.
5. Perform ordinary cleanup and result/exit handling. The enclosing Thread keeps its normal turn handling.

CODE introduces each local declaration when execution reaches it.
For R0, the optional DATA is absent and there are no
user actuals. Its local variables, arbitrary ordinary calls, handlers, control
transfers, and exits still use the same workers. DATA-consuming actuals of those
ordinary calls keep their receiving contracts.

Neither `Main` discovery, a selected service function, a DATA-load profile, nor
an automatic call to every declared Structure replaces startup. A named example
or test case is called normally after the root has started. If the stub parent
has arguments to deliver, it sends an ordinary message to the running root;
there is no root call with user actuals or synthetic DATA. The
[notes](implementation-notes.en.md#root-role-control) record the same boundary.

If/else, while, for, until, and the ordinary nearest/named control transfers retain their language
contracts. Inline loop conditions and bodies use the appropriate enclosing places. A while
condition `((c := read()) != EOF)` performs one read and one write each time the condition is
reached, including its final false result; it adds no named actual c. Continue/redo and post-loop
conditions retain their accepted order. Return holds its result before cleanup. Reached finally
registrations run once in reverse order on the scopes actually exited, including ordinary returns,
transfers, failures, and system exits under their respective contracts.

Catch retains handler selection by failure name and scope, skips its body on the initial direct
pass, distinguishes nested and neighboring scopes, and permits no competing same-named catch at
one level. Payload values use ordinary explicit reception with the handler code's actual DATA
relation. Other dependencies use the same binding rules with receiving dynamic permission. Continuation, repeated handler
call, throws, and cleanup semantics remain; removal of sub/fncall does not remove catch or turn
it into an unrestricted ordinary function. Tests and converters use common call/admission paths.

### 6.2. Roles by canonical pointers

The kernel may intern its recognized language words first and keep their canonical pointers as
constants, for example `lmx_word_if`. These are the same identifier strings used by every other
word; they are not opcodes or a special representation. The active contracts include call, the expression operand `::` for named signatures, import, copy, merge, declarations, modifiers, control, and sys operations. There is no public `fn` receiver or compatible alias.
There is no special data name, executable fn/sub family, fncall, or operand-registration word.
Ordinary user names allowed by general rules do not regain an obsolete built-in meaning.

User names resolve under §3.4's common own/transparent/fallback order. Only the visible receiving
dynamic declaration permits the caller namespace to override a lexical source. Plain receiving names remain lexical.
Typed and computed-type declarations keep their ordinary formal/local/external placement. No raw C stack is searched as a dictionary of names.

### 6.3. Activation, addresses, and native crossings

An activation retains its namespace, selected values/descriptions or places, and ordinary
control state. Ready own values use ordinary value/reference copying; computed descriptions
remain deferred until demanded. Once a place is initialized, later reads reuse its current value;
they do not call that initializer again. A repeated execution of the same source declaration or a new dynamic
expression evaluation performs its own required computation; executing a second distinct declaration of that variable at the same level in CODE is an error. There is no eager pass over defaults,
automatic executable-graph copy, permanent source-result cache, or copied environment. Ordinary activation
values and selected bindings are not a materialized namespace/program graph. Local declarations are sequential; source-path access remains explicit
and does not execute a computed declaration. Passed declaration forms and their associated body
use the receiving root place as specified in §3.4, without a separate fresh item for every step.

For a native-to-native call, known own actual/autofill inputs may be ordinary T parameters and a
transparent caller place a hidden address of its cell. The fallback still gives an own place.
Existing adapters must preserve the selected place's owner, type, initialization state,
restrictions, address behavior, and immediate visibility of writes. A raw native local has no
TypeRef prefix before it; its type and state follow the call/place contract. The language type
stays T for native→native, native→walker, walker→native, and walker→walker.

The language call-site context survives service dispatch/bridge functions and raw-fragment
forwarding. Dynamic targets use the existing allowed local-context access, without static
transitive accumulation of all descendants' needs. Different hidden place modes may require
different prepared variants or a correct existing adapter; an explicit signature alone does
not prove that a particular native entry is suitable. Missing native code follows the ordinary
supported walker/native choice and does not trigger hidden compilation.

Addresses follow ordinary lifetime: a transparent binding or raw fragment does not retain an
ended caller. At yield, the chosen binding remains part of the saved activation and is not
rebound to a same-named local of a later caller of next. Ordinary continuation/Message rules
still apply. Do not infer a C `restrict` guarantee merely from a hidden pointer or dynamic binding.

A DATA input is not necessarily a new unshared native local: an applicable active DATA frame is reused at any depth. In that case lowering must retain the established place and its immediate write visibility, using the existing place/address transport where needed. Ordinary by-value input lowering is valid only where it preserves that place contract; allocating a fresh copy and copying it back or restoring old arguments at return is not equivalent. A new actual updates the selected DATA place after ordinary admission, while omitted actuals retain its current source/value. The logical type remains `T`, CODE locals remain per-invocation, and independent contexts do not share frames merely because their source `D` pointers coincide.

### 6.4. Import, copy, merge, and attachment

All three receivers consume explicit sources through the common CODE argument
mechanism, including when written inside DATA. `import` requires one or more
sources, `copy` exactly one and `merge` two or more after common sequence
processing. Pass a whole source as `@Source`: `copy(@A)`, `merge(@A @B)`.
Computed `lmx` values follow the same recursive insertion rule; there is no
single-source W/E alternative or target search. Needed source computations run
once in demand order. P0 preserves the written receiver and does not execute it.

Import exposes eligible root constant declarations by reference and retains
their original owners. Ordinary Structure definitions and constant signature
names are eligible; mutable variables are not. An import nested in another
consumer supplies only that consumer. Copy and merge do not inherit import's
const filter. The pure graph retains all repeated Structures and literals. For same-named fields, `struct\[index]field` accepts any expression returning `size_t`. A call rejects two distinct variable declarations of the same name at one level in its DATA or CODE.

Copy transfers **the addresses held in source storage slots** to destination
slots. It neither copies the addresses of the slots nor clones their typed
records, referents or lexical ancestors. Shared targets and cycles therefore
retain their identities and parents. A copied method still uses its original
parent/DATA. Destination slots are distinct: replacing one via an admitted
`[]@` view does not replace the source slot, although a write through either
alias to a shared record is visible through both. Names remain attached to
slot addresses. The explicit `sys\changeParent` operation changes parent;
copying or grouping does not. New independent mutable records require their
own ordinary construction.

Merge performs **deep graph copying**, unlike copy's transfer of stored addresses.
One merge uses one source-to-clone map across all admitted sources and fields.
It copies the complete used graph and necessary lexical chains to a zero parent;
internal references and parent links are rewritten through that same map.
Shared targets remain shared within the new graph and cycles remain cycles.
The corresponding mutable records and lexical owners have new storage; source
records and their original parents are not changed. A copied method uses its
mapped copied DATA/lexical owner. An explicit group collecting output fields has
its own receiving slots and does not become that owner. Replacing one collector
slot does not replace the corresponding owner's slot.

A properly qualified `independent: immutable` branch retains its original physical
reference after the existing preflight, with or without const. Reusable native
implementations are also retained as terminal machine references. A label,
immutable alone, independent alone or zero parent alone does not establish that
exception. All other used mutable graph material is copied. Native reuse must
still satisfy body/ABI compatibility; merge does not compile or register code,
capture activation locals, extend stored stack lifetimes or duplicate external
native resources. Each merge has its own map. This graph construction does not
change explicit link-value copying, which shares the existing target; the ordinary actual-argument stream still expands lmx-links.

Within one merge, the first source fixes model order. Later compatible matching
fields replace the admitted values of those model places, retaining their
types; new fields append. This overlay belongs to the merge operation. The enclosing graph may contain repeated fields. The receiving namespace
is not an implicit model/source. The output field stream and any explicit
collector keep the ordinary receiving contracts; a result of type `lmx`
continues common processing after it is obtained. Neither grouping nor a named
argument creates a universal exception to type-driven expansion.

All addresses retain their ordinary lifetime/ownership obligations. Copy does
not extend an arena lifetime, compile a body or register a native variant.
Same-process attach transfers chunk ownership without moving addresses;
cross-process restoration relocates recorded links. Explicit `independent`
arena preparation retains its separate relocation contract and is not this
shallow field-copy operation. [Full composition rules](LMX_semantics.en.md#composition).

### 6.5. Explicit compilation and turn boundaries

Graph writes take effect on their addressed data and do not invalidate native. The former
change-tracking-only checks, reverse links, `code_uses`, reset generation, and invalidation
transfers have no role. Keep common references, typed storage, and GC for independent purposes;
do not replace invalidation with dirty journals, version tracking, endturn hashing, or hidden
compilation. An arbitrarily broken graph has no automatic repair guarantee.

On the ahead-of-time (AOT) path, `sys\compile([@S])` passes one entrypoint address to the
receiver's single Array formal. It checks/builds the clean graph (from sources only when they are
given; an already built runtime or clean graph is used as it is), translates through L1 and C,
performs its required build/test phase in interpretation mode on the graph being accepted, and
only after the tests pass compiles, links and registers successful variants in the existing call
tables. The run-time path of the SLJIT module is described below. The check phase can execute
checkers and their candidate calls through ordinary receiving contracts, without launching S's
application entry or scanning all nested DATA for tests. Failure installs no new entry.
`sys\translate([@S])` uses the same one-Array formal and returns L1 text and diagnostics, not LMX
or installed native; it and `sys\check`/`sys\checkL3` do not execute application code or `test`.
Reuse common working builder components for the requested operation; no second infrastructure is
required to maintain hypothetical future execution.

<a id="endturn-receiver"></a>
`sys\endturn()` exits through registered finally cleanups in reverse order to the ordinary turn
boundary. Catch does not intercept this system exit; it neither returns to its call site nor
retains that stack continuation. The receiver itself changes neither running nor success and
does not complete a Message. A later scheduled turn starts at its ordinary entry.

An edit is written straight into the clean graph, and an explicit read takes the current graph; the interpreter therefore sees the edit at once and goes on interpreting by the ordinary rules, with no automatic synchronization of the current frame. Only the acceptance of the prepared machine implementation waits: after a successful explicit compilation the next entry uses it at `endturn`. `endturn` alone detects no changes, checks no graph, compiles nothing and publishes no locals. This boundary concerns the native part only; it is not a universal sequence with an exception at its end. Old native frames and their cleanups finish before their machine code is released.

<a id="acceptance-boundary"></a>
Acceptance boundary: general semantics (the author's clarifications of 23 November 2026). Three things are kept apart. Direct graph access: an edit is written into the clean graph, an explicit read takes the current graph. Frame independence: local values and bindings of the current frame are not changed by a graph write through any automatic mechanism; there is no refresh, cache coherence, synchronization of the namespace with the graph, mandatory copy of the tree or forced snapshot for a test; «the interpreter sees an edit at once» means explicit references to the current graph plus ordinary interpretation, not carrying the edit into places already gathered into a frame. Machine installation: the new machine implementation is installed at `endturn` after a successful explicit compilation. Acceptance concerns the machine implementation only. The interpreter keeps the existing general checks of L3, proportionate, neither a full audit nor an automatic proof of correctness.

Tests and copying. A `test` is interpreted by the general rules on the graph being accepted. Copying parts of the graph is a basic operation of the language: when a test needs separate mutable graph state, the programmer constructs it explicitly, including through deep merge. Shallow copy alone retains shared targets. The system makes no mandatory candidate copy, snapshot, transaction, rollback or forced isolation. A failed test leaves machine compilation undone and installs no new native entry; it does not undo the effects of the code already executed, and it adds no new tracking or automatic retry.

<a id="runtime-backend"></a>
AOT and run-time paths. The chain above (clean graph, L1/C, interpreted tests, machine
compilation) is the ahead-of-time (AOT) path. At run time the planned runtime backend is the
separate SLJIT module, not the translator (a plan: the module is not built yet). It takes the
graph being accepted through the common graph and its own lowering in this order: clean graph,
preparation of the backend, interpreted tests, machine compilation and registration, acceptance
of the changes at `endturn`. This path requires neither C text nor an external C compiler, so the
AOT chain is not the only path to a native entry. L1/C paths appear in the native descriptor only
if the path produces such artifacts, and `sys\translate([@S])` keeps its explicit contract.

Platforms and gates. The AOT targets are C99 (Windows, Ubuntu, macOS) and, from the generated C99, MIR, WASM linear memory and the RISC-V ISA. The backends JVM classfile, .NET CIL, WASM GC and Lua 5.4 are cancelled and are not requirements. The libraries of `third_party/` are the dependency list of the kernel build; the list is an inventory of dependencies and does not by itself prove that each library is integrated and working. L2 and L3 share a direct gate to Python. The common P0 delimits the `py.*` target as it does `c.*`. The selected Python session resolves names and attributes. Ordinary LMX receivers `installPython` and `openPython` manage installation and session creation. The `c.*` doors and the `include` abilities of L2 remain as its low-level interface and part of the C99 build; they are not another language, and L3 differs from L2 only by the absence of `c.*`.

<a id="flush-receiver-contract"></a>
### 6.6. No local-frame publication

The flush receiver, load-dirty, shared direct-access coherence cache, and return-time copy-back
are absent. A write into the clean graph stores the value into the record of the selected field, visible
through subsequent access to that structural place. Transparent execution-place writes remain immediately visible through bindings to
that place. Message/mail publication and releasing a completed construction result retain their
separate contracts; they are not frame write-back.

<a id="native"></a>
## 7. Native and the C boundary

A native descriptor is an ordinary Structure containing prepared signature variants,
binary-module/entry identifiers, and L1/C source paths. It is found through an arena table with rows
`{Structure address → native implementation descriptor}`, built like the name table
`{address → name}` ([§5.1](#native-table)). Explicit compilation enters a row of that table and adds
nothing to the source Structure or catch: neither the Lmx header nor the elements of the Structure
hold a record of the implementation. `sys\native(@S)` reads the table by the address of S.
A named signature requirement creates no implementation
entry. Machine addresses are bindings of the current process, not portable saved addresses.

A known native-to-native call may be emitted directly in C with actual values and necessary
hidden place/context arguments. It need not package a graph, allocate universal Value wrappers,
look up call tables, or use a universal trampoline. Dynamic selection uses the existing tables
and the actual selected contract, including hidden place modes. Direct C variants and bridges
must retain the common semantics of §6.3. The signature public-label-to-position map can be resolved
before emission without searching names at every native call or reordering actual effects.

Typed result locals already used by `emit_call_result_value` and `emit_dyn_tail_value` remain
ordinary result places. Reuse that result when taking its address rather than calling again or
allocating a second cell just for @. If an operand consumer needs a graph-typed record reference,
the normal storage bridge must supply one; the raw C temporary itself has no preceding type tag.
A structural/reference result retains its ordinary logical type and lifetime.

If native A calls native B directly, recompiling B alone does not patch A. Explicit compilation of
a common unit containing the necessary callers and targets updates that chain. There is no
reverse-dependency scanner for graph edits. ABI-compatible ready binaries can bind to a restored
graph without retranslating it.

The machine C door keeps its existing explicit contract: foreign functions/macros receive L2
arguments evaluated once in written order, not substituted source expressions. A macro expanding
to sizeof does not suppress an argument effect already required by the foreign-call contract.
Target `os` selection occurs before semantic processing of unselected
branches; those branches contribute no name resolution, dependencies, checks, or generated code.
It does not require equal branch interfaces or a second satisfies mechanism.

An eligible machine L2 function may expose its direct C-compatible entry with explicit arguments,
without an Lmx root, Message, prepared graph, hidden shared unit, or singleton. This uses the same
L2 parser/resolver/generator and does not strip arbitrary Structure calls of their semantics.
Maintained sources remain L2/L3 with generated L1/C; there is no permanent alternate implementation.
[L2 machine and ABI contracts](L2_spec_en.md#lowlevel-abi).

<a id="codec"></a>
## 8. Graph serialization and restoration

`sys\toLmx(@S)` saves S's current graph: field order, null slots, shared links, cycles, names,
parent relationships, typed contents/absence, written receiver records, and written groups.
A terminal primitive record serializes as its ordinary declaration. Computed receiver results
are not silently substituted for the source record, and earlier source is not reconstructed after
explicit graph mutations. A path to a receiver is not a request to execute it before saving.

Saving a Thread also includes its arena's legitimate tables, including call/native descriptors.
The arena owns them, not R0's fields. They are not automatically added to every arbitrary saved S.
Namespace/traversal maps, native stack addresses, and cached expression results are not portable
source graph values. `sys\fromLmx` uses the common parser/builder, canonical strings, and link
restoration. Module/entry identifiers and source paths persist rather than old-process machine
addresses. On the same platform, ready ABI-compatible binaries can be rebound without translation.
Type descriptions are serialized by their complete requirements, never by old-process
TypeRef numbers. Restoration interns them and relocates record prefixes and saved TYPE
references; equal complete requirements share the destination's canonical address.
Native entries bind only to a matching TypeRef-width/alignment ABI. Old four-byte
integer-prefix binaries require migration and cannot be relabeled compatible.
Capacity may restore as length without changing the normalized type. A diagnostic dump that loses null slots or unnamed cycles is not
accepted as this codec merely because its text is readable.

<a id="audit"></a>
## 9. Legacy representation audit

This table records what an implementation must reconcile if those older carriers still exist.
It does not assert that the standalone packet inspected a current checkout. Existing storage
or metadata with another required purpose must be retained for that purpose.

| Legacy carrier or mechanism | Required replacement or retained boundary |
|---|---|
| Numeric identifier codes, `lmx_ids`, `l2_ids`, `LMX_ID_*` as semantic identity | Canonical string pointers and input-boundary interning (§4) |
| `LmxSourceName` occurrence/port codes and static place tables | Actual record-address names and operation-local namespace maps (§5) |
| `LmxActivationBinding` based on numeric name codes | Existing activation/place transport preserving own versus caller place (§3.4, §6.3) |
| `LmxOp`, `LMX_WALK_OP_*`, generated numeric operation/selectors as a second program | Walk the common source Lmx graph; temporary expression analysis is scoped (§3.3) |
| Type-by-address ranges, typed pool classification, per-type chunks | Type from the record's direct TypeRef; intervals only for ownership; one arena record stream (§2) |
| Embedded VoidArray, inline capacity, header native | Flat header, common dynamic storage, existing capacity and call tables (§3.1) |
| Persistent concrete field/namespace admission and resolution maps | Concrete correspondence remains reception/traversal-local; completed stable directed TYPE pairs use the required common table (§5.2) |
| `LmxCodeLink`, reset-only `lmx_code_*`, `reset_gen`, `code_uses`, invalidation | Explicit compilation and endturn (§6.5); keep unrelated GC references |
| Loaded/dirty frame rows, flush, automatic copy-back | Own places or immediate transparent caller aliases, with no graph publication (§6.3–6.6) |
| Executable fn/sub object constructors, fncall, separate data parameter | Ordinary selected Structure, actual parent DATA, named positional signature requirement (§3.4) |
| Operand registration, old single args-array operand ABI, universal reference result | Structural method header, left/depth/right, explicit mode/priority, ordinary result (§3.3.1) |
| One-source merge and automatic outer result container | Copy for one admitted source; stream outputs and explicit grouping (§6.4) |
| Expansion of DATA source receivers into stored fields | Namespace-only consumption, with every written receiver preserved (§1a, §6.4) |
| P0 tree retained as a second translator input or execution reserve | Common clean graph for both consumers; construction work released (§1a) |

What remains is the flat Lmx graph, typed records, ordinary local state, canonical names, existing
call/capacity tables, arena ownership/chunks, Message/Thread/mail, common admission, graph copying
through one map, collection, and the existing native ABI/bridge mechanisms needed for those tasks.

<a id="example"></a>
## 10. Worked places and stream examples

Let D contain `int: x 1`, and let selected body C have actual parent D. C executes `x := 2` and
then `D\x := 9`. The declared input x gives the call an own place:

| Point | Call-local x | Source D\x |
|---|---:|---:|
| After ready input reception | 1 | 1 |
| After `x := 2` | 2 | 1 |
| After `D\x := 9` | 2 | 9 |
| After return | Activation ended | 9 |

`@x` addresses the local column; `@D\x` the source column. Return does not copy 2 into D.
The explicit D\x assignment replaces that field's graph fragment; the table records the value found by
each subsequent lookup, not a promise that a raw pointer to the previous fragment now denotes the replacement.
Under the common source-overlay rule, the same observed starting number can reside in places
with different ordinary ownership:

| Source of callee x, initially 5 | After callee `x := 9` | Addressed place |
|---|---|---|
| Declared empty input autofilled from caller | Own x becomes 9; caller stays 5 | Own activation cell |
| External name transparently denoting caller | Caller x becomes 9 immediately | Caller cell |
| Retained fallback copy | Copy becomes 9; source stays 5 | Own activation cell |

All three activation places have language type T. During execution, `const` protects a frame or namespace binding. A direct assignment selects a place of the clean graph, and the place has a type. `D\x := v` and `D\[n]x := v` are a write into the clean graph: the field with its declared type receives the value. It differs from a write of a frame variable in that the latter is not published to the graph. `D[n] := p`, with D admitted as a raw `[]@` view, is the physical array write: into a cell, which holds an address in a Structure; the address and index undergo the ordinary array-store checks for that execution mode. An assignment stores a value into the selected place and does not change the type of the place; the translator, the interpreter and native L3 track it by `satisfies`, native L2 does not do this automatically, and such a store checks no modifiers. The next traversal reads the value from that slot.

For receiving inputs iteration/body, the accepted form
`iterate(int: item numbers\next(); (item *= 2))` transfers two Structures. At transfer, next
has not run. Each reached iteration() executes the saved declaration, and body() changes that
same receiving-root item. If next returns 10, 20, then Stop, there are three next calls, two body
executions, and no extra next call merely from reading item or entering body. Catch/break uses
its ordinary scope; the source declaration and both original parents remain intact.

For DATA `Struct: merge(@A @B)`, the source Struct retains that merge record. A namespace
read receives A/B’s merged fields; an existing Struct field is not an implicit model slot.
Copy retains original slot-held addresses and parents; each merge uses its own common
map to clone the used graph and remap internal references and copied parent links. In DATA, anonymous groups
remain as written. Evaluating a computed lmx follows the common Expression
rules, including removal of single-element wrappers. The parser and serializer
preserve the written source and groups.

<a id="transition"></a>
## 11. Acceptance and implementation integration

Acceptance of this documentation means the common model and the following distinguishing cases
are unambiguous. It does not require or claim a repository rebuild. When implementing it, use the
one existing L2/L3 → L1 → C pipeline, carry changes through its shared mechanisms, and report
only checks actually run. Historical receipts do not prove this edition's behavior.

| Area | Evidence an implementation must eventually provide |
|---|---|
| Records and storage | Initialized value layout and alignment; TypeRef-only uninit with zero payload; explicit graph-fragment replacement; no stable raw payload promise across replacement; no type-by-range lookup; dense numeric Array and native-local distinctions |
| Source graph | Full source including primitive leaves and every receiver/group; namespace processing preserves it; ordinary explicit graph assignment can replace receiver fragments; native (machine-code) updates use the existing compile/endturn boundary |
| Parser closure | Empty/whitespace-only physical lines close to local root; comments/literals/Mix/pairs/EOF/source coordinates retain their contracts |
| Calls and signatures | Actual parent, no-data R0, no executable fn/sub/fncall; `Name :: DATA` has one left declaration identifier and one intact right template; positional type comparison remains distinct from matching used fields by name |
| Selection | One resolved target; common lmx expansion; known ordered DATA places; named-position counter and once-only demanded effects |
| Binding/dynamic | Own filling, external caller alias, fallback copy, receiving opt-in, negative plain receivers, computed-type formal/local positions, A→B→C transit, shadowing, immediate initialization-state writes |
| Declaration arguments | DATA form retained without execution; positional supply regardless of internal-name coincidence; outer named supply; ordinary admission; repeated root execution; body using the established item and its live source-context total |
| Import/copy/merge | Ordinary CODE arguments everywhere, admitted arities, constant-root import, stream/group distinction, no implicit destination source, distinct copy slots sharing originals; deep merge map preserving copied graph relationships |
| Operands | Bilateral-before-unilateral discovery; infix/prefix/suffix inputs; one right; consumer-defined value/place/raw demand; no hidden call on dereference |
| Expression effects | Demand dependencies, low-priority assignment, identical precedence for C counterparts and asymmetric power, short-circuit skipping, one effect per occurrence/evaluation |
| Native and lifetime | All four native/walker crossings preserve selected places and types; correct typed-result storage; no raw-stack name search or lifetime extension |
| Codec and explicit compilation | Round-trip source forms and graph identity; process-local rebinding; no automatic native invalidation; compile/endturn and cleanup boundary |

Implementation acceptance should exercise the changed common mechanisms with the relevant
native, interpreted, and forced paths, plus source-graph observations rather than return values
alone. Rebuild affected components and dependencies for code changes; broaden bootstrap/fixedpoint
or regression coverage when shared ABI, export, graph/image, or build-chain changes justify it.
A clean traversal test starts a second traversal with no previous namespace tables or P0 tree,
observes the changed graph's expected result, restores it into a second simultaneously live arena,
and observes that same intended state there. Native update tests respect explicit compilation and
the endturn boundary instead of expecting automatic refresh after a graph write.

The observation tables of the primary documents provide the detailed distinguishing-case matrices. The inherited inline-local
case is derived from the caller-source rules. Startup fixtures exercise ordinary R0 execution
without DATA or user actuals; a named test call occurs only after that startup, as recorded in
the [implementation notes](implementation-notes.en.md#root-role-control). Neither requires a
root-specific parser or an alternate entry profile. P01 is now resolved by the author's zero-payload and graph-replacement rule;
implementation checks must use that rule rather than the superseded reserved-cell oracle.
Report an author question only for a genuine
contradiction between applicable current requirements, with the conflicting clauses and a
minimal distinguishing case.

<!-- receiver-integration-2026-11-22 -->
<a id="receiver-kernel-integration"></a>
## General receiver integration, 23 November 2026

This section integrates
the rename to satisfies and the [general receiver sources](patterns/LMX_Fn_Receivers/LMX_Receivers.lmx).
High-level algorithms remain LMX. The provider interfaces are a narrow entry to
shared mechanisms, not one native primitive per higher-order operation.

The [common function inventory](CORE_FUNCTIONS.md) is the complete integration
list, including helpers extracted from usage comparisons. Preserve their public
lowerCamelCase names. Include their ordinary LMX bodies in the current kernel;
do not make a client load an optional companion library. Control-language
implementation examples are comparison material only.

The rename concerns the common mechanism of admitting a candidate by its
requirements. The direction candidate → requirement, `Consumer`, the composition
of the checked tree, the positional branch for checking signatures, the
construction of the field correspondence and the lifetime of that correspondence
are kept. Update the name resolution of the receiver, its export, declarations
and calls in kernel sources, diagnostics, generated fixtures, specifications,
anchors and links; where the actual internal kernel symbols keep the old stem of
the name, bring them to the new name or explicitly limit the old stem to the
internal ABI of the migration. The ordinary English word `implements` and the
Java/TypeScript keyword are not the name of an LMX receiver and are not renamed.
Documentation uses `satisfies(aVar, bVar, Consumer)` and keeps the earlier
possibility of a call described by the contract without `Consumer`. The rename
adds no arbitrary new return type, no accidental boolean result and no runtime
trial call of the candidate, and does not change the existing behavior of
refusal. No second checking engine, no new global table of correspondences and
no extra checks at every prepared native access are added. The previous spelling
is not declared a second permanent public name; if the real migration of sources
needs temporary compatibility, it is formalized explicitly as a transitional
entry to the same receiver and afterwards the absence of old calls is verified;
this is not a reason to keep two semantics.

Use the common signature extractor and descriptor builder for both `Name :: DATA`
and the type-token constructor `->`. Skip formal variable labels for compatibility; retain full
nested type requirements, semantic order and exact result/void. Preserve the
current named-signature/call relationship. All other operations must accept either
description, including storage, argument transport, admission and adapters.

Publish the constructor only as the symbolic name `->`, with quoted receiver
and path spellings such as `` `->`(tokens := (A B)) `` and `` FxToTokens\`->` ``. Retain
its existing ready `sys\priority("+")`; the named declaration `::` has ready
`sys\priority(":=")`. Common expression grouping therefore supplies one
constructor result in `f :: int -> (int int)`. Obtaining that descriptor does not
execute the described inputs or body. Do not keep the former constructor name
`to` as an export or forwarding method, or turn this flat TYPE sequence into an
implicitly curried signature.

The source provider contracts cover signature extraction, type normalization,
DATA construction, ordinary callable construction, call outcome capture,
rethrow of an allowed exit, canonical field-name reading and writing. Locate
and reuse the existing algorithms before adding a public entry. Do not invent a
second name table, persistent arena-wide cache of concrete field/namespace admissions, or hidden
target execution while extracting metadata. The required completed TYPE-pair table retains its
separate metadata contract (§5.2).

Construct real owner/DATA/CODE links, generated inputs preserving the selected
source policy, and ordinary lexical service/captured state with explicit references. Requiredness, receiving dynamic permission, defaults
and permitted autofill of public inputs come from the actual source contract;
generation does not mark every input required or dynamic. The initial target retains its original owner and
dynamic binding contract. Captured primitive records survive the creating
activation; captured references preserve identity. The vector of records is
already a Structure/Array<@>, with no compulsory wrapper or second vector.

The absence of a documented public entry does not prove that the repository
lacks an internal algorithm: find the existing working mechanisms and give them
a minimal interface. `map`, `curry`, `memoize`, Maybe and the other supplied
algorithms enter the kernel exactly as the shown general LMX implementations;
the narrow integration entries must not hide these algorithms behind an opaque
stub or replace the dynamic contract by static specialization. A generated
callable has a real owner → DATA → CODE chain and correct explicit references to
its state, uses ordinary admission, conversions and call rules, and never takes
a native entry from an incompatible prototype. Native compilation is explicit; a
ready typed function may become a real native method without a compulsory
universal array at every following direct call.

The generated inputs of an adapter follow the target contract of [Behavior of
adapters and callable factories](LMX_semantics.en.md#adapter-behavior): where
the original callable exists, its own defaults, `required` and receiving `dynamic` and
autofill are kept, and `uncurry` takes the exact description of every stage,
including its precise result requirement and failures. The current source
adapters implement policy-preserving preparation; a universal `Ti → @` stage
or unconditional required/dynamic input flags are not their publication contract.
The observations A01–A20 and B01–B11 still require execution on the actual kernel;
source agreement does not claim runtime preservation of every interface property.

Generic record APIs expose FxCallFailure with the target's original declared
failure and payload. Exact-signature generated wrappers may restore that exit
only where their generated throws contract includes it. Do not catch internal
provider failures as user data, fabricate a wildcard throws rule or silently
erase a procedure into an @-returning function.

Optimize repeated construction only after preserving observation: share
compatible immutable shapes, avoid reparsing identical text where a standard
graph constructor suffices, and preserve copy’s stored-address sharing and
merge’s common graph map with corresponding actual parents. Independent
per-instance mutable state is constructed explicitly, including through deep
merge; copying pointers alone does not create it. Compilation stays explicit. The interpreter,
native path and both transitions must pass the same acceptance cases.

The [source acceptance matrix](patterns/LMX_Fn_Receivers/tests/ACCEPTANCE.md)
includes mixed payload types, arbitrary finite arity, void, nullary functions,
full/empty partial prefixes, callable final results, field-name edge cases and
both directions of signature equivalence. Static publication checks are separate from
running those cases on the kernel.

<a id="unified-20261122"></a>
## Common implementation points

Implement prefix type construction, declaration-head resolution, normalization, canonical TypeRef interning, checked type pairs, and array/ref admission in the existing common kernel paths. A head can be a retained composed source form; only a literal word head is identified directly by its canonical spelling pointer. Resolve NAME/TYPE/VALUE roles before premature lookup or index attachment. Metadata must survive attach and must not reference rolled-back or freed temporary descriptions. No local per-receiver type registry is acceptable. Dense read/admit/write, safe extent calculation, and access to existing selected call phases are the narrow integration boundaries of the supplied LMX algorithms. Pattern backtracking, sequence loops, adapter projection, and memoization are LMX bodies, not opaque kernel substitutes. See [current contracts](CORE_SEQUENCES_REGEX.en.md) and [the bridge inventory](patterns/LMX_Fn_Receivers/KERNEL_REQUIREMENTS.md).


<a id="array-expression-lowering"></a>
## Array, conditional and slice lowering

The integrated [array operations](ARRAY_EXPRESSIONS.en.md), [ternary/slice rules](TERNARY_AND_SLICES.en.md) and [fuse contract](FUSION.en.md) use the existing graph and admission/PLACE mechanisms. A ternary reaches only its selected branch; a slice retains omitted endpoints separately from -1; component assignment retains RHS values before writes; fuse has an explicit eligible one-output traversal. The implementation must preserve actual Array layout and scalar contracts. A temporary plan for one operation is not a saved namespace or executable program replica. Ordinary runtime effects, roots and compile/endturn remain unchanged.

<a id="operand-depth-entry"></a>
### Shared depth and index-plan preparation

Templates supply infix **left, depth, right**, prefix **depth, right**, or suffix
**left, depth**, with one argument per side. The transport admits an integer, including negative values; a custom method may interpret it without using Map. The following traversal checks belong to the selected standard Array profile, not universal argument transport. Omitted depth is not replaced
with zero before profile selection; an explicit expression is obtained once in
its occurrence context. `FxKernel\operandDepthContext` selects all K axes for depth=0 or the first d axes for positive depth=d in an iterated Array of rank K. It rejects d>K, validates matching frames and establishes the complete result requirement before entering the kernel. Each selected cell reaches the base body without automatic remapping. VALUE uses FxArrayDepth; DATA/TYPE/NAME/RAW/PLACE keep their own consumers. Rank denotes the Array axis count.

Ordinary elementwise operations use maximum-depth Map; explicit depth=0 selects the same depth. `[*]`, `[/]` and `[\]` choose whole profiles.
`[op rules]` uses FxArrayIndexed with kernel, reduce, state and finish described
by ordinary LMX Structures. Absent axisRules differs from present empty rules.
No second runtime-name registry or exact-name string parser is introduced.

Pointwise `:=` and slice-broadcast `.:` share snapshot/admission/write through
FxArrayAssignPrepared, with distinct prepared RHS maps. Minimum fuse accepts
Scalar/Map with a fresh result; unsupported plans are diagnostics.
The bracket notation `[op` is described in [BRACKET_SUBPARSER](BRACKET_SUBPARSER.en.md);
its production implementation is not part of this documentation archive.
See [TENSOR_EXPRESSIONS](TENSOR_EXPRESSIONS.md), [traversal depth](OPERATOR_DEPTH.en.md)
and [provider PD01](patterns/LMX_Fn_Receivers/KERNEL_REQUIREMENTS.md#pd01).

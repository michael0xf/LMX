# L2 Specification

<a id="graph-records-and-execution"></a>
Written receivers, operators, modifiers and expressions, including square-bracket contents, remain ordinary LMX graph Structures. They acquire their effects in the executing CODE/frame context under the selected receiver contract. Raw graph `\`/`[]` reads and writes use the ordinary Structure/Array rules without restrictions inferred merely from those semantic roles. Uninitialized scalar/pointer places and terminal primitive declarations refer directly to arena `{type value}` records; an uninitialized payload has zero bytes, not numeric zero. An Array declaration always has its instance descriptor in value and is never such an uninitialized record. All of that information remains reachable from the graph. [Representation and execution](LMX_semantics.en.md#pure-graph-and-execution).

**Current extension:** [types, universal sequences, generic patterns, and callable adapters](CORE_SEQUENCES_REGEX.en.md). The root specifications of this uploaded archive govern this edition; old contradictory spellings are superseded.

L2 defines the kernel mechanisms and machine operations. L3 semantics are in the
[LMX specification](LMX_semantics.en.md), syntax in the [grammar](LMX_grammar.en.md),
and the common implementation model in the [kernel specification](kernel-implementation.en.md).
L1 is the generated intermediate stage before C99. This standalone specification describes the
desired model for Fable acceptance; it makes no claim about an unexamined repository build.
Historical implementation receipts and derived acceptance controls are separated in the
[implementation notes](implementation-notes.en.md). Superseded lower-priority wording is corrected
from the current requirements; only an explicit conflict between current governing requirements
is referred to the author with the competing rules and a minimal differing example.

**Normative baseline, 2026-12-01, including the final author corrections.** Import, copy, and
merge always consume ordinary CODE arguments, including when written inside DATA; their common
type-driven argument-sequence algorithm applies everywhere. This supersedes the earlier role-dependent source
reading. The field-stream rules control any conflicting earlier composition example. [P01](#uninit-record-control) is resolved:
`uninit:T` has a TypeRef and zero payload, a write into the clean graph into it is impossible, and the full literal
source graph includes both all written receivers and direct primitive leaves.

<a id="scope"></a>
## 1. Scope

Both operation forms use the same typed-record, actual-place and call
boundaries. An exact identifier is decoded only by the base name mechanism;
translation does not re-open its content as operators. VALUE/NAME/TYPE/DATA,
RAW/BODY and PLACE keep their receiving roles. Native code and the walker must
agree on the four one-PLACE update variants, including one destination
evaluation and the returned old/new typed value. See
[operation forms](OPERATION_FORMS.md) for the full lowering contract.

The target chain is L3 with L2 insertions → generated L1 → C99. L1 is an intermediate language. The interpreter executes the stored graph: L2 code with the same checks as L3 code, through the same wrappers of the low-level operations — L3 lacks only `c.*`. Native L3 code calls the wrappers; native L2 code is compiled without these checks ([semantics, §1](LMX_semantics.en.md#scope)).

The program representation is the complete LMX graph plus the binary of compiled methods.
The binary contains methods, including R0 and the interpreter implementation; it does not contain
an additional program-data repository or static C mirror of the graph. R0 is an ordinary C method
with a local pointer to its R0 graph, also when the program is interpreted. There is no working
graph, hidden execution copy, expanded callable/data graph, or materialized namespace version.
Transient frame/register values and ordinary traversal maps remain execution state and do not
form another program graph. Explicit copy/merge results are normal requested values.
[Complete graph and binary](LMX_semantics.en.md#program-representation).

<a id="lmx"></a>
## 2. The `Lmx` structure

Every initialized Array has one mandatory primary `Lmx` descriptor. Structures
and Arrays share its flat `parent/length/storage` header, without native,
capacity, rank/extents, or an embedded VoidArray. The canonical type description
contains exactly the normalized complete LEFT requirement; it does not acquire
extra axes or sizes from an initializer. Fixed Arrays have no capacity; only dynamic
Arrays may have a compact reserve entry beyond length ([§6.1](#array-capacity)).
In L2 order the primary fields remain `@Lmx: parent`, `size_t: length`, `@: storage`.
These are `Lmx *`, `size_t`, and `void *`; the typed requirement is in the head,
not an initializer naming a type. A reference points to the header's start.
Immediately before it is a TypeRef: the direct address of the canonical system
Structure describing the complete type ([§3](#value-record)). This representation
applies to every type, including primitives, references and Arrays.
Structure storage holds `void *` addresses of typed arena values. Array<@>
stores raw void pointers and has a wider domain: equal pointer width does not
make these types bidirectionally interchangeable. Numeric Array<T> stores T
densely; its TypeRef supplies the element requirement and storage layout.

The source shape logically determines parent and length; the remaining written program material
is represented through the Lmx pointer array and the typed records it references. This is compatible
with the physical header below and does not require on-demand-only header computation.

Parent is the structural parent. Passing an existing value's reference neither changes parent nor
expands it into the tree. For a Structure `C` executed in the code role, the data role is performed by its
actual parent ([§11](#call-receivers)). Every Array descriptor retains its identity.
Fixed and dynamic use the same layout but different size contracts; a separate
specially growing List representation is not introduced.
Native descriptors are found through the arena table `{Structure address → native implementation descriptor}`,
built like the name table `{address → name}`. Compilation adds nothing to an executable Structure or `catch`.
A signature declared with `::` has no executable body or native entry. [Compilation contract](LMX_semantics.en.md#explicit-compilation).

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

The default conversion is directed: `lmx` can be admitted to `[]@`, but an
arbitrary `[]@` does not implicitly narrow to `lmx`. The graph-address contract
must be validated. An Array pointer can use ordinary Array access without an
extra header allocation; indexability alone does not enable `lmx` expansion.
Named Array writes copy admitted elements into existing storage; ordinary pointer writes
use pointer/address admission or target-write behavior from the obtained RHS type,
including numeric-address conversion under `satisfies`. Raw `[]@` element
writes replace the stored address while preserving the slot's name. Dense int
element writes store ints. [Storage contract](ARRAY_STORAGE.en.md#direct-storage).

<a id="interpretable-tree"></a>
### 2.1. Interpretable tree

The source graph retains **all receivers as written**, including declarations, modifiers, operators,
`import`, `copy`, `merge`, and nested bodies. All evaluation and transformation take place in the
namespace; neither preparation nor C emission replaces a receiver with its computed result.
Terminal primitive declarations are included in this full literal source reflection in their own
`{type value}` form at the address held by the Lmx cell, with names in the ordinary name table.
An uninitialized leaf has only its TypeRef and zero value bytes. A form whose RHS still requires
evaluation retains its written form; typed-leaf representation does not authorize evaluating it away.
A primitive cell needs no extra leaf wrapper. Names reside in the common canonical
string-address table, not in Lmx. The selected Structure performs the code role, and its actual parent performs the data role ([§11](#call-receivers)).
A direct DATA pass obtains root declarations under their ordinary receiver contracts. The modifiers
`dynamic`, `required`, `const`, `immutable`, and `independent` act in that pass, and their declared
variables count as root-level ones. Explicit import/copy/merge operations supply additional fields
through the same namespace consumer as described below; this does not make every nested receiver
or arbitrary DATA field executable ([semantics](LMX_semantics.en.md#data-root-declaration-execution)).

When `import`, `copy`, or `merge` is consumed inside DATA, it supplies its output fields to
that same namespace consumer (§13), while its own arguments retain their ordinary CODE role.
The written receiver records remain in the source graph. Reading an explicit
source path to one of those records does not itself execute it or substitute its expanded result.
Copying may construct necessary result nodes under the ordinary copying contract; this is not a
rewrite of the source receiver.

A blank physical line outside escaped lexical content closes the current syntactic block completely
to the document root, as a cutter at virtual level −1. It creates no graph field or instruction and
does not synthesize a missing paired delimiter. Mix has its own local document root; its closing
`}` is still required. The parser preserves byte coordinates and the serializer inserts blank lines
only at valid complete-block boundaries. The full rule, including comments and EOF, is in the
[grammar](LMX_grammar.en.md).

Ordinary explicit graph operations can replace any selected source fragment, including a primitive,
receiver, control body or complete executable Structure, with new graph material. The full representation
adds no permanently nonreplaceable code category or special mutation-only API. Frame assignment remains
local. Explicit qualification/protection contracts are separate from representation. Graph writes are not
tracked for native, do not check future executability, and do not start compilation automatically. The builder and explicitly invoked sys tools check
a clean graph. The walker executes admissible L3; explicit compilation updates machine execution.
`sys\toLmx(@S)` saves selected S in its current form, without reconstructing earlier source.
See [semantics](LMX_semantics.en.md#source-codec).

<a id="get-descriptor"></a>
### 2.2. descriptor: value fields and system type descriptions

`sys\descriptor(S)` with an ordinary Structure/Array value returns an ordinary Structure of S's three live primary field addresses. Without an argument it
selects the current launch's data (the parent of the executed Structure), including inside nested control bodies. Code is explicit.

```text
(
    @@Lmx: parent
    @size_t: length
    @@: storage
)
```

Machine types are Lmx**, size_t*, void**. `\(d\length) := n` changes S.length;
`d\length := p` changes only the pointer in d. This is neither a copy, proxy, nor write-back.
Writing length itself allocates no storage; sys\resize coordinates dynamic resizing. The returned address does not authorize changing a fixed Array length.
Native, capacity, and rank/extents are absent from the result because they are not header fields. Obtaining descriptor
does not extend S's lifetime. The first field's address may equal S, but typed dereferencing does not
classify it as another standalone Lmx. Pointer depth is arbitrary and finite.

The more specific canonical system-TYPE contract accepts a TypeRef:

```lmx
@: description sys\descriptor(sys\typeof(obj))
```

`sys\typeof(obj)` already returns the direct reference to the canonical immutable
system Structure describing the complete type. `sys\descriptor` returns that
**same Structure**, without another lookup by integer, a copy, an address tuple
for obj or a per-Array allocation. The same contract serves all primitive,
reference, Array and callable type descriptions, including dynamically resolved
requirements. It takes precedence when the argument is such a canonical TYPE
description. An ordinary user Structure with similar fields or a matching name
is not reclassified as a system type, and an arbitrary integer is not an address.
The ordinary object overload still returns the three live primary-field addresses.
The no-argument form retains its current-DATA/object contract.

The description exposes the complete normalized LEFT requirement, its storage
contract, declared rank and explicit axis constraints, derivation rules and
compatibility. It contains no initializer-specific dimensions or reserve amount.
For `[]int`, a current extent comes from the object's length. For `[][3]int`, one
missing extent can be derived from length and 3 when the quotient is integral.
For `[][]int`, two missing extents stay unknown even if row syntax was used to
initialize the value. Reading a description does not invent zeros or factors.

`sys\capacity(obj)` applies only to dynamic Arrays: it reads the optional
reserve association or, if absent, returns length. A dynamic Array with capacity
equal to length needs no extra entry and remains dynamic. Fixed Arrays have no
capacity and this query has no fixed-Array fallback.
A saved TypeRef remains the same immutable description; reserve/resize do not
change it. Querying a pointer/place retains its ordinary argument meaning and
adds no recursive dereference. Type descriptions themselves use a finite
bootstrapped meta-description, with ordinary graph cycles where needed:
`sys\typeof(sys\typeof(obj))` does not allocate an infinite chain.
[Canonical TYPE contract](ARRAY_STORAGE.en.md#type-descriptor).
The TypeRef migration is **DOC_SPEC_ADDITION_ONLY**; production acceptance **NOT_RUN**.

<a id="header-receivers"></a>
### 2.3. Reading the header and service tables

Here `S` is a variable holding a pointer to a Structure or an Array value accepted by the query. For a named Structure `Tree`, write `parent(@Tree)`.
parent(S), length(S), sys\storage(S) directly read parent, length, storage.
sys\native(S) returns the ordinary native descriptor from call tables, including signature variants,
or 0 when absent. For dynamic Arrays only, sys\capacity(S) consults the optional
reserve association and returns length when it is absent. Fixed Arrays have no capacity.
The query allocates no descriptor or table row and does not select a new type.
These queries construct no auxiliary descriptor. Every zero-argument form selects current data;
code requires an explicit argument. R0 has no artificial DATA for these queries. Resolved system queries retain their contracts in DATA as well. A path such as `D\for` selects an actually stored field; path lookup does not execute its source or reclassify a receiver application as a declaration.
Ordinary paths S\parent, S\length, and S\storage select written fields without pseudo-fields. `S\rank` and `S\shape` likewise gain no service meaning.

sys\changeParent(@Struct, @Parent) stores Parent into the parent header field of Struct and changes nothing else.
moveField moves the Structure into the element Parent[index], changes its parent and
empties the element of the former parent. [Norm](LMX_semantics.en.md#system-change-parent).

The selected Structure performs CODE and its actual parent performs DATA ([§11](#call-receivers));
`node` is the reserved lexical operation and retains the context needed for that access.
For dynamic Arrays, sys\resize(S, n) changes length and provides storage;
sys\reserve(S, n) ensures reserve without changing length. Fixed length cannot change
and reserve/capacity do not apply to fixed Arrays. All auxiliary operations belong to sys and reserve no global member names.

<a id="system-indexof"></a>
### 2.4. A field's index

`sys\indexof(field parent)` returns the physical index of the unique occurrence of `field` among
the immediate elements of Structure `parent`. An absent field or multiple occurrences of the same
reference produce an error under the ordinary failure rules.

`sys\indexof(field index parent)` selects occurrence `index` of that same reference, counted from zero,
and returns its physical index in `parent`. A missing selected occurrence is an error.
The occurrence number and returned index differ: when a reference occurs at positions 2 and 5,
`index = 1` returns 5. Both forms receive `parent` explicitly; there is no zero-argument form.

Lookup uses the field's identity/reference, not an equal name or primitive value. It follows neither
nested Structures nor graph references. Structure and Array<@> use one mechanism for reading immediate
elements. Reuse existing addressing; no reverse-index table or per-write maintenance is needed.

<a id="type-by-range"></a>
<a id="value-record"></a>
## 3. Value record: the type beside the value

**Physical record contract.** Every graph value record has the form
`{TypeRef value}`. TypeRef is the direct reference/address of the canonical
immutable system Structure describing its complete type. It is not an integer
counter, registry index or encoded tag. Arena intervals establish ownership;
they do not determine type. Primitive, reference, Structure, Array and callable
requirements all use this same type-description mechanism.

`value` may contain the value itself (for primitives), an LMX header with a pointer
to `storage`, or a pointer directly, depending on the `type` field of the
`{type value}` record and the specific way the arena is organized. For an Array, value contains the instance descriptor; a pointer-to-Array value
contains a pointer instead. The payload occupies exactly its described storage. Elements and slots
remain in the separate backing named by Lmx.storage. The logical record size is
`LMX_POINTER_SIZE + payload_size(type)`; it is neither a largest-value reservation
nor a C union. `uninit:T` contains only its TypeRef to the absence description:
zero payload bytes and no reserved future T cell ([§3.1](#uninit-record-control)).

The terminal declaration `int: x 10` remains directly represented by the record
«TypeRef for int, value 10», with x in the ordinary address-to-name table. A path
selects `S\x`, not `S\int\x`; this is the declaration's physical encoding, not
deletion of its source ([semantics](LMX_semantics.en.md#primitive-declaration-is-the-element)).

For a genuine initialized record, p points to its first payload byte. The prefix
cell is at `byteAddress(p) - LMX_POINTER_SIZE`; loading that cell once yields the
address of the system type Structure. The following is explanatory C/ABI notation,
not an additional LMX type spelling:

```c
typedef const Lmx *TypeRef;
#define LMX_POINTER_SIZE (sizeof(TypeRef))
TypeRef type = *(TypeRef const *)
    ((unsigned char const *)p - LMX_POINTER_SIZE);
```

B = LMX_POINTER_SIZE is the platform-dependent width of the stored TypeRef
pointer, expressed in bytes. The C projection defines it as sizeof(TypeRef).
Subtract B, not a fixed four bytes or sizeof(size_t). size_t remains the type
for object sizes and lengths; no pointer-width equality is required. The single
prefix remains a direct pointer, without another field or integer type-ID lookup.
The prefix-cell address and the descriptor address loaded from it are different.
A bare field expression is not guaranteed to be an address: `@S\field` explicitly
addresses a ready graph place. Computed declaration paths, reference-variable
cells and ordinary native locals keep their separate address contracts (§17).
The formula must not be applied to a native local or a dense Array<T> element:
neither has its own graph-record prefix. An uninitialized record has no p naming
a T payload; inspecting its TypeRef does not license reading nonexistent T bytes.

**Alignment.** Align the payload for both its actual type and TypeRef, so that
both the immediately preceding pointer and payload support ordinary typed aligned
accesses. Padding goes before the prefix, between records, never between TypeRef
and payload. On a target with eight-byte TypeRef, four-byte int and eight-byte
reference/double/size_t, an int record has 12 logical bytes (typically a 16-byte
step), and a reference/double record has 16. When a 24-byte Lmx header is stored
directly in `value`, the record has 32 logical bytes. An
uninit record has only eight logical bytes. Actual allocation steps obey the next
record's alignment; allocator padding is not payload or future initialized storage.

`sys\typeof`, indexing, dereference, admission, copying, merge and collection
obtain complete type and payload layout from the record's TypeRef. Dense numeric
storage remains untagged T; native locals use their call/place type contract.
The canonical description includes qualifications and uninitialized distinctions.
A named model or a similar field layout does not by itself change an object's type:
a complete TYPE requirement is normalized and interned when consumed, and a ready
value is admitted by directed `satisfies` without retagging. Ordinary/immutable
Structure requirements have distinct descriptions; an already published ordinary
Structure cannot become immutable by relabeling. There is no separate executable-fn
or sub storage category, nor an embedded VoidArray.

The normalized complete LEFT determines TypeRef. Equivalent `[][]int` and
`[](2)int` share it; `[]int` arrays of lengths 2 and 3 share it; `[2][3]int` and
`[3][2]int` do not. Names, initializer rows, actual length and reserve are not
interning parameters. Explicit `[N]int` evaluates N once and reuses the canonical
description for the resolved requirement. Type descriptions have a finite
bootstrapped meta-description; their own type references may form ordinary graph
cycles. Stable references remain valid while any live record, saved TYPE value
or native binding needs them. No bit flags or second type interner are introduced.

For a primitive/pointer T that permits uninitialized state, omitted initialization retains the language place's T
requirement while the graph record refers to `uninit:T`. Absence is `nil: T`, or
`nil` where T is known; it is distinct from truthiness and input `required` selection.
The [migration guide](../../projects/kernel-runtime.md#type-layout) identifies old int-code sources
and integration gates. Their existing receipts do not validate this new ABI;
production implementation and parser/runtime acceptance remain **NOT_RUN**.

<a id="uninit-record-control"></a>
### 3.1. P01 resolved — a TypeRef without a value

**P01 resolved.** An uninitialized record has no value payload and reserves no
T cell. The former nested outer/inner record, preallocated T storage and stable value-cell retagging
requirements are superseded. The clean graph fully and literally represents the written source,
including terminal primitives in their own `{type value}` encoding; for an uninitialized leaf that
value has size zero. All receivers, including `for`, `if`, `merge`, `copy` and `import`, remain as written.

Assignment in an execution frame changes the selected local place, including a permitted transparent
caller place. It does not modify the source graph. A write into the clean graph stores the value into a
`{type value}` record; into a record without a value it is impossible (the author's clarification of 2026-11-30).
For example:

| Operation or state | Graph fragment at `S\novalue` |
|---|---|
| Source declaration `int: novalue` inside S | `{TypeRef(uninit:int)}`: the type reference only, no value bytes |
| A call's local `novalue := 5` | Source stays `{TypeRef(uninit:int)}`; the frame holds the assigned value |
| Write into the clean graph `S\novalue := 5` | Impossible: there is no value place; the translator and the interpreter reject it |
| Write into the clean graph `S\i := 0` with `int: i -1` | The value is stored into the record `{TypeRef(int) 0}` |

Such a write would break the printing of the clean graph by `sys\toLmx`. Only the physical write
`S[n] := v` replaces the reference in `storage`; it does not check this.
Copying, `sys\typeof`, serialization and collection use the
record's actual type and payload size; none may read or copy imaginary T bytes from an `uninit:T` record.

The existing stability of Structure/Array descriptors and the descriptor-plus-index contract of L3
Array-element references concern those objects. They do not impose address equality between an old
zero-payload fragment and its replacement. Ordinary target lifetime and explicit graph ownership
rules remain applicable.

[The resolved P01 record](implementation-notes.en.md#uninit-layout-conflict) and
[kernel §3.2](kernel-implementation.en.md#primitive-storage) state this same author decision.
The anchor is retained for existing links; no author question remains here.

<a id="pool"></a>
## 4. Allocation of records

Every arena has one stream of records “TypeRef, value”: records are issued successively from
its chunks so a Structure's descriptor, slots, and fields can be placed together. A chunk is never
reallocated; growth adds a chunk, and issued record addresses remain stable until their ownership
is released. There are no chunks by type and no typing by address. An interval index remains only
for ownership, attachment, and collection. Earlier typed-pool transition steps are historical
implementation provenance, not an alternative layout contract.

In a graph Array, `void *storage` holds the address of the element storage. For a numeric `Array<T>` it is a dense block of T; L2 obtains a pointer to the actual element type from the TypeRef of the Array's record, not by classifying the storage address. A pre-existing block of `void *` slots cannot be read as an arbitrary `T` array merely by casting its pointer. Addressable graph-reference slots retain their own `void **` and stored-value conversion contract.

<a id="method-array"></a>
## 5. Native entry and Array

Native is an ordinary descriptor in call tables containing entry variants, signatures, binary-module/entry names, and L1/C paths. Machine addresses are bindings of the current process, not persistent addresses for another run. Every language Array has an instance Lmx in value. Dynamic Arrays can resize and
reserve; fixed Arrays allocate their specified storage at declaration, have no capacity
and keep their length. Element assignment replaces neither descriptor nor storage pointer. Strings remain exact-length char Arrays without trailing NUL; NUL belongs to the C door.

<a id="arena"></a>
## 6. Arena

Each Message owns one logical arena, which may contain multiple chunks.
Within a common canonical type context, `lmx_arena_attach` transfers donor chunks
without moving record addresses or TypeRefs. It retains the metadata ownership
needed by those references after the donor is released and transfers any optional
capacity association. There is no type registration by address ranges. A different
context or process must intern full descriptions and relocate type references as
part of restoration, not retain stale numerical addresses. One arena is not accessed
concurrently by several threads. `mark/revert` rolls back failed copy/merge
construction; simple mode retains stable addresses without GC. Independent immutable
branches follow the [ordinary ownership contract](LMX_semantics.en.md#eternal).
Type metadata must outlive every dependent record, retained token and native binding.

<a id="array-capacity"></a>
### 6.1. Array declaration, fixed/dynamic storage and assignment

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

<a id="message"></a>
## 7. Message record

The closed `LmxMsg` record has exactly `running`, `success`, `handoff_ready`, and `graph`. Its local identity is the record address. Mail, scheduling, and Thread parent are not its fields. `running = 0` during a turn requests stopping; user code sets `success = 1`, which suffices to stop a Thread at the turn boundary; the system does not reset `success` to zero. `handoff_ready` permits storage handoff. `graph` refers to the language root.

<a id="thread"></a>
## 8. L3 Thread

Not every Message runs. A running Thread is allocated from the outset as `LmxThread` with `LmxMsg` as its first member by value. The Thread address equals this prefix address; tail access requires exact Thread classification. A standalone `LmxMsg` cannot become a Thread in place.

Direct children live in the sole child collection held by `Thread.children`, using the common
variable-sized Array storage mechanism. This is Thread state, not a `message.graph` field. `Thread.parent` belongs to the Message hierarchy and does not modify `Lmx.parent`. Competing workers may not execute one Thread identity.

<a id="root-close"></a>
### 8.1. R0 and shutdown

Program startup always starts R0 as an ordinary child L3 Thread of the top stub
parent and executes its CODE from the beginning. Its executable entry is an
ordinary C method with a local pointer to the R0 graph, including for interpreter
execution. This creates no persistent global root pointer or hidden graph-data
repository. R0 has no DATA and no user actuals: no artificial `data = code`, empty
service DATA Structure, or field `data` is supplied. The stub Thread parent is not a source-graph DATA parent, and no Thread has another Thread as a lexical C parent: Threads are independent in the lexical C sense and in memory even when assembled together ([Thread independence](LMX_semantics.en.md#thread-independence)). Internal Thread launch parameters and settings
belong to runtime preparation; they are neither source fields nor user formals.

The common activation mechanism accepts the selected CODE's optional actual DATA
parent and skips only the input pass when that DATA is absent. R0 retains
ordinary CODE namespace preparation, local declarations, arbitrary calls,
dispatch, cleanup, and exits. Reached forms follow their ordinary contracts,
including DATA-consuming arguments of ordinary calls ([norm](LMX_semantics.en.md#root-entry)).
No root-specific parser, registry, synthetic DATA, `Main` discovery, or selected
service function replaces root startup. A named test invocation is an ordinary
call after startup. If the stub parent has arguments to deliver, it sends an
ordinary message to the running root; it does not invoke R0 with user actuals.
See the [common activation sketch](kernel-implementation.en.md#root-activation).

The top scaffold has no parent but gains no special API. Shutdown cascades
through each Thread's sole direct-child List. A host watchdog controls the whole
subtree's timeout; expiry terminates the process rather than declaring partial
shutdown successful.

<a id="mailbox"></a>
## 9. Mailbox

Each Thread owns an `LmxPost`. `staged` prepares the current turn's messages, a successful boundary publishes them to `outbox`, and `inbox` holds admitted but untaken messages. An `inbox` element is the inseparable pair `[target, source_arena]`: the producer does not mutate the recipient arena; its owner attaches the donor before releasing the target. Failure retains the pair. Admission order is FIFO.

`inbox` is a ring over a dynamic Array with the ordinary compact/reserved capacity contract; no auxiliary exists when capacity equals length. One reentrant LmxPost monitor covers admission, take, and count; outbox/staged remain owner-local. Post uses the same mailbox; see the [language API](LMX_semantics.en.md#thread-message-api).

<a id="own"></a>
## 10. Structure execution

Execution uses the selected source Structure `C` in the code role (its data is `parent(C)`; R0 has no data) and a local namespace under the [norm](LMX_semantics.en.md#call-frame-20261115). Locals are not published and element assignment does not change length. Explicit common operations change size. Edit-application timing for executable code follows the [endturn boundary](LMX_semantics.en.md#explicit-compilation).

<a id="call"></a>
## 11. Call

<a id="call-receivers"></a>
<a id="structural-call"></a>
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
required target explicitly. It executes C itself, without looking for a child
named code. No call substitutes another DATA parent. `NewContainer: ExistingCode`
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

<a id="return-in-data"></a>
### Result: `return` in data

A result is described by the field `return` in the data: `return: int` or a nested block. Such a declaration assigns nothing
and is not a shared mutable cell of recursive activations. In code, `return` is the return receiver:
a bare `return` is kept, `return: value` passes a permitted result to where it is described,
and reaching the end of the code does not create a `return`. The rules of a structural result, of the receiving places and of cleanup
are kept. Both `call` and an ordinary call of a Structure may return a value under this contract; the former
unconditional ban “a launch of a Structure has no result” is removed together with `fncall`.
[Norm](LMX_semantics.en.md#return-in-data).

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
### Call frame

Each independent activation context has its own DATA places; nested calls reuse an applicable active DATA frame and keep separate CODE locals ([DATA frames](#retained-data-frame)). An ordinary call through a pointer variable takes DATA from the target’s `parent` regardless of the variable’s scope or how it acquired the address. In the two-argument `call`, `args` supplies values for the inputs, and the target’s `parent` describes the result. `args` in `call` contains the explicitly supplied material.
At entry the runtime only binds the arguments and transfers control to CODE. The body executes
its reached instructions in order. An explicit value replaces its default source in the namespace,
so that default does not execute. Ready terminal declarations use their stored values; a computed
initializer remains a description until its contract requires it. Reading an own computed input
obtains its value through the common mechanism. Explicit source-graph paths remain different:
a path reads the written record and does not execute its RHS; the record `int: field f()` is the Structure `int`,
the path `D\int`. Given `@: fptr getFuncPtr()`,
consuming the local `fptr` obtains that initializer's reference; `fptr("hello world")` then invokes
the resulting callable, without treating a bare reference as an implicit call.

<a id="declaration-arguments"></a>
### Declaration receivers supplied as arguments

A place-declaration receiver supplied in a CODE argument context is read as DATA. The received
material is its written declaration as an ordinary Structure, not a call executed during passing
or the result of evaluating its initializer. This distinction follows the resolved head's declaring
contract, not a list of names or a second parser.

| Supplied form | Destination and retained material |
|---|---|
| No outer named assignment | Supply the declaration Structure at the current positional input under ordinary admission, regardless of its internal name. |
| An outer `name := declaration` names the actual | The outer assignment chooses the receiving formal; supply the declaration Structure under that formal's ordinary admission and retain its own internal name. |

No receiving input is selected by looking up the declaration's internal name, including when it
coincides with an input name. Native lowering and interpreter reception have no found-name/absent-name
branch for that name. An explicit outer label naming the formal at its current position keeps the
positional counter active. Naming another position disables it, after which every later actual
must be named. Only that outer label uses a signature interface's public-name-to-position map;
the declaration's internal name is neither rewritten nor used as an actual label. The ordinary
common sequence processing remains; passing this DATA form executes no initializer.

For example, with receiving inputs `iteration` and `body`,
`iterate(int: item numbers\next(); (item *= 2))` supplies the declaration to `iteration` and the
body Structure to `body`. If the receiving data instead has an input named `b`,
that coincidence does not select it. For example, with reference inputs `a`, then `b`,
`g(int: b producer(); ())` supplies the declaration to `a` and the empty Structure to `b`.
`g(b := int: a producer())` explicitly supplies the declaration to `b`, retaining its internal
name `a`. Neither transfer runs `next()` or `producer()`.

Executing the accepted declaration form extends the root namespace of the receiving execution.
The first reached execution establishes its typed place; later executions update that same place
as execution of that one original declaration and reevaluate its RHS. A call rejects two distinct variable declarations of the same name at one level in its DATA or CODE. The binding holding the
accepted form is not replaced by the value it produced. In the iteration example, `body()` reads
and writes the established `item` directly; entering the body or reading `item` does not call
`numbers\next()` again. The body retains its physical parent in the original argument Structure,
not the library method's parent. The namespace relationship neither reparents the supplied forms
nor copies their fields into the source code. Truly nested scopes keep ordinary shadowing, and a
new independent receiving call has its own context. There is no frame publication, copy-out, or
implicit lifetime extension.

The associated body's other source-context places remain live. In an accumulating `demo`,
`total += item` writes the existing `demo` place `total` and reads the receiving execution's
established `item`. This uses the existing associated-body context, not a fresh fallback copy
of total or a new closure representation.

Ordinary `Producer()` or `Producer: argument` remains a CODE call when Producer is not a
place-declaration receiver. Receiving an ordinary reference to a Structure does not publish all
its fields into the root namespace. Each invocation has its own CODE locals, control state and result.
A nested call reuses the applicable active DATA places under the [ordinary frame rule](LMX_semantics.en.md#retained-data-frame).

In DATA and CODE all lexical names are visible from their declaration onward in their scope and below, including Structures, callables, variables, and `const`.
A method's body is consumed after its owner's DATA has been completed. It may therefore use a sibling declared later in that DATA, including a later subgroup's method. This does not make a later declaration available to an earlier direct DATA reference atom or expose a future CODE local before its declaration is reached. Visibility is checked at the reached use, not by executing a method while its DATA declaration is being built. [Full rule](LMX_semantics.en.md#declaration-visibility).
A direct path such as `S\[i]field` from an available `S` can link to a later field during clean-graph construction.
In CODE a declaring receiver introduces a local name when reached. A branch-local name stays within its branch.

<a id="shadowing-levels"></a>
A variable declaration in a genuinely nested scope creates its own place and
shadows an outer name. A call rejects two distinct variable declarations of the same name at one level in its DATA or CODE. Reaching one original declaration again in a loop or a
later call follows that declaration's ordinary initialization/update contract;
it is not a second source declaration. On leaving the inner scope the outer
place and its binding policy remain. A future local declaration does not mask
an earlier outer-name use. Same-named ordinary Structure definitions may coexist
and require explicit occurrence indexing; this does not admit duplicate variables.
Explicit graph paths retain their visibility/access and do not execute a selected
initializer merely by reading its record.

<a id="inline-declaration-control"></a>
In the [control example](LMX_semantics.en.md#inline-declaration-control), the new local `missing` has no actual, initializer, or available lexical/dynamic source. `int: seen missing` rejects the distinct `uninit:int` type; initializer 9 permits consumption while outer x stays 5. This is a negative control for absent sources. An empty source-graph record does not itself cancel binding to an initialized active lexical DATA place; the [frame-value example](examples/dynamic_binding/008_frame_value_binding.lm3) provides the positive omitted-actual control.

<a id="binding-executors"></a>
### Native code, the walker and the bridge

A DATA input is not necessarily a new unshared native local: an applicable active DATA frame is reused at any depth. In that case lowering must retain the established place and its immediate write visibility, using the existing place/address transport where needed. Ordinary by-value input lowering is valid only where it preserves that place contract; allocating a fresh copy and copying it back or restoring old arguments at return is not equivalent. A new actual updates the selected DATA place after ordinary admission, while omitted actuals retain its current source/value. The logical type remains `T`, CODE locals remain per-invocation, and independent contexts do not share frames merely because their source `D` pointers coincide.

A direct native-to-native call is kept wherever the selected implementation, types and binding are known.
For a newly created unshared own place, autofill may be lowered as a parameter of the same `T` as an explicit actual; the transparent caller place,
as a hidden address of the caller's cell; the former binding (fallback) gives an own place.
A common C body may be shared between modes through adapters, and an adapter must preserve the owner of the record
and the behaviour of `@`. With identical explicit actuals the mode of a particular hidden input may differ
because of the caller's context and the receiving dynamic declaration: an existing native entry must match the real contract
or receive a correct description of the place. One code may have several actual signatures, including a single
explicit contract with different place modes (own copy, caller's place). The adapter uses the existing ABI and place descriptors to preserve that distinction; no new user
pointer types are introduced. Service C functions, the bridge and the `call` dispatcher do not replace the caller's context with their own
service locals: the language's sources are determined by the program location of the call.

An ordinary native local has no arena header `[type][value]` ([§3](#value-record)): its type cannot be read
from a TypeRef prefix before its address. The type, the access mode, the initialization state and the applicable restrictions of the place follow
the common place representation and the call contract. The four combinations -- native to native, native to walker,
walker to native, walker to walker -- give one observable behaviour: `x` has one logical type `T`, and a permitted
write changes the same logical place. For a run-time target unknown at translation the existing
mechanism of access to the permitted local contexts is kept; the raw C stack is not explored as a dictionary of LMX names,
and there is no static transitive closure of requirements.

Load-dirty, flush, publication of local frames and copy-back on exits are not brought back. A read through an
alias is not turned into a snapshot without proof that the observable behaviour under nested calls is kept.
Explicit compilation, the existing native/walker choice and the endturn boundary are kept; the absence of a suitable
native entry does not start hidden compilation; there are no permanent caches of all environments and no automatic
graph invalidation. `restrict` is not applied merely because a pointer is passed hidden or because of dynamic binding: such a C contract needs
a separate proof that no forbidden overlaps exist.

A transparent link does not extend lifetime; the address of a temporary C local does not become a portable structural reference,
and the rules of Message and arenas do not change. At `yield` the selected binding is not rebound to a same-named local of the new
caller: resumption uses the state of the saved activation and the ordinary lifetime restrictions.
[Norm](LMX_semantics.en.md#binding-executors).

<a id="catch-common-model"></a>
### `catch` in the common model

`catch` contains shared DATA declarations and one or more named CODE children. Each CODE has that container as its actual parent; inputs and the result description through `return` belong to the shared DATA. A named handler admits an ordinary explicit call, a call through a reference, and `call`, with the common rules for arguments, admission, frames, and results. Compilation uses the common execution mechanism. On `throw` delivery, the name selects one CODE in the original enclosing scope; a straight-line pass skips all bodies, continuation after handling is after the entire `catch`, and control-flow targets retain the delivery contract. An explicit ordinary call has an ordinary activation and returns to its call site. Grouping does not lexically capture outer CODE locals; `throws` and cleanup follow the common rules. [Norm](LMX_semantics.en.md#catch-common-model).

<a id="native-structures"></a>
<a id="direct-access-cache"></a>
<a id="explicit-compilation"></a>
### 11.1. Explicit compilation and direct native calls

`sys\compile(@S)` includes clean-graph construction/checking (from sources only when they are given; an already built runtime or clean graph is used as it is), L1/C generation, the required build tests, which run in interpretation mode on the graph being accepted, and only after they pass machine compilation and registration of resulting variants in call tables. Construction/checking executes no program, initializer or test; the separate test phase interprets the graph being accepted and executes only the checks reached through ordinary build/receiver contracts; the candidate and helper calls of a check follow ordinary dispatch inside that interpreted run, which is not a bypass of the interpreted mode. Compilation does not launch S's application entry. The build chain reuses working builder code; at run time the translation and machine compilation are planned to be done by the separate SLJIT module ([runtime backend](kernel-implementation.en.md#runtime-backend)). sys\translate returns L1 and errors, not LMX or installed native. Failed compilation, including a failed test, installs no new entry and does not undo the effects of the code already executed; no candidate copy, snapshot or rollback of the graph is made, and a test copies explicitly when it needs isolation ([acceptance boundary](kernel-implementation.en.md#acceptance-boundary)).

Known native code calls the known variant directly in C with actual and hidden arguments.
That call needs no graph packaging, call-table lookup, or universal trampoline.
Dynamic selection uses call tables. One code may have multiple actual signatures,
including those caused by different modes of hidden inputs ([executors](#binding-executors)).
Explicit paths, `node` and the necessary passing of their references remain.

Graph edits are not tracked for native. Remove automatic clearing, dependency scans, reverse
invalidation tables and maintenance, transfers, and generation. Do not replace them with dirty,
versions, per-endturn hashing, or a universal journal. Ordinary memory mechanisms remain only
for their actual purposes. Without explicit compilation machine code need not refresh.

For a direct A→B link, compiling only B does not rewrite old A. Updating that chain requires explicit
compilation of a common unit containing the needed callers and targets. This is builder work, not a check at every call. Code that the planned SLJIT module produces at run time follows the same rule: it is published only by explicit compilation and endturn, without automatic tracking of callers and without reverse tables. Ready binaries of the corresponding ABI can bind to a restored clean
graph without retranslating it. ToLmx saves the selected Structure; for an L3 Thread this includes
all tables of its arena, including call/native. The arena owns them, not R0's fields
(R0 has no data and no artificial fields, [§8.1](#root-close)); external tables are not automatically attached to arbitrary S.

<a id="endturn-receiver"></a>
### 11.2. sys\endturn

sys\endturn() ends the current turn through the common exit mechanism. Registered finally cleanups
of exited scopes run in reverse order; ordinary catch does not intercept this system exit.
It neither returns to its call site nor retains a stack continuation.
Ordinary turn-boundary processing follows cleanup. The receiver itself changes neither running nor
success and does not complete the Message; a subsequent turn starts at its ordinary entry.
Before the boundary, edit-application timing may differ between walker and native.
After successful explicit compilation and endturn the next entry uses the prepared update.
Endturn alone detects no changes, compiles nothing, and publishes no locals; it is not flush.
Old machine code is not released while its frames and finally cleanups are still executing.
[Norm](LMX_semantics.en.md#endturn-receiver).

<a id="child"></a>
## 12. Child reservation

A child is built in its own arena. It is absent from `Thread.children` until successful publication; publication at turn end adds its physical reference to that List without changing the source graph. Failure cancels the reservation but does not roll back arbitrary prior graph writes.

Adoption checks whether owners of `independent: immutable` branches used by the child remain on its new Message-ancestor chain. Failure leaves membership and `Thread.parent` unchanged. `adopt: msg newParent` performs adoption; `independent: msg newParent` separately prepares this particular adoption by copying only obstructing branches into `msg`'s arena, without changing the parent. These operate on the Message hierarchy, not `Lmx.parent`.

<a id="copy-merge"></a>
## 13. Import, copy and merge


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

<a id="satisfies"></a>
## 14. satisfies

`satisfies` checks used fields at every nesting level explicitly accessed by Consumer and primitive compatibility under the actor's conversion table. A child actor inherits that table. A specified `test` executes after interface checking and supplies the analytical part of typing. The `satisfies` result, including executed `test` checks, is cached; results established during compilation are already in the cache. Native L2 does not call `satisfies` automatically after compilation, only explicitly from user code. The interpreter and native L3 perform maximal checks at reached operations.

An established correspondence maps required model fields to the candidate's actual physical fields,
including differing field order. It belongs to the reception or traversal that obtained it and is
retained for those reads, address-taking operations and explicit graph writes. The next traversal
builds its information from the graph. The arena has no persistent store of these concrete field/namespace maps
and no separate map for `call` or DATA; call-local places are not published. The map does not copy the candidate
or waive another Consumer's checks.

The common kernel separately maintains the required table of completed directed TYPE-pair checks. Stable full
requirements reuse their result under the applicable type/conversion context, including between calls. This table
does not replace a current reception's field map or value-dependent, range, lifetime, or access checks.

Admission follows the same stages as [L3 §7](LMX_semantics.en.md#admission):

- When compiling a call, the translator checks its statically known interfaces without executing candidate bodies,
  computed initializers or `test`.
- The setters and operations on `dynamic: x` use common checking code in interpreted L2 and L3 and in native L3. Native L2 calls the `sys` method core without automatic checks. In native L3 an outstanding requirement on a use of `dynamic: x` is checked against the actual type before the operation. An explicitly written `satisfies`
  remains an ordinary reached operation.
- The interpreter uses the standard `satisfies` automatically at reached calls, checking used fields at every nesting level explicitly accessed by Consumer. Dynamic reception uses this same admission
  contract rather than a permanent certificate for all future calls.
- After clean-graph construction and L1/C generation, required build tests run in interpretation mode on the graph being accepted through ordinary build/receiver contracts, before machine compilation. Required runtime tests run at their reached admission sites. Test, candidate and helper calls made inside that interpreted run follow ordinary dispatch; it is not a bypass of the interpreted mode. Merely storing a `test` form
  in nested DATA does not execute it or add a discovery pass.

Target resolution does not run defaults, converters or tests speculatively
to try alternative argument interpretations. Receiving a selected actual still applies the required conversion at actual
consumption: `u16(256)` into `u8` can fail its range check. A primitive write does not acquire an
extra automatic `satisfies` call or rerun all user tests merely because it changes a value.

A variable declaration in a genuinely nested scope creates its own place and
shadows an outer name. A call rejects two distinct variable declarations of the same name at one level in its DATA or CODE. Reaching one original declaration again in a loop or a
later call follows that declaration's ordinary initialization/update contract;
it is not a second source declaration. On leaving the inner scope the outer
place and its binding policy remain. A future local declaration does not mask
an earlier outer-name use. Same-named ordinary Structure definitions may coexist
and require explicit occurrence indexing; this does not admit duplicate variables.
Explicit graph paths retain their visibility/access and do not execute a selected
initializer merely by reading its record.

A raw pointer-slot replacement uses an admitted `[]@` view; it changes the stored
address, not the name associated with that slot. Named typed-place assignment
instead changes value while retaining type. Later admission reads the current
graph under the same contract.


An ordinary structural model matches used fields at every nesting level explicitly accessed by Consumer. A resolved signature requirement selects the
separate positional-signature rule inside this same `satisfies`: ordered input count/types and
result presence/type, with the candidate contract obtained from its actual parent. It does not
compare parameter names, defaults, or the body tree. The public-name-to-position mapping used by
calls through a signature-constrained reference is retained without reordering actual effects. This is one admission
engine with two requirement rules; existing boundaries between interface checks, conversion,
`test`, and prepared native execution remain ([the named signature](#fn-signature)).

<a id="gc"></a>
## 15. Collection

GC belongs to the arena. The kind and the size of every traced value come from the TypeRef of its record ([§3](#value-record)). Roots include Message, live graph, mail, execution state, and `Thread.children`; Thread state retains that List independently of source fields. From a live value, collection also follows an established `satisfies` correspondence to its required Structure: replacing a graph field does not release the model while that value still needs its admission. This rule does not retain a transient admitting frame; retirement of the frame removes a record that depends on it. These are address-proof dependencies, not hidden graph fields. The owner retains constructed `independent: immutable` branches until its arena is destroyed. Simple mode does not collect. Unloading a later module needs a separate contract and is not invented here.

<a id="special"></a>
## 16. Special L2 operations

The kernel provides record allocation, the reading of a record's type, arena attach/revert, mail, Thread turns, calls, child reservation, copying/merge, and collection. These operations do not create another namespace or auxiliary execution graph.

<a id="lowlevel-scope"></a>
## 17. Machine profile

L2 machine types retain the representation and numeric semantics of corresponding target-platform C99 types, including the signedness of plain `char`. L3 does not gain raw memory access merely because its graph uses pointers internally. L1 has a separate C-like surface.

<a id="lowlevel-address"></a>
## 18. Addresses, loading, and writing

Field addresses returned by [descriptor](#get-descriptor) are actual typed places:
`Lmx **`, `size_t *`, `void **`. This differs from an ordinary graph-slot
address `void **`: it cannot arbitrarily be read as `Lmx **`, whereas S.parent itself
really has type `Lmx *`. Even if S.parent and S share a numeric address, an explicit
dereference reads the field by its type. Loading and writing are general for any finite
pointer depth, including references and function pointers. Explicit `S\field := value`
and dereferenced writes are not assignment through a bare Structure or function name
and are not prohibited by that rule.

A reference place is declared with the name first among the receiver's arguments:
`@: p 0`, `@: p @myModel`, `@Model: p 0`, or `@Model: p @myModel`. The first argument is a
place-name atom and is not invoked; a supplied initializer uses the resolved receiver's ordinary
contract. In `@: p @myModel`, `@` declares `p` as a void pointer to the Structure `myModel`.
In `@Model: p @myModel`, the place name and target are the same, and the head requires the target to satisfy `Model`.
The value in `@Model: p 0` is null. The former three-argument requirement/candidate
form is withdrawn.

A nested `@: p Model: Other` is not the typed declaration `@Model: p @Other`. In a CODE-consuming
position, `Model: Other` is an ordinary call if Model resolves to a callable; it is not an
alternate notation for requirement plus candidate. Anonymous Structure values and bare references
are not calls. A place-declaration receiver supplied as a CODE argument is preserved as DATA
material under §11, without executing its initializer. These distinctions follow one P0 parser
and the resolved head's contract.

Initial `@: p` declares an absent reference with the corresponding uninitialized TypeRef and
no value payload; `@: p 0` instead supplies an initialized null reference. A later address write
does not retroactively impose a model requirement. Pointer depth `@ⁿ:`
has no arbitrary numerical cap. An ordinary Structure call used as an expression may return the
value described by `return` in its actual parent DATA; neither fncall nor separate substituted
DATA is required. Structural declaration names themselves are not mutable reference variables.

`@: ptr @method` declares a new pointer place initialized with the address of the known method Structure. `ptr(args)` invokes its stored target; `ptr := @otherMethod` updates that pointer place under its existing type requirement. Executing a second declaration of ptr at that level in CODE is an error. A value already held in a pointer variable is passed as that value, without adding another address operator. Unary `@ptr` separately obtains the reference cell's numeric address; it does not return its stored method reference or change ptr's declared reference type. Numeric address use and dereferencing follow the selected level's machine-address contract. The detailed rules of these forms are in [L3](LMX_semantics.en.md#ordinary-var) and [method-reference assignment](LMX_semantics.en.md#method-reference-assignment); the special name `data` is removed ([what is removed](LMX_semantics.en.md#removed-builtins)).

For a namespace variable, unary `@x` addresses the selected logical place: the current call's real local cell or, for the transparent caller place, the caller's real place ([§11](#binding-caller-place)); taking the address is not a write and does not extend lifetime. For computed input `int: x next()`, `@x` obtains its value and the address of its ordinary local int cell. When `D\x` selects a ready source-graph place, `@D\x` retains that place's own address. When the data retains computed declaration `int: field getValue()`, `@D\int` addresses the record of the declaration, the Structure `int`, and getValue() is not executed: the selected record is not executed (the author's decision of 2026-11-17). A write into the clean graph changes the value of a field declared with a value; into the Structure of a computed declaration and into a record without a value it is impossible. No automatic transfer connects the local place and the graph. [Common rule](LMX_semantics.en.md#computed-field-address).

In the existing native path, `emit_call_result_value` declares typed `l2_tN`, and `emit_dyn_tail_value` passes `&l2_tN` as the result destination. Reuse this place when taking the address, without another call, a second cell, or a special allocation for `@`. The walker uses the ordinary addressable result cell. The existing place's ordinary lifetime rules apply.

A reference field retains its exact pointer type; a primitive uses its typed cell. An ordinary graph slot physically holds void*; an alias through Lmx** does not replace that representation. Pointer depth is unrestricted; an evaluation temporary's address does not replace a ready place's own address.

Prefix `\p` follows a reference. When `p\field` selects a field of the clean graph, an assignment to it is a write into the clean graph: the field receives the value and keeps its declared type; the translator, the interpreter and native L3 track it by `satisfies`, native L2 does not do this automatically, and such a store checks no modifiers. When `p` addresses an explicitly imported machine record, its ABI governs field access. `@array[i]` addresses an element of the array's backing storage. Native L2 adds no automatic index bounds check. L3 and interpreted L2 use checked access.

Taking an address does not extend the target's lifetime. During execution, `const` protects a frame or namespace binding and `immutable` protects the value itself. A write to a protected execution place that is visible to the translator is refused at translation time. If such a write reaches native L2 execution, it is unchecked and its result is undefined. [Writing the clean graph](LMX_semantics.en.md#graph-fragment-assignment).

Ordinary Array indexing has no from-end interpretation: `array[-1]` is not a valid way to select the last element. Negative relative offsets should be expressed through a suitable pointer, for example `\(p - 1)`, under its ordinary lifetime/allocation contract. L3 and interpreted L2 apply the existing final-element bounds check. Native L2 omits those automatic checks; their absence does not make an invalid Array access valid. A statically known invalid Array index may be diagnosed during preparation, without adding a native runtime sign/bounds check. A negative slice bound is different: `array[-1:]` selects the last element through the [slice contract](TERNARY_AND_SLICES.en.md#negative-index). Reads, writes and address-taking retain one common address calculation; no per-coordinate bounds checks or hidden row descriptors are added.

<a id="lowlevel-array"></a>
## 19. Raw C storage

A `c.*` token is an explicit C door. A language Array remains an `Lmx`-based graph object with typed elements; it does not become a raw C array. Conversion between them requires an explicit operation accounting for shape and lifetime. Typed arena arrays are internal storage, not another kind of language Array. L2 introduces no special `c.array` entity.

<a id="lowlevel-abi"></a>
## 20. External types and ABI

The common P0 reads compact foreign heads using one rule for `c.` and `py.`. In L2, names following `c.` address the C surface. A target following `py.` is resolved at execution in the selected Python session and is also available in L3. A user-defined Python function requires no LMX registration. [Foreign head grammar](LMX_grammar.en.md#foreign) · [Session management](../../include_languages/python/API.md).

`cast: (T) value` is a machine cast, not a checked L3 conversion or proof of range, alignment, or lifetime. `c.name` selects a foreign C symbol; its adapter defines arguments, result, and ownership. `c.sizeof` means C `sizeof`, not Array length or Structure field count. `include` and `os` select explicit dependencies and a platform branch, not runtime module discovery. The action of `include:` and `predef:` needs one argument, the name of a dependency, so several arguments may be written and each is taken in turn, in the written order, as with the receivers of [qualification](LMX_semantics.en.md#qualification).

`os` selects a target-platform branch but introduces no separate comparison of branches for equal method sets, signatures, or serialized contracts. Differences between branches are not errors in themselves. Selected declarations and bodies use the ordinary L2 mechanisms; wherever a receiving site requires compatibility, the ordinary `satisfies` admission and its address map apply, as outside `os`. Selecting a branch creates neither an additional common interface nor a private `os` admission mechanism.

The existing `os` receiver selects a branch for the target platform before its contents are semantically processed; no separate new operator is needed. Common structural parsing identifies the branches, but unselected declarations and bodies undergo no name resolution, type or contract checking, dependency collection, or code generation. Their `include`/`define`/`predef` do not add dependencies or declarations to the selected variant. Selected contents pass through the same common L2 pipeline as outside `os`, including ordinary native and walker execution for supported bodies, without a private parser, interpreter, or fallback native route. The target platform is consistent across translation stages, not accidentally determined by the translator host. This is the required translation contract.

Platform headers and names occurring only in an unselected branch are not required for the selected variant. Its ordinary code may call a method declared only in the selected branch, without a counterpart declaration in the others. Translating every alternative into L1/C and then hiding the unselected ones with C `#ifdef` does not satisfy this rule; their dependencies, declarations, and bodies are not generated. Common structural parsing of the source does not imply semantic translation of an unselected branch.

This exclusion of branches is a translation obligation. It does not require storing the result of translation-time selection or preparation as a prerequisite for the walker: the walker executes the current graph under [§2.1](#interpretable-tree), not a mandatory translator record of the selected body.

`satisfies` remains the ordinary admission of selected contents, not a static comparison of alternative platform implementations or a mechanism for suppressing their translation. Statically known interfaces are checked during construction; prepared native L2 adds no blanket runtime `satisfies` check, while the interpreter uses that standard mechanism at reached calls. Explicit checks and required behavioral tests keep the common [§14 phases](#satisfies). The existing `os` contract requires neither a second admission engine nor approval of a new operator.

In an evaluated call through the C door, C functions and macros receive already evaluated L2 values, not substituted L2 expression text. L2 arguments are evaluated once in the ordinary lexical order and under the ordinary exit rules before being passed to the foreign call; macro expansion neither repeats nor cancels that evaluation. Thus, with `#define BYTES(x) sizeof(x)`, `c.BYTES(touch())` first executes `touch()` once and passes its value to the macro, although C does not evaluate the operand of the resulting `sizeof`. This also applies to a macro that uses its parameter several times or does not use it.

Literal `c.sizeof` has the role of a C operator, not a C-function call: after common preparation its operand follows C99 `sizeof` rules, not the prior evaluation of a foreign-call argument. Expanding an arbitrary macro into `sizeof` does not give it this role. The distinction is a semantic role after common parsing, without C-name registration or a second parser. For an ordinary non-variably-modified type, `c.sizeof(touch())` does not execute `touch()`; this does not override C99 rules for variably modified types.

The C door also has the opposite direction: a machine L2 function may be exported with a direct C-compatible entry. C code calls it with the function's explicit arguments, without an `Lmx` instance, root, Message or prepared graph; the state and memory it needs come through its ordinary explicit contract, not through a hidden shared unit, arena or singleton. The function remains the same L2: the existing generator translates it by the common structural parsing, expression resolution and checks, without a separate C-like language, a second parser or resolver, or a route private to List or libraries. Ordinary graph calls of L2/L3 keep their common mechanism; the export does not remove semantics from an arbitrary executable Structure and introduces no new user pointer types: the hidden address of the caller's place is a detail of the native implementation, with the language type `T` unchanged ([executors](#binding-executors)). Maintained sources stay L2/L3 and their L1/C is generated; a ported body replaces the old one without a permanent fallback. This is the required translation contract.

<a id="c-argument-types"></a>
### 20.1. Native types and additional C arguments

C argument types use the ordinary complete TYPE descriptions. A machine type keeps the selected target's C99 representation; a foreign `c.T` or generated native alias keeps its exact header declaration. Library annotations and callback declaration macros are resolved from that declaration. A non-C99 type names its concrete provider or conversion code in the [type registry](../core_catalog/types/README.en.md#type-registry); `real`, `decimal` and `bigint` retain their stated numeric profiles.

For C `...`, the adapter receives one ordinary Array argument, `[]lmx: varargs`: an Array of lmx-links to typed Structures. Its native specialization reads the elements in order and forms the finite C argument list with C default argument promotions. The Array remains one LMX actual; no new type or implicit group expansion is introduced. The [type guide](../core_catalog/types/README.en.md#c-varargs) links this conversion to the ordinary C-call emitter. Native `c.va_list` is separate `<stdarg.h>` state with its valid native activation and `va_start`/`va_copy`/`va_end` lifecycle; casting the Array does not create it.

<a id="lowlevel-expression"></a>
## 21. Machine expressions and ordinary operand methods

**Shared implementation requirement, 2026-11-27.** The target has one main LMX parser, which reads the square brackets as ordinary structure together with every expression and `{...}` region. Semantic analysis at compilation or interpretation resolves each square Structure from the graph, by its position and content, operation first ([bracket contract](BRACKET_SUBPARSER.en.md)). After parsing, every Expression consumer calls one shared implementation of semantic grouping. Duplicate parsers, independent binding algorithms and their tables are removed; independent scale adapters do not satisfy this requirement. Backend emission and actual preparation consume the common grouping result. [Architecture contract](EXPRESSION_ALGORITHM.md#single-parser-and-grouper).

**Numeric power clarification, 2026-11-27:** `sys\priority("**") = 131`, with derived RHS minimum `131`; the common grouper admits equal-level power on the right. This value is `max(110, 130) + 1`, strictly above multiplication and the prefix-sign argument threshold. `2 ** 3 ** 2` is `512`, `2 * 3 ** 2` is `18`, and `2 ** 3 * 4` is `32`; existing unary asymmetry and low assignment priority are retained. [Derivation and implementation status](EXPRESSION_ALGORITHM.md#power-priority).

LMX precedence is a superset of C precedence: all corresponding C operations have identical relative precedence and associativity.
LMX `:=` corresponds to C assignment `=`, and LMX `=` to C equality `==`. Additional operations extend the scale;
`**` retains Python-like right grouping and the asymmetric unary relationship:
`-2 ** 2` means `-(2 ** 2)`, `2 ** -2` means `2 ** (-2)`, and `2 ** 3 ** 2` means
`2 ** (3 ** 2)`. Assignment and compound assignment have the lowest priority and associate to
the right. The source graph retains the written chain; backend emission consumes the common
expression analysis rather than passing a textual replacement of `:=` to a C compiler.

Required values are obtained on demand. A consumer may require the result of a lower-priority
operation without changing that operation's grouping or truncating its RHS. In
`f(10 * v := 2 + 3)`, with a distinct first formal x and another input place v, the linked
assignment computes 5, writes the receiving call's v, and provides 5 to multiplication; f receives
one positional actual 50. An old value of v does not replace the result of this particular
assignment. In `f(1 + (v := 2) + 3)`, the explicit group instead writes v = 2 and supplies 6.
A standalone `f(v := 2 + 3, 6)` contains two actuals; it may continue positionally only when v
occupies that current first position. The embedded assignment itself never creates another actual.

One dynamic evaluation executes a required operation occurrence once. Later traversal of that
occurrence reuses its result, not a new read of a mutable destination. A new call, loop iteration,
condition check, or explicit `sys\eval` starts a new evaluation. Short-circuit `&&` and `||` do
not execute unused groups or assignments; there is no eager pass over all parentheses. Compound
assignment evaluates its destination once under the common write contract. While-condition
assignments use the enclosing callable's DATA places and run once per reached condition check.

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

<a id="raw-operand-context"></a>
The raw-occurrence role is a receiving contract, not a mode flag.

<a id="name-priority"></a>
### Name strings and priority queries

`sys\name(identificator)` consumes one written identifier, not its value. It uses the existing
canonical name and name table to return an ordinary variable-length Lmx char Array, without a
trailing NUL or a required per-call allocation. The identifier need not be declared. The result retains every byte of the token, including the enclosing backticks and both bytes of an internal pair. A token made of two backticks gives two bytes.
`sys\name(ptr)` gives the spelling “ptr”, not a pointee's name. It executes neither a method
nor a computed initializer, and does not stringify arbitrary expressions. The resulting string
remains one Array in a call.

`sys\priority(name)` consumes a character Array's content and returns the selected available
operand's ordinary int priority, without executing its body or operand arguments. Its descriptive
signature is `PrioritySignature :: ([]char: name; return: int)`. It uses the same visibility and
properties as expression analysis, rather than restricting lookup to fields of sys. Equal string
contents give equal lookup behavior even at different addresses. Bare and exact tokens have distinct keys, so the three-byte string `60 2B 60` queries a different name from `"+"`. Canonical identifier comparisons
remain pointer comparisons after this explicit name-resolution boundary. Unknown or ambiguous
operands produce ordinary resolution errors, never an invented priority. For `"+"`/`"-"` this
query describes addition/subtraction, for `"*"` multiplication; contextual unary roles do not
silently change that named query. `sys\priority(sys\name(foo))` performs both operations
without calling foo.

The machine profile retains grouping, arithmetic, comparisons, logic, bitwise operations,
`++/--`, indexing, and ordinary control flow. `=` compares and `:=` writes an already known place;
a colon form declares or calls under its role. Overflow and raw indexing follow the machine
contract, not L3 guarantees. `a[i][j]` addresses a rectangular multidimensional Array;
`a[i]\[j]` follows a reference to a separate Array, while `s\[N]field` selects a source name
occurrence. [Expressions, assignment and demand](LMX_semantics.en.md#assignment-inside-expression).

<a id="lowlevel-sync"></a>
## 22. synchronized

`synchronized: lock code` defines a structured exclusion region, not an open lock/unlock pair. Exiting releases the monitor. The mail monitor is one concrete reentrant use without `wait`/`notify`; pure L3 has no raw locks.

<!-- receiver-integration-2026-11-22 -->
<a id="functional-receiver-abi"></a>
## Functional receiver integration and typed-record transport

The [L3 receiver library](LMX_semantics.en.md#functional-receivers) uses the
existing records and Structure storage. Every Structure is directly an Array
of record references; no new list-object ABI or per-payload int box is added.
A generic record reference identifies the code followed by the existing value
or descriptor. Capture materializes a value only where lifetime requires it;
reference identity and the normal arena ownership rules are preserved.
Zero-payload uninit has no storage bytes to read, and void is not a null @.

Generated typed callables use ordinary owner/DATA/CODE and the precise input
and return ABI. The native translator may compile a prepared callable to a real
method; a factory's @ result does not require erasing each later direct native
call into an all-@ ABI. Native entries remain bound through explicit compilation.
Array<primitive> is not reinterpreted as Array<@>.

Both signature-construction forms share the existing ordered full-requirement
description. Variable names do not enter positional signature compatibility.
Preserve the named-signature relationship with `call`; accept both descriptions in all
other supported positions. The generic-call result/failure bridge must retain
ordinary admission and declared exits, and name reflection uses the existing
canonical table. Detailed provider interfaces are in the
[kernel requirements](patterns/LMX_Fn_Receivers/KERNEL_REQUIREMENTS.md).

<a id="unified-20261122"></a>
## Derived types and actual storage

Public TYPE values are ordinary TypeRefs to canonical immutable system descriptions.
The common normalizer preserves complete Array/pointer/callable/model requirements,
explicit dimensions, arbitrary finite pointer depth and zero-payload uninit:T.
Only the normalized LEFT determines type identity; length and reserve do not.
Interning and completed directed satisfies-pair checks remain common service metadata;
value-dependent bounds/size admission and concrete field maps retain their ordinary
scope. Same-context attach retains valid references and ownership; restoration interns
full descriptions and relocates them. An admitted Array<A> keeps actual A storage and
stride. Dense access prepares a value record only when ordinary consumption requires
one; dense elements gain no mandatory tags or second graph.
See [the unified type contract](CORE_SEQUENCES_REGEX.en.md#types) and the
[TypeRef migration](../../projects/kernel-runtime.md#type-layout).

<a id="array-expression-forms"></a>
### Array expression forms and evaluation

The [shared contract](ARRAY_EXPRESSIONS.en.md) applies in both interpreted and
native L2. Ordinary arithmetic, comparisons, shifts and updates are pointwise.
Array presence does not turn `a * b` into matrix multiplication; use `a [*] b`.
Explicit `[op …]` rules select an indexed profile. `:=` is pointwise assignment.
`.:` is slice assignment with broadcasting to the fixed destination shape:
RHS axes align on the right and their extents match the target or are 1.
`[]@` has raw address elements, `[]lmx` lmx links to Structures, and `[]char`
character elements; admission uses the actual element contract. A data lmx
link is grouped within its own Expression region under the common wrapper
rule; its fields do not become separate outer arguments. Whole-value contracts are retained.

<a id="operand-depth"></a>
### Depth in interpretation and native calls

The common depth transport accepts a signed integer and preserves absence. A custom method may interpret it as another setting and need no Map. Zero-as-maximum, nonnegative depth and the d<=Array-rank check belong to the selected standard Array traversal profile; they are not universal syntax or transport restrictions.

The [depth input](OPERATOR_DEPTH.en.md) belongs to infix left/depth/right,
prefix depth/right or suffix left/depth, according to the selected shape.
Absent remains distinct from explicit 0. Plain Map defaults to maximum depth;
explicit 0 means the same maximum. Positive N traverses N leading logical axes,
leaving cells of rank K-N in an Array of rank K; N>K is a diagnostic. Original
scalars may repeat, but a scalar reached inside an Array cannot supply another axis.
The selected base handler receives the cells without recursively re-entering
this automatic Map. Whole [op] with absent depth uses its whole-object contract.

An explicit .(expression) is obtained once on demand in the original context.
No .op abbreviation exists. RAW/PLACE/TYPE/DATA retain their consuming contracts;
depth does not become an element of right or change the graph's parent edges.
The complete result requirement is prepared without a trial callback invocation.
Shape/profile/fuse failures are diagnostics, without additional user throws.

Minimum [fuse](FUSION.en.md) is Scalar/Map with a fresh result. Subsequent := retains ordinary snapshots. [Bracket contract](BRACKET_SUBPARSER.en.md) describes how the main parser reads square structures and how semantic analysis at compilation or interpretation resolves them. Full specification: [TENSOR_EXPRESSIONS](TENSOR_EXPRESSIONS.md).
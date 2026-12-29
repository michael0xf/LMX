# L2 Specification

<a id="graph-records-and-execution"></a>
At L2 a program can work with machine addresses and call C. Data and code follow the [common LMX grammar](LMX_grammar.en.md). For example, `c.sqrt(9)` is stored as a Structure and passes the number `9` to a C function when called.

This document describes value storage and the translation of operations to C99. The [LMX semantics](LMX_semantics.en.md) define the general language rules; [sequences, patterns, and callable adapters](CORE_SEQUENCES_REGEX.en.md) have their own reference. The [kernel description](kernel-implementation.en.md) covers the executor's design.

<a id="scope"></a>
## 1. Scope

The translation chain is L3 with L2 insertions → generated L1 → C99. L1 is an intermediate representation. When interpreted, L2 and L3 use the same stored graph and the same checked wrappers for low-level operations. Native L3 retains those checks; native L2 accesses the low-level operations directly. The `c.*` doors are available in L2. [Level boundaries](LMX_semantics.en.md#scope).

<a id="native-l2-addresses"></a>
### Executing compiled L2

Modifier metadata does not multiply TypeRefs. For each modifier the arena stores only the addresses for which it is true; absence means false. `const` and `case` apply to direct children of their written group, not recursively to descendants. A direct `case` child with a type head is a branch, not a variable declaration; deeper declarations retain their normal role. The translator consumes these marks while preparing code. Native L2 neither reads them automatically nor checks names or tracks graph accesses at runtime.

The translator resolves names, applies modifiers and checks known requirements. Compiled L2 operates on addresses, offsets and ready values. Where the translator knows the Structure, it performs no runtime name lookup. A step by name through a place whose Structure becomes known only at runtime finds the field once, by comparing the addresses of the names, and then uses the address it found. It performs no modifier handling or automatic checks. For `const: a :int 5` the translator can substitute `5` directly in a computation. Reading `a` or its `const` modifier from the graph is unnecessary.

An explicit graph read or write in L2 becomes a memory access by address. Native L2 tracks neither reads nor writes. A newly compiled entry takes effect at `endturn` after explicit compilation. [Native L2](LMX_semantics.en.md#native-l2-addresses).

A program consists of the complete LMX graph and the binary code of its compiled methods. The binary includes the root method R0 and the interpreter. R0 holds a local pointer to its graph in both native and interpreted execution.

A call's working values belong to its frame, the state of that execution. Frames, registers, and temporary traversal maps do not form a second program graph. A new graph is created only when explicitly requested, for example by `copy` or `merge`. [Complete graph and binary](LMX_semantics.en.md#program-representation).

An operation retains its contract in both call form and expression-operand form. For example, an update obtains its destination place once; the chosen form determines whether it returns the old or new value. The interpreter and native code follow the same rule. Exact names are read by the common name mechanism: translation does not split their contents into operators again. [Operation forms and argument roles](OPERATION_FORMS.md).

<a id="lmx"></a>
## 2. The `Lmx` structure

Structures and Arrays share one `Lmx` header. Its three fields describe a particular value:

| L2 field | C type | Meaning |
| --- | --- | --- |
| `parent :@Lmx` | `Lmx *` | Address of the structural parent |
| `length :size_t` | `size_t` | Number of elements |
| `storage :@` | `void *` | Address of element storage |

A Structure or Array reference points to the start of this header. An Array receives its header when its declared place is filled under the common argument/default rules. Each record has a **TypeRef** addressing its complete type description immediately before the value. [`3](#value-record) describes the prefix.

The interpreter and translator in separate L3 Threads prepare process-wide tables for primitive, pointer and Array types. The descriptors used by finished graph records must be available before compilation. Each user Structure serves as its own type in its graph. For Structures, `satisfies` checks the contents required by the consumer. [Shared descriptions and local Structures](LMX_semantics.en.md#process-type-context).

The type description records the complete declared requirement: the TYPE in `name :TYPE value` or the head of a declaration group. It determines element representation and axis constraints. A computed head keeps its original expression until evaluated in its frame. Sizes known only from an initializer do not alter the declared requirement. `Lmx` has no separate rank, axis-size, capacity or native-implementation fields.

Storage depends on the value's type. A Structure holds addresses of typed arena values. `[]@` holds arbitrary pointers; a numeric `[]T` holds densely packed `T` values. Equal element width therefore does not make Structure and `[]@` interchangeable: conversion must satisfy the graph-address contract.

`parent` denotes the structural parent. Passing a reference retains that address. When a Structure `C` executes as code, its parent supplies the call's data ([§11](#call-receivers)). The source structure determines its fields and `length`; its written material remains accessible through storage and the records addressed there.

Array assignment copies elements by the [rule of lengths](ARRAY_STORAGE.en.md#array-lengths). The destination's header, parent, and type remain in place. An Array with every size specified (**fixed**) has an immutable length. An Array with unspecified sizes (**dynamic**) may change length, by assignment or by a separate operation, and retain spare capacity. When capacity equals length, the extra reserve entry may be absent; the Array remains dynamic. [Resizing and capacity](#array-capacity).

Native implementations are associated with Structures through the arena table “Structure address → native implementation description”. Compilation adds no service fields to an executable Structure or `catch`. A signature declared with `::` describes a call but has no body or native entry of its own. [Compilation contract](LMX_semantics.en.md#explicit-compilation).

### Pointers of TYPE `lmx`, links and address Arrays

The `lmx` type is a typed pointer to any LMX Structure (`@Point` points to a `Point` only, a single `@` is a void pointer); a **link** is the mention of a Structure by its name, the atom `Struct`. Copying the pointer retains its target without creating another header. In an argument list, the target of a link is processed within its own region under [the common Expression rules](EXPRESSION_ALGORITHM.md#expression-data-group).

`@ptr`, where `ptr :lmx @Struct`, takes the address of the variable’s place, like `@p` for any other pointer variable. `@Struct` addresses a directly named Structure itself. Postfix `@` dereferences; `@ptr@` returns the pointer stored there. Address taking binds more tightly than dereferencing, which binds more tightly than a path transition.

Elements of `[]lmx` are pointers to Structures; elements of `[]@` are pointers without a target type; elements of `[]int` are numbers. Dense elements have no individual `{type value}` prefix. Structure storage instead holds addresses of separate typed records' value parts. A name belongs to the **value address** stored in a graph slot. A named dense element uses its own element address in the same table.

This explains the distinction between writes. Named access changes the admitted value of the selected typed record. Writing through the raw `[]@` view of graph storage replaces the stored value address, so graph-name lookup reads the new target's name. Conversion from `lmx` to `[]@` is admitted; the reverse requires validation of the graph addresses. An Array pointer supports Array operations without another header, but indexing alone does not enable `lmx` expansion. [Storage contract](ARRAY_STORAGE.en.md#direct-storage).

<a id="interpretable-tree"></a>
### 2.1. Interpretable tree

The source graph retains declarations, modifiers, `import`, `copy` and `merge` calls, nested bodies and expressions remaining after constant folding. Working values belong to the namespace of the current call.

The graph builder uses the common grouper and knows every kernel operator. Across DATA and CODE it folds every subexpression whose operands are known and whose built-in operations give a defined result. A finished primitive occupies a `{type value}` record. Thus `x :int (2 + 2)` yields a leaf `x` holding `{int 4}`. Both `x := 2 + 2` and `f(2 + 2)` already contain `4`. The write to `x` and the call to `f` await execution. In `f() + (2 + 2)` the remaining addition uses the call result and `4`. Variables and user operators are handled at execution. [Primitives in the graph](LMX_semantics.en.md#primitive-graph-values).

An uninitialized scalar has only a TypeRef. An initializer that depends on a call remains available until execution. Its known argument subexpressions are folded in the same way.

An unresolved numeric atom retains its typed spelling, including any suffix, and its own name in the clean graph; it is not made into a ready `double` in advance. When a place's TYPE is known, the spelling fills its value directly at that TYPE's precision: `x :ldouble 0.1` obtains an `ldouble` value without an intermediate `double` or second rounding. A ready value keeps its actual TYPE and follows ordinary admission and explicit-conversion rules without being reparsed from its spelling. A built-in computation can give its ready result a canonical name, such as `4` for `2 + 2`. In `Numbers: 7 7`, `(i)name` selects duplicate names; `7` and `0x7` remain distinct names.

During a call, the selected Structure performs the CODE role, and its actual parent performs the DATA role ([§11](#call-receivers)). The translator or interpreter examines DATA for root declarations and their `context`, `required`, `const`, `immutable`, and `independent` modifiers. Variables declared through these modifiers are also root-level ones. A nested receiver is executed only when its consuming operation's contract requires it. [Processing DATA declarations](LMX_semantics.en.md#data-root-declaration-execution).

`import`, `copy`, and `merge` supply output fields to that same namespace (§13). Their arguments are processed as CODE even when the operations occur inside DATA. The source operation remains in the graph: an explicit path to it reads the written form rather than executing it again. New nodes created by copying belong to the explicitly requested result.

Ordinary explicit operations can modify the graph, replacing primitives, calls, control bodies, or complete executable Structures. Frame modifiers do not restrict writes to graph records. Type and protection checks follow the rules of the selected execution level. Assignment to a frame's local place changes that place; a graph write changes the selected graph record.

Graph mutation neither starts compilation nor updates native code automatically. The builder and explicitly invoked `sys.*` tools check the clean graph; the walker can execute admissible L3. Updating machine execution requires explicit compilation. `sys.toLmx(@S)` saves the current state of `S`. [Reading and writing source representation](LMX_semantics.en.md#source-codec).

**Text-format detail.** A blank physical line outside escaped lexical content closes the current block to the document root. It creates no graph field and does not replace a paired closing delimiter. Mix has its own root, so its `}` remains mandatory. The parser retains byte coordinates; the serializer puts blank lines only between complete blocks. The [grammar](LMX_grammar.en.md) covers comments and end-of-file behavior.

<a id="get-descriptor"></a>
### 2.2. descriptor: value fields and system type descriptions

`sys.descriptor(S)` with an ordinary Structure/Array value returns an ordinary Structure of S's three live primary field addresses. Without an argument it
selects the current launch's data (the parent of the executed Structure), including inside nested control bodies. Code is explicit.

```text
(
    parent :@@Lmx
    length :@size_t
    storage :@@
)
```

Machine types are Lmx**, size_t*, void**. `(d\length)@ := n` changes S.length;
`d\length := p` changes only the pointer in d. This is neither a copy, proxy, nor write-back.
Writing length itself allocates no storage; sys.resize coordinates dynamic resizing. The returned address does not authorize changing a fixed Array length.
Native, capacity, and rank/extents are absent from the result because they are not header fields. Obtaining descriptor
does not extend S's lifetime. The first field's address may equal S, but typed dereferencing does not
classify it as another standalone Lmx. Pointer depth is arbitrary and finite.

The more specific canonical system-TYPE contract accepts a TypeRef:

```lmx
description :@ sys.descriptor(type(obj))
```

Only a declaration operator introduces a variable: `x :int 1` creates the directly named field `x`; `int: a := 1, b := 2` creates a dense `[2]int` group whose fields are reached through `S\int\a` and `S\int\b`. A descriptor variable `T :lmx` permits `arg :T` and grouped `T:` declarations. An ordinary user Structure does not impose its own type on an unknown atom and does not declare variables by that fact alone. The namespace walk still visits declaration groups and modifiers; graph paths preserve the groups that are actually written. Repeated same-level declarations remain separate, and an ambiguous name requires `(i)name`.

`type(x)` returns the declared type from the frame record `{type value}` as an `lmx`. Static primitive, pointer and Array types use shared descriptors; a computed type retains its source expression and obtains a fresh description in the current frame’s local type descriptor. A user Structure is its own type. `type@(p)` follows the entire pointer chain and returns `nil` on a null link. Ordinary generic calls automatically supply the inferred descriptor to `T :lmx`; `arg :T` and `return: T` use that descriptor. `math\(choose(T))\sqrt(x)` computes a pointer to the first admitted direct branch marked by `case`. Structural requirements use `satisfies`; primitives compare their base types. `math\T` is a literal field step. `dispatch(methods, code, args)` selects and calls an implementation and returns its call result.

For a canonical system TYPE, `sys.descriptor(type(obj))` returns that same immutable description without an integer lookup, copy or per-instance allocation. A similar user Structure remains an ordinary Structure. The object overload returns the three live primary-field addresses. With no argument `sys.descriptor` selects current DATA.

The description exposes the complete declared TYPE requirement, its storage contract, rank, explicit axes and compatibility rules. It contains no initializer-specific shape or reserve. In `[][3]int`, length and a known positive product determine one missing extent when division is exact. In `[][]int`, several unknown extents remain unknown. A query does not invent zeroes or factors.

`sys.capacity(obj)` applies only to dynamic Arrays: it reads the optional
reserve association or, if absent, returns length. A dynamic Array with capacity
equal to length needs no extra entry and remains dynamic. Fixed Arrays have no
capacity and this query has no fixed-Array fallback.
A saved TypeRef survives reserve/resize unchanged. Given `savedType :lmx type(obj)`,
`type(savedType)` yields `lmx`. For a pointer variable `type(p)` reads its declared type.
Use `type@(p)` to follow the entire pointer chain.
[Canonical TYPE contract](ARRAY_STORAGE.en.md#type-descriptor).

<a id="header-receivers"></a>
### 2.3. Reading the header and service tables

Here `S` is a variable holding a pointer to a Structure or an Array value accepted by the query. For a named Structure `Tree`, write `parent(@Tree)`. parent(S), length(S), sys.storage(S) directly read parent, length, storage.

sys.native(S) returns the ordinary native descriptor from call tables, including signature variants, or 0 when absent. For dynamic Arrays only, sys.capacity(S) consults the optional reserve association and returns length when it is absent. Fixed Arrays have no capacity. The query allocates no descriptor or table row and does not select a new type. These queries construct no auxiliary descriptor.

Every zero-argument form selects current data; code requires an explicit argument. R0 has no artificial DATA for these queries. Resolved system queries retain their contracts in DATA as well.

A path such as `D\for` selects an actually stored field; path lookup does not execute its source or reclassify a receiver application as a declaration. Ordinary paths S\parent, S\length, and S\storage select written fields without pseudo-fields. `S\rank` and `S\shape` likewise gain no service meaning.

sys.changeParent(@Struct, @Parent) stores Parent into the parent header field of Struct and changes nothing else.
moveField moves the Structure into the element Parent[index], changes its parent and
empties the element of the former parent. [Norm](LMX_semantics.en.md#system-change-parent).

The selected Structure performs CODE and its actual parent performs DATA ([§11](#call-receivers));
a leading `\` selects the lexical scope and retains the context needed for that access.
sys.resize(S, n) changes the length of a dynamic Array or of a Structure and provides storage; an added
field of a Structure is an empty slot until it is written. For dynamic Arrays, sys.reserve(S, n) ensures
reserve without changing length. Storage is fixed only where the TYPE writes every extent: that length
cannot change, and reserve/capacity do not apply to it. All auxiliary operations belong to sys and reserve no global member names.

<a id="system-indexof"></a>
### 2.4. A field's index

`sys.indexof(field parent)` returns the physical index of the unique occurrence of `field` among
the immediate elements of Structure `parent`. An absent field or multiple occurrences of the same
reference produce an error under the ordinary failure rules.

`sys.indexof(field index parent)` selects occurrence `index` of that same reference, counted from zero,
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
`{TypeRef value}`. TypeRef points directly to the type. Primitives, pointers and
Arrays use the shared immutable description of the complete requirement.
A user Structure serves as its own type. Arena intervals establish ownership.
TypeRef contains no integer index or packed flags.

`value` may contain the value itself (for primitives), an LMX header with a pointer
to `storage`, or a pointer directly, depending on the `type` field of the
`{type value}` record and the specific way the arena is organized. For an Array, value contains the instance descriptor; a pointer-to-Array value
contains a pointer instead. The payload occupies exactly its described storage. Elements and slots
remain in the separate backing named by Lmx.storage. The logical record size is
`LMX_POINTER_SIZE + payload_size(type)`; it is neither a largest-value reservation
nor a C union. `uninit:T` contains only its TypeRef to the absence description:
zero payload bytes and no reserved future T cell ([§3.1](#uninit-record-control)).

`S: x :int 10` stores the named record `{int 10}` directly under S; there is no intermediate
`int` field. The ordinary address-to-name table identifies `x`, and the path is `S\x`
([semantics](LMX_semantics.en.md#primitive-declaration-is-the-element)).

For a genuine initialized record, p points to its first payload byte. The prefix
cell is at `byteAddress(p) - LMX_POINTER_SIZE`; loading that cell once yields the
address of the type. The following is explanatory C/ABI notation,
not an additional LMX type spelling:

```c
typedef const Lmx *TypeRef;
#define LMX_POINTER_SIZE (sizeof(TypeRef))
TypeRef type = *(TypeRef const *)
    ((unsigned char const *)p - LMX_POINTER_SIZE);
```

B = LMX_POINTER_SIZE is the platform-dependent width of the stored TypeRef pointer, expressed in bytes. The C projection defines it as sizeof(TypeRef). Subtract B, not a fixed four bytes or sizeof(size_t). size_t remains the type for object sizes and lengths; no pointer-width equality is required. The single prefix remains a direct pointer, without another field or integer type-ID lookup.

The prefix-cell address and the descriptor address loaded from it are different. A bare field expression is not guaranteed to be an address: `@(S\field)` explicitly addresses a ready graph place. Computed declaration paths, reference-variable cells and ordinary native locals keep their separate address contracts (§17).

The formula must not be applied to a native local or a dense Array<T> element: neither has its own graph-record prefix. An uninitialized record has no p naming a T payload; inspecting its TypeRef does not license reading nonexistent T bytes.

**Alignment.** Align the payload for both its actual type and TypeRef, so that
both the immediately preceding pointer and payload support ordinary typed aligned
accesses. Padding goes before the prefix, between records, never between TypeRef
and payload. On a target with eight-byte TypeRef, four-byte int and eight-byte
reference/double/size_t, an int record has 12 logical bytes (typically a 16-byte
step), and a reference/double record has 16. When a 24-byte Lmx header is stored
directly in `value`, the record has 32 logical bytes. An
uninit record has only eight logical bytes. Actual allocation steps obey the next
record's alignment; allocator padding is not payload or future initialized storage.

`type`, indexing, dereference, admission, copying, merge and collection obtain representation information from TypeRef. Dense storage remains untagged T; native locals use their call/place contract. Modifier marks are kept separately as address sets in the arena. Admission checks requirements without retagging a ready value; applying immutable protection requires its ordinary preflight, not relabeling a TypeRef. There is no separate executable-fn/sub storage category or embedded VoidArray.

Static primitive, pointer and Array descriptions are shared across the process. A computed type retains the original structural expression, including its lexical context; each evaluation creates a description in the frame’s local type descriptor. No `[n0]`/`[e0]` name substitution or automatic process-wide interning is applied to that result. Local descriptions are ordinary Structures checked by `satisfies`. A type description remains available while a live value, returned result or admitted native binding needs it. Static `[][]int` and `[](2)int` are equivalent; `[]int` values of different lengths share a static requirement; `[2][3]int` and `[3][2]int` have distinct declared shapes. Variable names, initializer rows, actual lengths and reserve do not add type requirements. Bootstrapped meta-descriptions may use ordinary graph cycles.

For a primitive/pointer T that permits uninitialized state, omitted initialization retains the language place's T
requirement while the graph record refers to `uninit:T`. Absence is
`nil`; it is distinct from truthiness and input `required` selection.
The [migration guide](../../projects/kernel-runtime.md#type-layout) identifies old int-code sources
and integration gates.

<a id="uninit-record-control"></a>
### 3.1. P01 resolved — a TypeRef without a value

**P01 resolved.** An uninitialized record has no value payload and reserves no
T cell. The former nested outer/inner record, preallocated T storage and stable value-cell retagging
requirements are superseded. The clean graph represents the program after constant folding,
including terminal primitives in their own `{type value}` encoding; for an uninitialized leaf that
value has size zero. All receivers, including `for`, `if`, `merge`, `copy` and `import`, remain as written.

Assignment in an execution frame changes the selected local place, including a permitted transparent
caller place. It does not modify the source graph. A write into the clean graph stores the value into a
`{type value}` record; into a record without a value it is impossible (the author's clarification of 2026-11-30).
For example:

| Operation or state | Graph fragment at `S\novalue` |
|---|---|
| Source declaration `novalue :int` inside S | `{TypeRef(uninit:int)}`: the type reference only, no value bytes |
| A call's local `novalue := 5` | Source stays `{TypeRef(uninit:int)}`; the frame holds the assigned value |
| Write into the clean graph `S\novalue := 5` | Impossible: there is no value place; the translator and the interpreter reject it |
| Write into the clean graph `S\i := 0` with `i :int -1` | The value is stored into the record `{TypeRef(int) 0}` |

Such a write would break the printing of the clean graph by `sys.toLmx`. Only the physical write
`S[n] := v` replaces the reference in `storage`; it does not check this.
Copying, `type`, serialization and collection use the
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
reserve; fixed Arrays allocate their specified storage at materialization, have no capacity
and keep their length. Element assignment replaces neither descriptor nor storage pointer. Strings remain exact-length char Arrays without trailing NUL; NUL belongs to the C door.

<a id="arena"></a>
## 6. Arena

Each Message owns one logical arena, which may contain multiple chunks. Within a common canonical type context, `lmx_arena_attach` transfers donor chunks without moving record addresses or TypeRefs. It retains the metadata ownership needed by those references after the donor is released and transfers any optional capacity association. There is no type registration by address ranges.

A different context or process must intern full descriptions and relocate type references as part of restoration, not retain stale numerical addresses.

One arena is not accessed concurrently by several threads. `mark/revert` rolls back failed copy/merge construction; simple mode retains stable addresses without GC.

Independent immutable branches follow the [ordinary ownership contract](LMX_semantics.en.md#eternal). Type metadata must outlive every dependent record, retained token and native binding.

<a id="array-capacity"></a>
### 6.1. Array declaration, fixed/dynamic storage and assignment

An Array instance appears under the ordinary rules for filling its declared place. A supplied actual replaces the declaration’s own default; an unused default is not executed. A computed type is evaluated in the current frame before storage for that type is materialized. With no actual, available lexical/contextual source or permitted initializer, required filling fails under the common argument rules; writing an Array type alone does not invent a value. An explicit empty Array is a value. A materialized Array has its own `Lmx(parent/length/storage)` in `value`, not an `uninit:Array` payload. Creating a typed pointer description alone does not create its target Array. Static primitive, pointer and Array descriptions are shared across the process. A computed type retains the original structural expression, including its lexical context; each evaluation creates a description in the frame’s local type descriptor. No `[n0]`/`[e0]` name substitution or automatic process-wide interning is applied to that result. Local descriptions are ordinary Structures checked by `satisfies`. A type description remains available while a live value, returned result or admitted native binding needs it.

If all axis lengths are specified, materialization allocates fixed storage
for their product, including a zero product. This fixed Array has no capacity and
its length cannot change. If any axis length is unspecified, the Array is dynamic;
reserve is proportional to the explicitly specified axes without a prescribed
unknown-axis factor. Only dynamic Arrays have `sys.capacity`/`sys.reserve` and
admitted resize. A dynamic instance may omit its extra reserve entry when capacity
equals length, but it remains dynamic. Fixed Arrays do not obtain synthetic capacity
from length. Rank/axis constraints belong to shared TYPE; reserve and access/lifetime
context belong to the instance and do not create a reserve-specific TYPE.

`A := B` copies elements into A's storage. L3 and interpreted L2 check the [rule of lengths](ARRAY_STORAGE.en.md#array-lengths) and element admission first; compiled L2 checks the length too, and the check has to be cheap. The necessary right-side values are retained before the first write. The destination's header, parent, and TypeRef remain in place. Passing the Array itself by reference uses a pointer. Only primitives lie in a record by value.

A pointer supports its target's admitted operations. Assignment obtains the right side once, then uses its actual type to determine the action. A pointer value assigns the pointer; a number is treated as an address. Bare `@` admits every numeric address. In L3 and interpreted L2 a typed pointer checks the target through conversions and `satisfies`; native L2 stores the address as it is. The target TypeRef is stored before its value at a stable address.

Zero passes the same address admission and resets the pointer. Failure does not become an attempt to store the number in the target value. If the right side is an Array value, its elements are copied into the target Array's existing storage. A pointer on the right is not dereferenced to find another interpretation.

The full receiving requirement remains at every pointer depth. An uninitialized or null target supplies no write-through place. A variable of type `lmx` is such a pointer too: `@ptr` addresses the variable’s place under the common address-taking rule. [Pointer assignment](LMX_semantics.en.md#pointer-assignment).

See [declaration](ARRAY_STORAGE.en.md#array-declaration),
[fixed/dynamic](ARRAY_STORAGE.en.md#fixed-and-dynamic),
[TYPE materialization](ARRAY_STORAGE.en.md#type-materialization) and
[element assignment](ARRAY_STORAGE.en.md#mutation).

Equal ready static requirements share one TypeRef: `[][]int` equals `[](2)int`,
while `[2][3]int` differs from `[3][2]int`. Initializer rows validate rectangularity
and flatten in order; they do not specialize TYPE or persist hidden shape. TYPE
plus length can determine one unknown extent by exact division by a positive
known product. Multiple unknown extents remain unknown. Flat access remains
available; only an operation needing missing dimensions diagnoses them.

Type admission is directed and does not retag an actual value. It is separate
from copying elements into an existing Array, which additionally checks its
prepared destination shape and keeps its destination TYPE. `[2][3]int` satisfies flat `[]int`. A flat `[]int` of length 6 goes into `[2][3]int`, and one of length 5 or 7 does not. Compilation emits a `warning`, and the program is accepted. [Rule of lengths](ARRAY_STORAGE.en.md#array-lengths). Pointer passing preserves the original object. Neither admission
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
representation adds per-element TYPE prefixes to dense storage.

<a id="message"></a>
## 7. Message record

The closed `LmxMsg` record has exactly `running`, `success`, `handoff_ready`, and `graph`. Its local identity is the record address. Mail, scheduling, and Thread parent are not its fields. `running = 0` during a turn requests stopping; only user code sets `success = 1`, which suffices to stop a Thread at the turn boundary; the system never resets it to zero and sets it only for a plain letter, at its delivery. `handoff_ready` permits storage handoff. `graph` refers to the language root.

<a id="thread"></a>
## 8. L3 Thread

Not every Message runs. A running Thread is allocated from the outset as `LmxThread`, whose first fields are those of `LmxMsg`, in the same order. The Thread address equals the address of this prefix; tail access requires exact Thread classification. A standalone `LmxMsg` cannot become a Thread in place.

Direct children live in the sole child collection held by `Thread.children`, using the common
variable-sized Array storage mechanism. This is Thread state, not a `message.graph` field. `Thread.parent` belongs to the Message hierarchy and does not modify `Lmx.parent`. Competing workers may not execute one Thread identity.

<a id="root-close"></a>
### 8.1. R0 and shutdown

The top stub parent starts an actor that runs the launched text. The text is no actor: it is a
Message to the interpreter, and its root, R0, executes once as CODE from the beginning; the same
holds when the text is translated. Its executable entry is an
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
call after startup. The stub starts the actor that
runs the text as any other actor and sends it the first Message with the parameters of the launch as an LMX
graph; a program that has something to report answers with a final Message
([launch and exit](kernel-implementation.en.md#launch-and-exit)). The stub does not invoke R0 with user actuals.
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
receiver form `C: args`; a bare atom is a link, not an implicit call.
Same-named Structures remain distinct and require explicit occurrence selection,
for example `owner\(1)method()`. Actual types or alternative readings do not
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
not clone or reparent the method. A leading `\` retains its actual lexical source.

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
unused arguments are not executed to decide a target. Every invocation has its own formals and its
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
just terminal leaves of the source graph. Thus `x :int f()` contributes one
int input although its declaration is a nonterminal Structure; f is not run.
An ordinary nested Structure definition contributes no input. `return` is the
result, not another formal. Names and initializer values are ignored for
signature identity; complete pointer/Array requirements and computed-type DATA
positions remain present.

```lmx
SumSignature :: (int: a b; return: int)
SameSignature :: (int: first := 7, second := defaultValue(); return: int)
f :: (int -> (int int))
```

The first two have the same ordered int/int→int requirement without executing
defaultValue. The `->` constructor reads input types first and the result type
last: its left TYPE is followed by one right TYPE or by the types in one right
group. Thus `int -> (int int)` describes two int inputs and an int result.
`::` retains assignment priority and `->` addition priority. The grouped right
is one operator argument; neighboring ungrouped types are not extra right inputs.

A call through a signature is by position: the signature gives the input types in
order and the result type, its names take no part (as in C), and a named actual there is
refused. Neither names nor defaults reorder the type positions. Defaults, requiredness, `context` policy
and body belong to the selected implementation. An ordinary structural model
matches only used fields, by name. This is one `satisfies` engine, not target
overload selection or an evaluator for DATA. [Signature contract](LMX_semantics.en.md#fn-signature).

<a id="declaration-selection"></a>
### Target resolution and the prepared actual sequence

The visible name/path selects a concrete target; same-named Structure
occurrences require an explicit index. The target's DATA variable places and
order are known before filling them. Two same-named declarations at one level remain separate places; a bare name is ambiguous when both are in the considered set, and explicit `(i)` selects one. Reexecuting one source
declaration in a loop or another call is distinct from duplicate declaration.

There is one common argument sequence, not W/E candidates. The contents
of a link are grouped within their own region, and an operator consumes its sides
at the current position. A produced `lmx` is processed after demand obtains it; the grouper must not
execute unused actuals to precompute its final shape. Named/positional filling
uses the prepared DATA positions and preserves source-order effects. Required
admission and existing implicit binding act on that selected target; they do
not search for another declaration. [Current rule](LMX_semantics.en.md#declaration-selection).

<a id="binding-places"></a>
<a id="dynamic-binding"></a>
<a id="context-binding"></a>
### Receiving `context` and ordinary logical places

The receiver opts into contextual binding: **a visible `context` declaration permits fields of the caller namespace to override same-named lexical sources. The caller needs no modifier for reading or own-place filling; a direct contextual write to its selected place additionally requires source `context` and the ordinary lexical write rules.** Unmarked receiving names are lexical; an ordinary omitted input is not auto-filled merely because the caller has the same name. This is the existing common resolver and the ordinary declaration/place model. [Full contract](LMX_semantics.en.md#context-binding).

The `context` modifier requires a typed declaration. In `context: x :int` the type is explicit. In `context: x :T` it comes from the previously declared `T :lmx`. In `context: type(sample): x` it is the declared type of `sample`. Finding a same-named source never defines the type of `x`. Without the modifier, `x :T` and `type(sample): x` retain ordinary lexical visibility.

In the actual parent's DATA, `x` occupies an input position. In CODE it declares a local place. Signature matching, reflection and `partial` preserve the input position and its type requirement. [Types and binding](LMX_semantics.en.md#context-binding).

Supplying a typed place follows ordinary admission rules. The translator rejects known incompatibility. The L2/L3 interpreter and native L3 check the operands of the operation they reach, within the [limit of automatic checks](LMX_semantics.en.md#automatic-check-limit). Compiled L2 uses addresses and performs no automatic checks. An explicit call to `satisfies` remains an ordinary program operation.

<a id="binding-autofill"></a>
**Own input or local.** An explicit actual takes precedence. An omitted input takes its current value or description from the active lexical instance of that declaration into a separate place. A source declaration without an initializer also permits this. Next come own data or an initializer, permitted `context` filling from a different namespace and ordinary uninitialized state. A deferred initializer counts as a source before execution.

An explicit argument and a default take precedence over a same-named caller local. Writes to an own place remain its own. The separate `required` condition checks explicit supply in this call; a retained value does not replace it.

<a id="required-explicit-actual"></a>
### Explicit supply for a required input

`required` demands an explicit argument **on every call**. A default, a previously filled DATA place, or lexical or contextual binding cannot replace that supply. The condition checks whether the argument was supplied, rather than whether a value is ready.

In DATA, the check happens before entry to CODE. When execution reaches `required: x` inside CODE, it checks explicit supply of that same input in the current call. An own CODE local is not a call input, so its initializer cannot satisfy `required`.

Unmarked inputs keep their ordinary optional, default, and binding rules. Type admission detects invalid consumption of `uninit:T`. An uninitialized source-graph record and a filled place in an active frame are distinct. [Full contract](LMX_semantics.en.md#required-receiver).

<a id="binding-caller-place"></a>
**External place.** A `context` declaration in a more distant lexical ancestor can be external to the current call's own DATA/CODE. Its reached use may bind to the immediate caller's place; then an admitted direct contextual write acts on that cell, and `@x` addresses that cell. The direct write requires `context` on the source declaration as well as ordinary lexical write rules. A declaration reached in the current CODE creates a local place even when its type is computed. The target's admission and const/immutable contracts remain in force; address-taking extends no lifetime.

<a id="binding-fallback"></a>
**Retained value.** A context-enabled external name without a selected immediate caller place follows the available caller chain, then lexical lookup. Lexical lookup preserves the existing place of an applicable active outer DATA owner ([DATA frames](#retained-data-frame)). Only source fallback without such an active owner produces an own working value rather than an alias. For reference values the reference is retained, not a deep copy of the referent. Unmarked receiving names do not search the caller chain.

<a id="binding-chain"></a>
**A → B → C.** A supplies ordinary available fields. C's receiving declaration controls whether it searches the chain. B need not declare a name just to forward it. If B does not consume it, C's retained fallback value does not write into A; if B holds an own copy, C may address that copy; if B already addresses A, C may address the same place. Each consumer needs its own applicable `context` declaration. No separate source export marks for reading or transitive descendant-requirement closure are introduced; a direct contextual write still requires `context` on its selected source declaration.

**Write permission.** Receiving `context` permits lookup through callers. A direct contextual write additionally requires the selected source place to be declared `context`. Normal type admission, `const`/`immutable`, initialization, and lifetime conditions also apply. If the write is forbidden, the operation fails.

Writes to own formals or locals remain their own. Explicit paths and explicitly passed references use ordinary write rules without requiring source `context`. Lookup retains the selected place; it does not create a fallback copy to bypass a restriction.

`S\x := v` changes a clean-graph field's value while preserving its declared type. Assignment to a frame variable changes only its working place. A physical write `S[n] := v` follows the Array rules of the selected execution mode. The translator checks type admission through `satisfies` once, when the code is compiled; the interpreter checks it on reaching the operation ([limit of automatic checks](LMX_semantics.en.md#automatic-check-limit)).

<a id="private-binding"></a>
<a id="private-examples"></a>
**Removed receiver.** The former `private` receiver is removed; these anchors remain only for old links. The current default is lexical receiving, with explicit `context` opt-in. Do not replace the old modifier mechanically with `context`. Removing its wrapper also changes source-graph paths; new `context` wrapper records retain their ordinary written paths such as `S\context\x`.

Source lookup does not merge namespaces or modify the lexical graph. Explicit paths retain their targets, and actual parent links are unchanged. Interpreter and native use the same declaration, source and place rules; native bridge locals do not become an extra language caller.

<a id="retained-data-frame"></a>
### Shared declarations and invocation-owned inputs

The actual `parent(C)`, including `0`, determines the DATA declarations and argument order. Each invocation owns its formals, CODE locals, control and result, including recursion and calls through references. An explicit actual fills the new formal. For an omitted input the active lexical instance of the same declaration supplies its current value or description, even if the source declaration had no initializer. Otherwise apply the declaration's own data or default, permitted contextual filling and normal uninitialized-state rules. A free lexical name with no declaration in the callee's DATA or CODE denotes its active outer owner's place. A write there is visible immediately. Ordinary frame writes leave the graph unchanged.

With a shared declaration `x :int 1`, let `run` set `x := 5`. A direct sibling `set()` gets its own initial 5 and `set(7)` gets 7. Writing `x := 10` in either call leaves 5 in `run`. In `nested\change` with no own `x` the same write changes the place in `run` to 10. The graph retains 1 throughout. Only explicit supply in the current invocation counts for `required`.

Active outer lexical DATA owners are retained at arbitrary depth and across descendant branches. Own declarations still shadow farther owners; inactive intermediate DATA is not initialized. A saved CODE reference does not keep an ended frame alive, and an independent later call does not reuse an ended activation. A free name in nested CODE can resolve to an already reached local place in an active lexical frame, including a CODE declaration. This lexical access requires no `context`; a same-named own declaration in the callee retains its own place. Explicit values/references/addresses and passed RAW/body source contexts keep their established contracts. See the [full DATA-frame rule](LMX_semantics.en.md#retained-data-frame) and [paired witness](examples/data_frames/README.md#own-and-retained-outer).

<a id="call-frame-20261115"></a>
### Call frame

Each invocation has its own DATA places ([frame rule](#retained-data-frame)). The target's `parent` determines its data, including in a call through a pointer; the pointer variable's scope does not change that parent.

In two-argument `call`, `args` contains explicitly supplied material. The target's parent describes its inputs and result. On entry, the executor binds the arguments and transfers control to CODE, whose reached instructions then execute in written order.

An explicit value replaces its default source in the working namespace. A ready terminal declaration supplies its stored value. A declaration value whose every operand is known to the graph builder and whose every operator is built in is computed by the builder at the build stage, and the declaration supplies that final value; a computed initializer with a variable, a call or a custom operator remains a description until a read demands it (the author, 12 December 2026; [the note, section 2a](../../design/stage-3-translator/TYPE-TEMPLATE-STRUCTURE.md#type-template-general-and-concrete)). An unused default is not evaluated.

An explicit path in the source graph reads the written form. For example, `field :int f()` retains the initializer at `D\field`; reading it does not execute `f()`. In contrast, consuming local `fptr` from `fptr :@ getFuncPtr()` obtains its initializer's value. A subsequent `fptr("hello world")` invokes that target. Merely mentioning the reference does not invoke it.

<a id="declaration-arguments"></a>
### Declarations supplied as arguments

A declaration supplied in a CODE argument context is read as DATA. The received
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
must be named. Through a signature interface there are no names, actuals go by position alone;
the declaration's internal name is neither rewritten nor used as an actual label. The ordinary
common sequence processing remains; passing this DATA form executes no initializer.

For example, with receiving inputs `iteration` and `body`,
`iterate(item :int numbers\next(); (item *= 2))` supplies the declaration to `iteration` and the
body Structure to `body`. If the receiving data instead has an input named `b`,
that coincidence does not select it. For example, with reference inputs `a`, then `b`,
`g(b :int producer(); ())` supplies the declaration to `a` and the empty Structure to `b`.
`g(b := a :int producer())` explicitly supplies the declaration to `b`, retaining its internal
name `a`. Neither transfer runs `next()` or `producer()`.

Executing the accepted declaration form extends the root namespace of the receiving execution. The first reached execution establishes its typed place; later executions update that same place as execution of that one original declaration and reevaluate its RHS. Distinct same-level declarations with the same name remain separate places; when the considered set contains more than one, bare-name access is ambiguous and explicit `(i)` is required. See [the current repetition rule](LMX_semantics.en.md#same-level-repetition).

The binding holding the accepted form is not replaced by the value it produced. In the iteration example, `body()` reads and writes the established `item` directly; entering the body or reading `item` does not call `numbers\next()` again.

The body retains its physical parent in the original argument Structure, not the library method's parent. The namespace relationship neither reparents the supplied forms nor copies their fields into the source code.

Truly nested scopes keep ordinary shadowing, and a new independent receiving call has its own context. There is no frame publication, copy-out, or implicit lifetime extension.

The associated body's other source-context places remain live. In an accumulating `demo`,
`total += item` writes the existing `demo` place `total` and reads the receiving execution's
established `item`. This uses the existing associated-body context, not a fresh fallback copy
of total or a new closure representation.

Ordinary `Producer()` or `Producer: argument` remains a CODE call when Producer is not a
place-declaration receiver. Receiving an ordinary reference to a Structure does not publish all
its fields into the root namespace. Each invocation has its own CODE locals, control state and result.
Nested calls keep own formals and access outer places by the [ordinary frame rule](LMX_semantics.en.md#retained-data-frame).

A name is sought backward, and through the level above in any direction: on its own level only among what is written above it, through the level above among what is written above and below. This holds for all lexical names, including Structures, callables, variables, and `const`.

A method's body is consumed after its owner's DATA has been completed. It may therefore use a sibling declared later in that DATA, including a later subgroup's method. This does not make a later declaration available to an earlier direct DATA reference atom of the same level or expose a future CODE local before its declaration is reached.

Visibility is checked at the reached use, not by executing a method while its DATA declaration is being built. [Full rule](LMX_semantics.en.md#declaration-visibility).

A direct path such as `S\(i)field` from an available `S` can link to a later field during clean-graph construction. In CODE a declaration introduces a local name when reached. A branch-local name stays within its branch.

<a id="shadowing-levels"></a>
A variable declaration in a genuinely nested scope creates its own place and
shadows an outer name. Distinct same-level declarations with the same name remain separate places; when the considered set contains more than one, bare-name access is ambiguous and explicit `(i)` is required. See [the current repetition rule](LMX_semantics.en.md#same-level-repetition). Reaching one original declaration again in a loop or a
later call follows that declaration's ordinary initialization/update contract;
it is not a second source declaration. On leaving the inner scope the outer
place and its binding policy remain. A future local declaration does not mask
an earlier outer-name use. Same-named ordinary Structure definitions may coexist
and repeated same-level declarations remain separate; a bare-name use is ambiguous when several occurrences match, and explicit `(i)` selects one.
Explicit graph paths retain their visibility/access and do not execute a selected
initializer merely by reading its record.

<a id="inline-declaration-control"></a>
In the [control example](LMX_semantics.en.md#inline-declaration-control), the new local `missing` has no actual, initializer, or available lexical/contextual source. `seen :int missing` rejects the distinct `uninit:int` type; initializer 9 permits consumption while outer x stays 5. This is a negative control for absent sources. An empty source-graph record does not itself cancel binding to an initialized active lexical DATA place; the [frame-value example](examples/dynamic_binding/008_frame_value_binding.lm3) provides the positive omitted-actual control.

<a id="binding-executors"></a>
### Native code, the interpreter and the bridge

Pass an own input by value where this preserves required addressability. For a free lexical name carry access to its outer owner’s place. Writes there take effect immediately. Copying changes back on return would violate this rule. Physical reuse of storage must preserve observable values, addresses, lifetimes and per-call explicit supply.

Native code calls another native method directly when its implementation, types, and binding are known. For a newly created unshared own place, autofill may use the same `T` parameter as an explicit actual. A transparent caller place uses the hidden address of the caller's cell; fallback binding with an own value provides a separate place.

One C algorithm may serve these variants through adapters. An adapter retains write ownership and `@` behavior: an own copy and a caller place must remain distinguishable. Identical explicit actuals therefore need not imply identical transport of hidden inputs.

The native entry description records the actual place contract. One body may have several actual signatures and hidden-input modes, represented by the common ABI and place descriptors. The logical type remains `T`. The LMX context comes from the program call site, not service locals in C functions, bridges, or the `call` dispatcher.

An ordinary native local has no arena header `[type][value]` ([§3](#value-record)): its type cannot be read
from a TypeRef prefix before its address. The type, the access mode, the initialization state and the applicable restrictions of the place follow
the common place representation and the call contract. The three call directions -- native to native, interpreter to native and interpreter to interpreter -- give one observable behaviour: `x` has one logical type `T`, and a permitted
write changes the same logical place. For a run-time target unknown at translation the existing
mechanism of access to the permitted local contexts is kept; the raw C stack is not explored as a dictionary of LMX names,
and there is no static transitive closure of requirements.

Load-dirty, flush, publication of local frames and copy-back on exits are not brought back. A read through an
alias is not turned into a snapshot without proof that the observable behaviour under nested calls is kept.
Explicit compilation, the choice of a Thread's mode at `endturn` and the endturn boundary are kept; the absence of a native entry does not start hidden compilation; there are no permanent caches of all environments and no automatic
graph invalidation. `restrict` is not applied merely because a pointer is passed hidden or because of contextual binding: such a C contract needs
a separate proof that no forbidden overlaps exist.

A transparent link does not extend lifetime; the address of a temporary C local does not become a portable structural reference,
and the rules of Message and arenas do not change. At `yield` the selected binding is not rebound to a same-named local of the new
caller: resumption uses the state of the saved activation and the ordinary lifetime restrictions.
[Norm](LMX_semantics.en.md#binding-executors).

<a id="catch-common-model"></a>
### `catch` in the common model

`catch` combines shared DATA declarations with one or more named child CODE handlers. The container is their actual parent and describes inputs and the result through `return`. Each handler supports an ordinary call, a reference call, and `call`, with ordinary compilation, frames, and admission.

When `throw` is delivered, its name selects a handler in the original enclosing scope. Ordinary traversal skips the handler bodies; after error handling, execution continues after the entire `catch`. Control exits, `throws`, and cleanup retain their delivery rules.

An explicit handler call returns to its own call site. Grouping handlers preserves ordinary lexical access to already reached places in the active outer frame; it creates no separate hidden environment. [Full contract](LMX_semantics.en.md#catch-common-model).

<a id="native-structures"></a>
<a id="direct-access-cache"></a>
<a id="explicit-compilation"></a>
### 11.1. Explicit compilation and direct native calls

`sys.compile([@S])` passes one entrypoint address to the receiver's single Array formal and prepares machine execution for the selected graph. If sources are supplied, it first builds a clean graph; an existing graph is used as it is. Checking and L1/C generation are followed by required build tests, then, on success, machine compilation and registration in the call tables.

Construction and checking execute neither application code, initializers, nor tests. Testing is a separate phase interpreted on the graph being accepted, using ordinary call dispatch. It executes checks reached under the build and receiver contracts. It does not launch S's application entry.

A failed compilation, including a failed test, installs no new native entry. Completed effects remain. A test needing isolation explicitly copies its data; there is no hidden candidate copy or graph rollback. [Acceptance boundary](kernel-implementation.en.md#acceptance-boundary).

`sys.translate` supplies L1 and translation errors without installing machine code. The build chain uses the common builder; the [backend section](kernel-implementation.en.md#runtime-backend) covers compilation during execution.

Known native code calls the known variant directly in C with actual and hidden arguments.
That call needs no graph packaging, call-table lookup, or universal trampoline.
Dynamic selection uses call tables. One code may have multiple actual signatures,
including those caused by different modes of hidden inputs ([executors](#binding-executors)).
Explicit paths, those from `\` included, and the necessary passing of their references remain.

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
### 11.2. sys.endturn

sys.endturn() ends the current turn through the common exit mechanism. Registered finally cleanups of exited scopes run in reverse order; ordinary catch does not intercept this system exit. It neither returns to its call site nor retains a stack continuation.

Ordinary turn-boundary processing follows cleanup. The receiver itself changes neither running nor success and does not complete the Message; a subsequent turn starts at its ordinary entry.

The turn of R0 follows the same rule. A program that ends by `sys.endturn()` in R0 answers 0, unless the program has set a failure or an unhandled failure is under way: then that decides. A call reached where no turn runs ends the program by name; it never goes on.

Before the `endturn` boundary, edit-application timing may differ between the interpreter Thread and native code. After successful explicit compilation and endturn the next entry uses the prepared update.

Endturn alone detects no changes, compiles nothing, and publishes no locals; it is not flush. Old machine code is not released while its frames and finally cleanups are still executing. [Norm](LMX_semantics.en.md#endturn-receiver).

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
The contents of a computed `lmx` are grouped within their own region; there is no
single-source W/E alternative or target search. Needed source computations run
once in demand order. P0 preserves the written receiver and does not execute it.

Import exposes eligible root constant declarations by reference and retains
their original owners. Ordinary Structure definitions and constant signature
names are eligible; mutable variables are not. An import nested in another
consumer supplies only that consumer. Copy and merge do not inherit import's
const filter. The pure graph retains all repeated Structures and literals. For same-named fields, `struct\(index)field` accepts any expression returning `size_t`. Distinct same-level declarations with the same name remain separate places; when the considered set contains more than one, bare-name access is ambiguous and explicit `(i)` is required. See [the current repetition rule](LMX_semantics.en.md#same-level-repetition).

Copy transfers **the addresses held in source storage slots** to destination
slots. It neither copies the addresses of the slots nor clones their typed
records, referents or lexical ancestors. Shared targets and cycles therefore
retain their identities and parents. A copied method still uses its original
parent/DATA. Destination slots are distinct: replacing one via an admitted
`[]@` view does not replace the source slot, although a write through either
alias to a shared record is visible through both. A name belongs to the
value address. The explicit `sys.changeParent` operation changes parent;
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
change explicit link-value copying, which shares the existing target.

Within one merge, the first source fixes model order. Later compatible matching
fields replace the admitted values of those model places, retaining their
types; new fields append. This overlay belongs to the merge operation. The enclosing graph may contain repeated fields. The receiving namespace
is not an implicit model/source. The output field stream and any explicit
collector keep the ordinary receiving contracts; a result of type `lmx`
continues common processing after it is obtained.

All addresses retain their ordinary lifetime/ownership obligations. Copy does
not extend an arena lifetime, compile a body or register a native variant.
Same-process attach transfers chunk ownership without moving addresses;
cross-process restoration relocates recorded links. Explicit `independent`
arena preparation retains its separate relocation contract and is not this
shallow field-copy operation. [Full composition rules](LMX_semantics.en.md#composition).

<a id="satisfies"></a>
## 14. satisfies

`satisfies` checks used fields at every nesting level explicitly accessed by Consumer and primitive compatibility under the actor's conversion table. A child actor inherits that table. A specified `test` executes after interface checking and supplies the analytical part of typing. The `satisfies` result, including executed `test` checks, is cached; results established during compilation are already in the cache. Native L2 does not call `satisfies` automatically after compilation, only explicitly from user code. The interpreter and native L3 check reached operations within the [limit of automatic checks](LMX_semantics.en.md#automatic-check-limit).

An established correspondence maps required model fields to the candidate's actual physical fields,
including differing field order. It belongs to the reception or traversal that obtained it and is
retained for those reads, address-taking operations and explicit graph writes. The next traversal
builds its information from the graph. The arena has no persistent store of these concrete field/namespace maps
and no separate map for `call` or DATA; call-local places are not published. The map does not copy the candidate
or waive another Consumer's checks.

The common kernel separately maintains the required table of completed directed TYPE-pair checks. Stable full
requirements reuse their result under the applicable type/conversion context, including between calls. This table
does not replace a current reception's field map or the checks that an operation makes of its own operands.

Admission follows the same stages as [L3 §7](LMX_semantics.en.md#admission):

- When compiling a call, the translator checks its statically known interfaces without executing candidate bodies,
  computed initializers or `test`.
- Supplying a typed place follows ordinary admission rules. The translator rejects known incompatibility. The L2/L3 interpreter and native L3 check the operands of the operation they reach, within the [limit of automatic checks](LMX_semantics.en.md#automatic-check-limit). Compiled L2 uses addresses and performs no automatic checks. An explicit call to `satisfies` remains an ordinary program operation.
- The interpreter uses the standard `satisfies` automatically at reached calls, checking used fields at every nesting level explicitly accessed by Consumer. Contextual reception uses this same admission
  contract rather than a permanent certificate for all future calls.
- After clean-graph construction and L1/C generation, required build tests run in interpretation mode on the graph being accepted through ordinary build/receiver contracts, before machine compilation. Required runtime tests run at their reached admission sites. Test, candidate and helper calls made inside that interpreted run follow ordinary dispatch; the run stays in the interpreted mode of its Thread. Merely storing a `test` form
  in nested DATA does not execute it or add a discovery pass.

Target resolution does not run defaults, converters or tests speculatively
to try alternative argument interpretations. Receiving a selected actual still applies the required conversion at actual
consumption: the built-in conversion of `u16(256)` into `u8` keeps the low bits and gives 0. A primitive write does not acquire an
extra automatic `satisfies` call or rerun all user tests merely because it changes a value.

A variable declaration in a genuinely nested scope creates its own place and
shadows an outer name. Distinct same-level declarations with the same name remain separate places; when the considered set contains more than one, bare-name access is ambiguous and explicit `(i)` is required. See [the current repetition rule](LMX_semantics.en.md#same-level-repetition). Reaching one original declaration again in a loop or a
later call follows that declaration's ordinary initialization/update contract;
it is not a second source declaration. On leaving the inner scope the outer
place and its binding policy remain. A future local declaration does not mask
an earlier outer-name use. Same-named ordinary Structure definitions may coexist
and repeated same-level declarations remain separate; a bare-name use is ambiguous when several occurrences match, and explicit `(i)` selects one.
Explicit graph paths retain their visibility/access and do not execute a selected
initializer merely by reading its record.

A raw pointer-slot replacement uses an admitted `[]@` view; it changes the stored
address, and name lookup then reads the name of the new value address. Named typed-place assignment
instead changes value while retaining type. Later admission reads the current
graph under the same contract.


An ordinary structural model matches used fields at every nesting level explicitly accessed by Consumer. A resolved signature requirement selects the
separate positional-signature rule inside this same `satisfies`: ordered input count/types and
result presence/type, with the candidate contract obtained from its actual parent. It does not
compare parameter names, defaults, or the body tree. A call through
a signature-constrained reference is by position, without reordering actual effects. This is one admission
engine with two requirement rules; existing boundaries between interface checks, conversion,
`test`, and prepared native execution remain ([the named signature](#fn-signature)).

<a id="gc"></a>
## 15. Collection

GC belongs to the arena. The kind and the size of every traced value come from the TypeRef of its record ([§3](#value-record)). Roots include Message, live graph, mail, execution state, and `Thread.children`; Thread state retains that List independently of source fields.

From a live value, collection also follows an established `satisfies` correspondence to its required Structure: replacing a graph field does not release the model while that value still needs its admission.

This rule does not retain a transient admitting frame; retirement of the frame removes a record that depends on it. These are address-proof dependencies, not hidden graph fields.

The owner retains constructed `independent: immutable` branches until its arena is destroyed. Simple mode does not collect. Unloading a later module needs a separate contract and is not invented here.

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
and dereferenced writes store into the one selected place. A bare `S := T` is the group
assignment over the places of `S` ([group assignment](LMX_semantics.en.md#group-assign)).

A pointer head types a new name in the same way as any other type head.
`p :@ 0` and `p :@Model 0` initialize null pointers with different requirements.
In `p :@ @myModel`, `p` is a void pointer to the Structure `myModel`.
In `p :@Model @myModel`, the place name and target are the same, and the head requires the target to satisfy `Model`.
The value in `p :@Model 0` is null. The former three-argument requirement/candidate
form is withdrawn.

A nested `p :@ (Model: Other)` is not the typed declaration `p :@Model @Other`. In a CODE-consuming
position, `Model: Other` is an ordinary call if Model resolves to a callable; it is not an
alternate notation for requirement plus candidate. Anonymous Structure values and bare references
are not calls. A declaration supplied as a CODE argument is preserved as DATA
material under §11, without executing its initializer. These distinctions follow one P0 parser
and the resolved head's contract.

Initial `p :@` declares an absent reference with the corresponding uninitialized TypeRef and
no value payload; `p :@ 0` instead supplies an initialized null reference. A later address write
does not retroactively impose a model requirement. Pointer depth `@ⁿ:`
has no arbitrary numerical cap. An ordinary Structure call used as an expression may return the
value described by `return` in its actual parent DATA; neither fncall nor separate substituted
DATA is required. Structural declaration names themselves are not mutable reference variables.

`ptr :@ @method` declares a new pointer place initialized with the address of the known method Structure. `ptr(args)` invokes its stored target; `ptr := @otherMethod` updates that pointer place under its existing type requirement. A second declaration of ptr at that level in CODE creates another place; bare `ptr` is ambiguous when both are candidates, so explicit `(i)` is required.

A value already held in a pointer variable is passed as that value, without adding another address operator.

Unary `@ptr` separately obtains the reference cell's numeric address; it does not return its stored method reference or change ptr's declared reference type. Numeric address use and dereferencing follow the selected level's machine-address contract. The detailed rules of these forms are in [L3](LMX_semantics.en.md#ordinary-var) and [method-reference assignment](LMX_semantics.en.md#method-reference-assignment); the special name `data` is removed ([what is removed](LMX_semantics.en.md#removed-builtins)).

For a namespace variable, unary `@x` addresses the selected logical place: the current call's real local cell or, for the transparent caller place, the caller's real place ([§11](#binding-caller-place)); taking the address is not a write and does not extend lifetime.

For computed input `x :int next()`, `@x` obtains its value and the address of its ordinary local int cell. When `D\x` selects a ready source-graph place, `@(D\x)` retains that place's own address.

When the data retains computed declaration `field :int getValue()`, `@(D\field)` addresses the written field, with no intermediate `int` Structure. It does not execute `getValue()`.

A write into the clean graph changes the value of a field declared with a value; into the Structure of a computed declaration and into a record without a value it is impossible. No automatic transfer connects the local place and the graph. [Common rule](LMX_semantics.en.md#computed-field-address).

LMX provides storage for returned locals automatically. `return: @x` preserves the selected local place. `return: @(right@ / 2)` evaluates the expression once and returns the address of a typed result record. References in a returned value that reach the same local target must keep that identity after the call. This guarantee covers neither unrelated frame state nor foreign machine addresses.

Reuse an addressable native result destination when its lifetime suffices. Otherwise ensure durable storage for the escaping target before the callee exits.

A reference field retains its exact pointer type; a primitive uses its typed cell. An ordinary graph slot physically holds void*; an alias through Lmx** does not replace that representation. Pointer depth is unrestricted; an evaluation temporary's address does not replace a ready place's own address.

Prefix `\p` follows a reference. When `p\field` selects a field of the clean graph, an assignment to it is a write into the clean graph: the field receives the value and keeps its declared type; the translator checks the value's type once, when the code is compiled, and the interpreter checks it on reaching the assignment ([limit of automatic checks](LMX_semantics.en.md#automatic-check-limit)); native L2 checks nothing. Such a store checks no modifiers. When `p` addresses an explicitly imported machine record, its ABI governs field access. `@array[i]` addresses an element of the array's backing storage. Native L2 adds no automatic index bounds check. L3 and interpreted L2 use checked access.

Taking an address alone gives no lifetime guarantee outside the return rule. During execution, `const` protects a frame or namespace binding and `immutable` protects the value itself. A write to a protected execution place that is visible to the translator is refused at translation time. If such a write reaches native L2 execution, it is unchecked and its result is undefined. [Writing the clean graph](LMX_semantics.en.md#graph-fragment-assignment).

An ordinary Array index counts from the beginning: `array[-1]` does not select the last element. A negative offset from an element uses a suitable pointer, such as `(p - 1)@`, under its usual allocation and lifetime contract.

A negative slice bound has a different meaning. `array[-1:]` selects the last element through the [slice rule](TERNARY_AND_SLICES.en.md#negative-index). The operation's form determines the distinction, rather than the result type.

L3 and interpreted L2 check bounds for the final element. Native L2 adds no automatic check, but access must still be valid. A known invalid index may be diagnosed during preparation. Reading, writing, and taking an address share one address calculation, without hidden row descriptors or extra per-coordinate checks.

<a id="lowlevel-array"></a>
## 19. Raw C storage

A `c.*` token is an explicit C door. A language Array remains an `Lmx`-based graph object with typed elements; it does not become a raw C array. Conversion between them requires an explicit operation accounting for shape and lifetime. Typed arena arrays are internal storage, not another kind of language Array. L2 introduces no special `c.array` entity.

<a id="lowlevel-abi"></a>
## 20. External types and ABI

The names `c.*` and `py.*` are doors to other languages. The parser and graph builder retain each name as a whole atom. Arguments use the common parser and ordinary LMX translation; the selected door determines how the external name is used.

In L2, `c.*` accesses C. A `py.*` target is resolved at execution in the selected Python session, and that door is also available in L3. A user-defined Python function needs no LMX registration. [Door grammar](LMX_grammar.en.md#foreign) · [Session management](../../include_languages/python/API.md).

`cast: (T) value` is a machine cast, not a checked L3 conversion or proof of range, alignment, or lifetime. `c.name` selects a foreign C symbol; its adapter defines arguments, result, and ownership. `include` and `os` select explicit dependencies and a platform branch, not runtime module discovery. The action of `include:` and `predef:` needs one argument, the name of a dependency, so several arguments may be written and each is taken in turn, in the written order, as with the receivers of [qualification](LMX_semantics.en.md#qualification).

An [included LMX file](LMX_grammar.en.md#paths) is a Structure named after the file without its directory or extension. After `include: "parts.lm2"`, write `parts.limit` and `parts.const\size`. For a C header, keep `include: "<x.h>"` and refer to its symbols as `c.name`.

`os` selects a target-platform branch but introduces no separate comparison of branches for equal method sets, signatures, or serialized contracts. Differences between branches are not errors in themselves. Selected declarations and bodies use the ordinary L2 mechanisms; wherever a receiving site requires compatibility, the ordinary `satisfies` admission and its address map apply, as outside `os`. Selecting a branch creates neither an additional common interface nor a private `os` admission mechanism.

The existing `os` receiver selects a branch for the target platform before its contents are semantically processed; no separate new operator is needed. Common structural parsing identifies the branches, but unselected declarations and bodies undergo no name resolution, type or contract checking, dependency collection, or code generation. Their `include`/`define`/`predef` do not add dependencies or declarations to the selected variant. Selected contents pass through the same common L2 pipeline as outside `os`, including ordinary native and interpreted execution for supported bodies, without a private parser, interpreter, or fallback route. The target platform is consistent across translation stages, not accidentally determined by the translator host. This is the required translation contract.

Platform headers and names occurring only in an unselected branch are not required for the selected variant. Its ordinary code may call a method declared only in the selected branch, without a counterpart declaration in the others. Translating every alternative into L1/C and then hiding the unselected ones with C `#ifdef` does not satisfy this rule; their dependencies, declarations, and bodies are not generated. Common structural parsing of the source does not imply semantic translation of an unselected branch.

This exclusion of branches is a translation obligation. It does not require storing the result of translation-time selection or preparation as a prerequisite for the interpreter: the interpreter executes the current graph under [§2.1](#interpretable-tree), not a mandatory translator record of the selected body.

`satisfies` remains the ordinary admission of selected contents, not a static comparison of alternative platform implementations or a mechanism for suppressing their translation. Statically known interfaces are checked during construction; prepared native L2 adds no runtime checks, while the interpreter uses that standard mechanism at reached calls. Explicit checks and required behavioral tests keep the common [§14 phases](#satisfies). The existing `os` contract requires neither a second admission engine nor approval of a new operator.

In an evaluated call through the C door, C functions and macros receive already evaluated L2 values, not substituted L2 expression text. L2 arguments are evaluated once and under the ordinary exit rules before being passed to the foreign call; macro expansion neither repeats nor cancels that evaluation. Thus, with `#define BYTES(x) sizeof(x)`, `c.BYTES(touch())` first executes `touch()` once and passes its value to the macro, although C does not evaluate the operand of the resulting `sizeof`. This also applies to a macro that uses its parameter several times or does not use it.

`c.sizeof` is a C door like any `c.name`; in the kernel the `c.*` doors serve only as the cores of LMX wrappers, `sizeof` among them (the author, 9 Dec).

An L2 method can be exported as a function with a direct C-compatible entry. C supplies its explicit arguments, and that contract carries the state and memory it needs. Such an entry requires no `Lmx` instance, root, Message, or prepared graph.

The exported body remains ordinary L2. The common structural parser, expression processing, and checks translate it, then generate L1/C. There is no separate language for library exports. Ordinary graph calls of L2/L3 retain their common mechanism.

Hidden transport of a caller-place address remains a native implementation detail; the logical type stays `T` ([executors](#binding-executors)). Exporting does not remove an arbitrary executable Structure's semantics. Maintained source remains L2/L3, and the ported body replaces its previous implementation.

<a id="c-argument-types"></a>
### 20.1. Native types and additional C arguments

C argument types use the ordinary complete TYPE descriptions. A machine type keeps the selected target's C99 representation; a foreign `c.T` or generated native alias keeps its exact header declaration. Library annotations and callback declaration macros are resolved from that declaration. A non-C99 type names its concrete provider or conversion code in the [type registry](../core_catalog/types/README.en.md#type-registry); `real`, `decimal` and `bigint` retain their stated numeric profiles.

For C `...`, the adapter receives one ordinary Array argument, `varargs :[]lmx`: an Array of pointers to typed Structures. Its native specialization reads the elements in order and forms the finite C argument list with C default argument promotions. The Array remains one LMX actual; no new type or implicit group expansion is introduced. The [type guide](../core_catalog/types/README.en.md#c-varargs) links this conversion to the ordinary C-call emitter. Native `c.va_list` is separate `<stdarg.h>` state with its valid native activation and `va_start`/`va_copy`/`va_end` lifecycle; casting the Array does not create it.

<a id="lowlevel-expression"></a>
## 21. Machine expressions and ordinary operand methods

**Shared implementation requirement, 2026-11-27.** The target has one main LMX parser, which reads the square brackets as ordinary structure together with every expression and `{...}` region. Semantic analysis resolves each square Structure when the clean graph is built, by its position and content, operation first ([bracket contract](BRACKET_SUBPARSER.en.md)). After parsing, every Expression consumer calls one shared implementation of semantic grouping. Duplicate parsers, independent binding algorithms and their tables are removed; independent scale adapters do not satisfy this requirement. Backend emission and actual preparation consume the common grouping result. [Architecture contract](EXPRESSION_ALGORITHM.md#single-parser-and-grouper).

**Numeric power clarification, 2026-11-27:** `sys.priority("**") = 131`, with derived RHS minimum `131`; the common grouper admits equal-level power on the right. This value is `max(110, 130) + 1`, strictly above multiplication and the prefix-sign argument threshold. `2 ** 3 ** 2` is `512`, `2 * 3 ** 2` is `18`, and `2 ** 3 * 4` is `32`; existing unary asymmetry and low assignment priority are retained. [Derivation and implementation status](EXPRESSION_ALGORITHM.md#power-priority).

LMX precedence is a superset of C precedence: all corresponding C operations have identical relative precedence and associativity.
LMX `:=` corresponds to C assignment `=`, and LMX `=` to C equality `==`. Additional operations extend the scale;
`**` retains Python-like right grouping and the asymmetric unary relationship:
`-2 ** 2` means `-(2 ** 2)`, `2 ** -2` means `2 ** (-2)`, and `2 ** 3 ** 2` means
`2 ** (3 ** 2)`. Assignment and compound assignment have the lowest priority and associate to
the right. The source graph retains the written chain; backend emission consumes the common
expression analysis rather than passing a textual replacement of `:=` to a C compiler.

Required values are obtained on demand. A consumer may require the result of a lower-priority
operation without changing that operation's grouping or truncating its RHS. In
`f(1 + (v := 2) + 3)`, with a distinct first formal x and another input place v, the explicit group
writes v = 2 and supplies 6.
A standalone `f(v := 2 + 3, 6)` contains two actuals; it may continue positionally only when v
occupies that current first position. The embedded assignment itself never creates another actual.

One dynamic evaluation executes a required operation occurrence once. Later traversal of that
occurrence reuses its result, not a new read of a mutable destination. A new call, loop iteration,
condition check, or explicit `sys.eval` starts a new evaluation. Short-circuit `&&` and `||` do
not execute unused groups or assignments; there is no eager pass over all parentheses. Compound
assignment evaluates its destination once under the common write contract. While-condition
assignments use the enclosing callable's DATA places and run once per reached condition check.

<a id="operand-contract"></a>
### Ordinary operand methods and demand

User operators are explicitly registered in `sys.operators`. Registration describes a prefix, suffix or two-sided form and, for a unary form, the attachment side. A unary operator adjoins its operand; a two-sided operator is separated by spaces. The translator reads these registered descriptions. User operators have the highest expression-precedence class. DATA field names do not determine registration, and an `operatorPriority` marker is not used. Each side consumes at most one occurrence; an Array or group may occupy that occurrence. The same ordinary method can be called directly.

A storage record in `sys.operators` contains `operation :@`, the ordinary method’s address, and `template :lmx`, a reference to its form Structure. Template fields `left :int` and `right :int` describe the sides: 0/1 is prefix, 1/0 suffix, and 1/1 two-sided; 0/0 is not an operator. One method may have several registrations. Automatic type and depth arguments are not operand sides. The translator obtains registration addresses before execution; native L2 does not look them up by string names.

Determine the common operation type by the ordinary rules, including contextual literal types, and supply its descriptor to the method’s type input. This automatic type argument also applies to an ordinary generic call. Supply each present operand in its own position; on every operator use reset a missing declared side to `nil` and mark it unsupplied. A written numeric zero is supplied. Pass `depth := val` last only when depth is explicit, evaluating it once in its source context. Conversion, admission and consumption follow ordinary calls. DATA `required` checks supply before entry; CODE `required` checks the current invocation when reached. There is no `isArgument` operation.

After single-element wrappers are simplified an empty or multi-field group still fills one position. `linear` proceeds left to right without comparing priorities.

A data reference is processed within its own region. With `S: 2 + 3`, `10 * S` means `10 * (2 + 3)` and yields 50. In `1 + 2 + S1 S2 + 4`, data S1 and S2 separate two Expressions. With `S1: 3` and `S2: 5`, their results form `(6 9)`. Even an Array result occupies one position.

Evaluation removes single-element wrappers: `(((1)))` yields `1`, and `(((1 2 3)))` yields `(1 2 3)`. An empty or multi-element group remains one occurrence. Every Structure stays as written in the source graph.

Known material is analyzed without execution. Computed results retain their occurrences; unused inputs are not evaluated and completed producers are not called again. Use `@Struct` for a whole Structure address. TYPE, DATA, WHOLE, and source contracts retain their rules.

The method keeps its declared result type. Addressable scalar results use the
existing typed storage bridge where required; dense elements/native locals do
not acquire mandatory per-value wrappers. Explicit `sys.eval(fragment)` runs
the same evaluator in the source occurrence's original active context. Each
explicit invocation is a new evaluation; dereferencing is not execution.
Passing a fragment does not extend its activation's lifetime. `sys.name` and
`sys.priority` keep their existing name/metadata query contracts.
[Grouping](EXPRESSION_GROUPING.md) · [Depth](OPERATOR_DEPTH.en.md).

<a id="raw-operand-context"></a>
The raw-occurrence role is a receiving contract, not a mode flag.

<a id="name-priority"></a>
### Name strings and priority queries

`sys.name(identificator)` consumes one written identifier, not its value. It uses the existing
canonical name and name table to return an ordinary variable-length Lmx char Array, without a
trailing NUL or a required per-call allocation. The identifier need not be declared. The result retains every byte of the token, including the enclosing backticks and both bytes of an internal pair. A token made of two backticks gives two bytes.
`sys.name(ptr)` gives the spelling “ptr”, not a pointee's name. It executes neither a method
nor a computed initializer, and does not stringify arbitrary expressions. The resulting string
remains one Array in a call.

`sys.priority(name)` consumes a character Array's content and returns the selected available operand's ordinary int priority, without executing its body or operand arguments. Its descriptive signature is `PrioritySignature :: (name :[]char; return: int)`.

It uses the same visibility and properties as expression analysis, rather than restricting lookup to fields of sys.

Equal string contents give equal lookup behavior even at different addresses. Bare and exact tokens have distinct keys, so the three-byte string `60 2B 60` queries a different name from `"+"`.

Canonical identifier comparisons remain pointer comparisons after this explicit name-resolution boundary. Unknown or ambiguous operands produce ordinary resolution errors, never an invented priority.

For `"+"`/`"-"` this query describes addition/subtraction, for `"*"` multiplication; contextual unary roles do not silently change that named query. `sys.priority(sys.name(foo))` performs both operations without calling foo.

The machine profile retains grouping, arithmetic, comparisons, logic, bitwise operations,
`++/--`, indexing, and ordinary control flow. `=` compares and `:=` writes an already known place;
a colon form declares or calls under its role. Overflow and raw indexing follow the machine
contract, not L3 guarantees. `a[i][j]` addresses a rectangular multidimensional Array;
`a[i]\[j]` follows a reference to a separate Array, while `s\(N)field` selects a source name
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

Public TYPE values are TypeRefs to type descriptions. The source form of a computed requirement is preserved until its frame evaluates it. Static primitive, pointer and Array descriptions are shared across the process. A computed type retains the original structural expression, including its lexical context; each evaluation creates a description in the frame’s local type descriptor. No `[n0]`/`[e0]` name substitution or automatic process-wide interning is applied to that result. Local descriptions are ordinary Structures checked by `satisfies`. A type description remains available while a live value, returned result or admitted native binding needs it. Declared dimensions and pointer depth belong to the requirement; current instance length and reserve do not.

Shared static descriptions and completed directed satisfies-pair checks remain common service metadata; value-dependent bounds/size admission and concrete field maps retain their ordinary scope.

Same-context attach retains valid references and ownership; restoration reconstructs or reuses the appropriate descriptions and relocates references, preserving ownership of local descriptions.

An admitted Array<A> keeps actual A storage and stride. Dense access prepares a value record only when ordinary consumption requires one; dense elements gain no mandatory tags or second graph. See [the unified type contract](CORE_SEQUENCES_REGEX.en.md#types) and the [TypeRef migration](../../projects/kernel-runtime.md#type-layout).

<a id="array-expression-forms"></a>
### Array expression forms and evaluation

The [shared contract](ARRAY_EXPRESSIONS.en.md) applies in both interpreted and
native L2. Ordinary arithmetic, comparisons, shifts and updates are pointwise.
Array presence does not turn `a * b` into matrix multiplication; use `a [*] b`.
Explicit `[op …]` rules select an indexed profile. `:=` is pointwise assignment.
`.:` is slice assignment with broadcasting to the fixed destination shape:
RHS axes align on the right and their extents match the target or are 1.
`[]@` has raw address elements, `[]lmx` pointers of TYPE `lmx` to Structures, and `[]char`
character elements; admission uses the actual element contract. A data
link is grouped within its own Expression region under the common wrapper
rule; its fields do not become separate outer arguments. Whole-value contracts are retained.

<a id="operand-depth"></a>
### Depth in interpretation and native calls

The common depth transport accepts a signed integer and preserves absence. A custom method may interpret it as another setting and need no Map. Zero-as-maximum, nonnegative depth and the d<=Array-rank check belong to the selected standard Array traversal profile; they are not universal syntax or transport restrictions.

An explicit [depth input](OPERATOR_DEPTH.en.md) is the final named actual `depth := val`.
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

Minimum [fuse](FUSION.en.md) is Scalar/Map with a fresh result. Subsequent := retains ordinary snapshots. [Bracket contract](BRACKET_SUBPARSER.en.md) describes how the main parser reads square structures and how semantic analysis resolves them when the clean graph is built. Full specification: [TENSOR_EXPRESSIONS](TENSOR_EXPRESSIONS.md).

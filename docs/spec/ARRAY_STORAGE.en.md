# Array dimensions, storage, and square values

An array has a **shape**, the lengths of its axes, and **storage** for its elements. Two rows of three numbers occupy six cells. Finding a cell takes both the coordinates and the shape.

Constructing an array value creates a **descriptor**, a record describing that particular array. Even an explicitly empty array has a descriptor. A declared place receives its value under the ordinary argument/default rules; the declaration alone does not invent an empty array. Many arrays with a constant type can share its description (TYPE); computed types have frame-local descriptions. Array assignment `destination := source` copies elements from `source` storage to `destination` storage. It preserves the destination descriptor, parent, and type; the lengths follow [one rule](#array-lengths). C does not permit assigning one array to another with `=`.

<a id="rank"></a>
<a id="array-declaration"></a>
## 1. Repeated prefixes and Array declaration

```lmx
line :[]int
plane :[][]int
arr :[][][]int
```

Each consecutive `[]` or `[extent-expression]` prefix describes one axis
of one Array, in outer-to-inner order. Thus N empty `[]` prefixes describe
N axes whose sizes are not constrained by the written type. Dense int storage is
one contiguous C block, with the last coordinate varying fastest. Rows and
layers are not separately allocated graph objects. Array places are filled by the ordinary argument/default rules. A supplied argument skips the default; an unfilled required place is an error. Constructing an Array value creates its primary `Lmx(parent/length/storage)` descriptor; even an explicit empty Array has one. Its `type` addresses the complete requirement: a shared description for a permanent type, or the frame-local description of a computed type. Creating a descriptor does not promise zero-filled primitive elements. Fixed and dynamic allocation follow [the rules below](#fixed-and-dynamic).

The earlier description of `[][]int` as a separate array-of-arrays kind is
superseded. `[]@[]int` remains an ordinary composition of reference and Array
requirements. A source-created or merged LMX Structure is accessed through
`lmx`, a typed pointer to any LMX Structure, here to that existing Structure Array. `[]lmx` is an Array whose elements
are such pointers; it is not the spelling of a single Structure and does not
add flat tensor axes to the pointed-to objects. Ordinary graph paths continue
through their existing values.

The element-type base may be omitted. In TYPE, `[]` is an Array of void,
with no element-type requirement. It is not shorthand for `[]@`, whose elements
are references: `anyArray :[]` accepts any Array, whereas `references :[]@`
requires a reference Array. A received value keeps its actual TypeRef and
element-storage contract.

<a id="dynamic-postfix"></a>
### 1.1. Dynamic rank and pointer-depth spelling

`[](N)int` equals N repeated
`[]` prefixes before int; `@(N)int` equals N repeated `@` prefixes. For example:

```lmx
[](1)int: [1 2 3 4]
ptr_to_ptr :@(2)int
```

The first line has rank 1 and length 4; N sets neither length nor capacity.
The second declares a depth-two pointer input without allocating a chain of pointees. Both pointer and Array places follow ordinary argument/default filling. An explicit empty value supplied to a rank-three Array creates its descriptor without inventing three concrete axis lengths.

N is an ordinary expression yielding a positive finite integer. The TYPE consumer
obtains it once when consuming the complete requirement. Zero or negative counts
neither erase a type nor introduce rank zero. Common P0 retains the N region
without evaluation; repeated prefixes and the complete left model retain their
ordinary requirement meaning.

A group after a prefix is always such a count: `@(2)T` is `@@T`, `[](2)T` is `[][]T`,
and `[]([2 3])Model` is `[2][3]Model`. A group is never a description of the base
(the author's clarification of 2026-12-01).

The explicit base is optional here too: `[](3)` is an Array of void with three
axes. The group specifies rank, not an element type or a length. The input `volume :[](3)` receives a value by ordinary filling; constructing an empty Array value does not invent axis lengths. Omitting the element base does not turn it into a reference Array.

This shorthand changes no storage contract: written rank/axis constraints
belong to the complete type description. Dynamic instances have capacity, whose
extra entry is optional; fixed instances have no capacity. Pointers gain no new Lmx fields. Composition order
and the distinction from compact declarations are specified in the
[complete contract](TYPE_DECLARATION_FORMS.md#dynamic-postfix).

In `[](sizes)T`, the expression may yield a nonempty one-dimensional Array of
exact axis sizes, ordered from outermost to innermost. Given
`sizes :[]int [2 2 3 3]`, the place `[](sizes)T: customTypeArray` has the same
type as `customTypeArray :[2][2][3][3]T`. The TYPE consumer obtains `sizes`
once per frame activation and stores its values in that frame's local type description.
[Axis-size Array contract](TYPE_DECLARATION_FORMS.md#extent-vector-prefix).

<a id="sized-postfix"></a>
### 1.2. Sizes in square type prefixes

A nonempty prefix in a TYPE
requirement fixes that axis's extent. An empty prefix leaves its size
unspecified; it does not remove the axis. These four separate declarations
produce the same length 6 and ordered values `[1,2,3,4,5,6]`, but their
different left requirements do not all describe the same type:

```lmx
var :[][3]int [1 2 3    4 5 6]
```

```lmx
var :[][]int [1 2 3;    4 5 6]
```

```lmx
var :[][]int [[1 2 3]  [4 5 6]]
```

```lmx
var :[][3]int [1 2 3
              4 5 6]
```

The named form may omit `var` in every case. In the first and fourth forms,
the known last-axis size 3 partitions the six initializer elements into two
rows. The line break merely separates elements inside the already delimited
initializer: indentation does not supply an axis size or a row boundary. An
empty physical line outside a delimited region retains the ordinary block-reset
rule; this addition changes neither that rule nor the initializer's boundary.
The first and fourth declarations have type [][3]int, from which shape `[2,3]`
is derivable using length. The second and third have type [][]int; their rows
are validated during construction but their two sizes remain unspecified
afterward. Equal payload is not equal complete type or persistent shape.

Both axis sizes may be explicit, and the element requirement may be a complete
structural model rather than a primitive type:

```lmx
[2][5]int: [[1 2 3 4 5] [1 2 3 4 5]]
[2][5]Struct: [[a b c d e] [e d c b a]]
```

These are rank-two Arrays of shape `[2,5]`, with ten elements. In the second
line, each of a through e must satisfy the ordinary complete Struct requirement;
the notation does not copy their fields or introduce a new container kind.

```lmx
[2]Struct: [a b]
var :[2]Struct [a b]
var :[]Struct [a b]
```

`[2]Struct` denotes the abstract requirement “Array of Struct elements, length
2”. The first complete declaration uses that requirement to initialize an
anonymous Array; the second names it var. No name is invented for the first
form. The third constructs the same two-element value with an unconstrained
axis in its declared requirement. A size is an exact axis constraint. If some
axes remain unspecified, the reserve is proportional to the explicitly supplied
axes without fixing an unspecified-axis factor. With all axes specified,
A constructed `var :[2][5]int` has a descriptor and storage for ten elements. This fixed Array has no capacity and cannot change length. A supplied argument skips its default; a required place without a source value fails under the common filling rule.

The contents of every nonempty size region are parsed by the full common P0
and evaluated through its ordinary expression contract. A size is not restricted
to a numeral, identifier, or special constant-expression sublanguage:

```lmx
N :int 3
[][N]int: [1 2 3    4 5 6]
[][N + 0]int: [1 2 3    4 5 6]
```

Calls and nested VALUE indexing are parsed completely as well:

```lmx
[]int: row := [1 2 3], sizes := [2 3]
axis :int 1
[][length(row)]int: [1 2 3 4 5 6]
[][sizes[axis]]int: [1 2 3 4 5 6]
```

Only the outer `[E]` contributes a type axis. E is an ordinary expression;
inside it, `sizes[axis]` indexes the existing VALUE sizes. The TYPE role is
not blindly propagated into every nested square region.

The TYPE consumer obtains each written size expression once, in written prefix order
and in its original context, before admitting that declaration's initializer.
Calls, nested groups, paths, and operators retain their ordinary parsing and
effect contracts; an inner separator belongs to its own delimited region.
The expression must yield a finite nonnegative integer admitted by the existing
integer/size contract. A negative, noninteger, unavailable, or unsupported size
is diagnosed without truncation or wraparound. An axis size may be zero;
the positive count R in `[](R)T` or `@(R)T` has a different role.

The obtained sizes belong to the resolved type requirement of that activation. The source expressions retain their lexical bindings and are evaluated again for a new frame; the concrete description is created in the local type descriptor each time. Comparisons and admission use the ordinary structural/type rules, not address equality with a shared permanent descriptor. Within one resolved value, accessing its type does not reevaluate its source expressions.

Runtime dimensions are obtained only from the resolved requirement of the current frame and length where sufficient; initializer boundaries are not retained as instance metadata. The compatible forms `[](1)[3]int` and `[][3]int` both describe two axes, the first unconstrained and the second of size 3. Pointer composition retains its order: `@[2]int` is a reference to a length-two int Array, whereas `[2]@int` is a length-two Array of int references.

`[2]T` refines `[]T`: the more general accepts the more specific. The reverse transfer is not an error when the length matches. The length can change, so it is compared when the Array is assigned or passed: in L3, in the L2 interpreter and in compiled L2. Compilation of all three emits only a `warning` (a compiler message; the program is accepted). Computing available
dimensions from TYPE and length, and checking construction or mutation against
the written constraints, remain separate operations. They do not change types
or introduce different primary descriptors or element-storage mechanisms.
Type identity and compatibility are described [below](#array-profiles).

The receiving role and complete syntax distinguish a type extent from an index:

```lmx
[2]Struct: [a b]
Struct[2] := [a b]
```

The first has the declaration's `:` and a sized TYPE head. The second contains
the binary assignment operator `:=`, with whitespace on both sides.
`Struct[2]:= [a b]` is invalid. A computed type keeps its full written head;
its resolved extent does not rename that head. The assignment
selects index 2 of an existing VALUE named Struct. If that place is an Array,
`[a b]` supplies elements to its existing storage under the [rule of lengths](#array-lengths)
and element admission; the target descriptor is not replaced. It neither declares a type nor
declares an Array of length 2. Ordinary index bounds and target compatibility
still apply. Capitalization does not decide the role, and the contents of the
initializer are not trial-executed to choose a parse.

An indexed receiver/callable VALUE before `:` retains its ordinary call contract.
The colon alone does not turn every `x[n]` head into TYPE; the common head
resolution and receiving-role rules still apply.

See [shape inference](#shape-inference) for flat streams, explicit row groups,
zero extents, and diagnostics.

<a id="side-metadata"></a>
<a id="fixed-and-dynamic"></a>
## 2. Fixed and dynamic instances

Every materialized Array has its own primary `Lmx` in `value`, with `parent`, `length`
and `storage`. Its record's `type` points to the complete TYPE description: shared
for a constant type, or local to the frame that evaluates a computed type.
Any number of admitted pointers, values of type `lmx` among them, may address the same instance.
Explicit copying of a value of type `lmx` shares the target without another header. Ordinary
pointer assignment uses the RHS type and admission: a pointer or admitted numeric
address RHS rebinds the pointer; a nonpointer, nonnumeric Array RHS selects an
operation on its target storage. A variable of type `lmx` is read
like any pointer variable: its value is the address it holds, and on the right of `:=` it follows the pointer rows. Materialization follows
ordinary place filling after the type and value sources are obtained. A supplied
actual suppresses the declaration's own default; missing a required source is an
error rather than a request to allocate an empty value.

| Complete Array requirement | Instance allocation and size contract |
| --- | --- |
| All axis lengths explicitly specified, for example `[2][3]int` | Fixed. Constructing the value allocates storage for the product of the lengths. Length is immutable; there is **no capacity** or capacity entry. A constructed zero-volume value still has an instance descriptor. |
| At least one unspecified axis, for example `[]int`, `[][3]int`, `[][]int` | Dynamic. Constructing the value creates the descriptor. Reserve is proportional to the explicitly specified axes; no exact factor for unspecified axes is prescribed here. Initialization supplies elements under the existing shape contract. |

For a dynamic Array, `capacity >= length`. When capacity equals length, an
implementation may omit the separate reserve entry and recover capacity from
length. When reserve exceeds length, the existing compact arena association
stores it. The absence of that optional entry does **not** make an Array fixed.
Fixed/dynamic follows the complete TYPE requirement, not a comparison of two
runtime numbers. The reserve amount does not create a new TypeRef.

`sys.capacity` and `sys.reserve` apply to dynamic Arrays. The capacity query reads
the reserve association or, only for a dynamic instance with no entry, returns
length. A fixed Array has no capacity to query; no synthetic `capacity = length`
answer or new sentinel is introduced. Dynamic resize respects all specified axis
constraints. A fixed Array's length cannot be changed through resize or a raw
header write. Element assignment is available for both kinds under normal rights
and admission checks and never changes their length or storage pointer. The implicit arena of `sys.capacity`, `sys.reserve` and `sys.resize` is the running Thread's own arena, the only arena that a Thread writes or whose tables it reads: an Array of another arena, a fixed Array, or a failed allocation is an error, and `sys.reserve` and `sys.resize` return nothing.

Element size and stride follow the full element/storage contract. Owned dense
Array dimensions follow TYPE and, where sufficient, length; an explicit valid
View context can supply its own access geometry. Initializer row boundaries are
not retained as hidden instance state. The necessary access/lifetime context may
remain in system parent for either kind.

`sys.descriptor` on an ordinary Array/Structure still returns three live addresses
of its primary fields. Its [TypeRef overload](#type-descriptor) has a separate
contract. User fields named `rank` or `capacity` gain no system role.

<a id="parent-context"></a>
### Instance context through the system parent

The instance descriptor is in value; its system parent carries the ordinary context needed for the selected Array access. A reference to the Array makes that context available to its receiving executor. Source/owner references, logical region, geometry, lifetime and rights are not new mandatory fields of every canonical TypeRef or of the Lmx header.

Ordinary Structure construction and deep merge build the correct derived parent. Copy may transfer prepared context-field addresses, retaining their original targets; it does not clone the context graph. They retain the required source context and add the transformation data. This is a resolved construction mechanism, not an open problem requiring another graph, parser or metadata language. TypeRef still describes the type; capacity, length, rank, extents and instance access information remain different things. A user field called parent is not redefined as a hidden header accessor; existing system-descriptor access is used.

```lmx
ArrayViewFields:
    source :@ 0
    owner :@ 0
    sourceRegion :@ 0
    shape :@ 0
    strides :@ 0
    offset :int 0, writable :int 0
    addressUnit :[]char "element"
    lifetime :[]char "retained"
    reallocation :[]char "reject"
    read :@ 0
```

The initialized null pointer fields provide ready pointer payloads for the builder to replace. The three `[]char` fields already have Array instances from their declarations; they are not null pointer slots. Omitting a written initializer leaves filling to the ordinary argument/default rules; it does not invent an empty Array or bypass a required-input error.

This is ordinary DATA. The [complete context builder](TENSOR_EXPRESSIONS.md#view-context) uses merge and actual references; the Array constructor places its result in system parent. Field presence does not implement reading, owner retention or rights checking. The executor must actually consume these fields and call the admitted methods. Missing support is diagnosed rather than advertised as implemented.

The initial persistent View holds its source and necessary owner context, is read-only unless writable access is explicitly admitted, and cannot amplify source rights. While held, the region's shape, length and backing must not change; invalidating resize, move or release is rejected. Existing element contents may change by permitted operations: a View is not a snapshot. No unagreed concurrent mutation occurs during a traversal. A temporary depth-cell context lasts only through its receiving call; escape requires a retained context or explicit materialization.

Affine offset and signed strides use element units. A derived map is checked first against the immediate source's logical region and then composed into owner coordinates. Allocation bounds alone cannot grant access outside a borrowed subregion. Index/shape arithmetic is checked for validity and overflow independently of scalar wrapping policies. Empty results address no element. Non-affine access, such as gather or padding, can use ordinary methods; an affine-only executor rejects unsupported maps.

Repeated reads are allowed. Repeated physical write addresses require an explicitly selected deterministic scatter/reduce rule, otherwise they are rejected. Ordinary assignment retains RHS values before stores. Merely selecting fuse does not weaken this snapshot contract. The full normative rules are [tensor geometry and context](TENSOR_EXPRESSIONS.md#geometry-and-parent).

<a id="array-profiles"></a>
### 2.1. Permanent and computed type descriptions

The complete left requirement determines the declared type of an Array. Equal permanent primitive, pointer and Array types use a shared description. A user Structure serves as its own type. A computed requirement retains its source graph and is resolved anew in a frame-local type descriptor; equal computed contents need not have one shared address.

<a id="type-materialization"></a>
#### Materialization of an Array TYPE

A permanent Array requirement such as `[]int` or `[2][3]int` has a shared description, also when used as a pointer target. A computed requirement creates its concrete description locally after its expressions have been evaluated in the current frame. The description is an ordinary Structure and participates in `satisfies`. A pointer type refers to its target requirement without constructing a target Array. An Array value additionally has its own instance descriptor in `value`. TYPE materialization and instance allocation remain separate.

| Declarations or type expressions | Type identity |
| --- | --- |
| `var :[]int [1 2]` and `vr2 :[]int [1 2 3]` | Same TypeRef. The initializer lengths do not specialize the type. |
| `[][]int` and `[](2)int` | Same TypeRef: two axes without specified sizes. |
| `[][3]int` and `[](1)[3]int` | Same TypeRef: two axes, with the last constrained to 3. |
| `[2][3]int` and `[3][2]int` | Different types: the ordered written constraints differ. |
| `[5]int` and `[]int` | Different complete requirements. |
| `[N]int` after N resolves to 5 and `[5]int` | Equivalent resolved requirements; the computed description is new and local to the frame, while `[5]int` has its permanent shared description. |

Names, capacity, initializer lengths, row boundaries and unused backing storage do not specialize the type. A runtime size is obtained once per required evaluation and kept in the local resolved description. No initializer-derived actual type or capacity-based type transition is introduced. The former compact/reserved type-profile scheme is superseded; those words describe storage conditions only.

An Array created by `[][]int` retains two unspecified axes even when its
initializer used rectangular rows of lengths 3 and 3. Those boundaries validate
and flatten that construction; they do not turn its type into `[2][3]int`,
persist per-value extents, or authorize rereading the original initializer to
recover shape later. To retain the explicit shape, write the corresponding type:

```lmx
var23 :[2][3]int [[1 2 3] [4 5 6]]
var32 :[3][2]int [[1 2] [3 4] [5 6]]
```

Available shape is obtained from TYPE plus length. One unconstrained axis can
be derived by exact division by the positive product of all other known extents;
for rank one this is simply length. Multiple unspecified axes remain unspecified.
A zero known product does not determine another unknown axis. Thus `[2][0][3]int`
retains its full zero-length shape through its type, whereas `[][0]int` does not
invent its first size. Flat operations need no missing shape. An operation that
actually needs unavailable dimensions receives the ordinary translator/interpreter
diagnostic, not a new throw family or guessed factorization.

<a id="array-admission"></a>
### 2.2. Compatibility, element assignment, references, and `type`

Type admission is a directed relation between complete descriptions. `[]T`
describes a flat sequence requirement and admits a more specific compatible Array
with several axes. `[](1)T` is the same requirement. Admission itself does not
replace an Array instance or change its TypeRef.

| Actual TYPE | Receiving requirement | Type admission |
| --- | --- | --- |
| `[2][3]int` | `[]int` | Admitted as a flat int sequence. |
| `[2][3]int` | `[6]int` | The complete actual TYPE proves a flat count of six. |
| `[2][3]int` | `[][3]int` | The actual TYPE proves the second-axis length. |
| `[][3]int` | `[2][3]int` | Admitted when the open axis is 2, that is, when the length is 6. This is checked when the program runs. |
| `[]int` of length 3 | `[3]int` | Not an error: the length matches; compilation warns. |
| `[]int` of length 6 | `[2][3]int` | Admitted: six elements fill the written extents. A length of 5 or 7 is refused. |
| `[3][2]int` | `[2][3]int` | Refused: axis order and constraints differ. |

An assignment into an existing Array follows the [rule of lengths](#array-lengths) and
element admission. It obtains the RHS snapshot before writes, copies its
elements into destination storage, and preserves destination identity, parent and
TypeRef. Type compatibility alone is not permission
to retag or replace that destination. The source remains its own instance.

```lmx
destination :[]int [1 2 3]
source :[3]int [8 13 21]
savedType :lmx type(destination)
destination := source
```

This writes `[8 13 21]` into the existing destination. Its TYPE remains `[]int`;
it stays dynamic even if capacity equals length. Source remains a fixed `[3]int`
without capacity. Passing the original object by reference instead uses a pointer,
for example `reference :@[]int @source`; it does not copy Array elements or create
a new target descriptor. Array DATA actuals are still admitted under their normal
receiving contract; an Array write is element copying, not implicit pointer passing.

`type(destination)` returns an `lmx` reference to the declared type of the place. Reserve and admitted resize preserve that type. For `reference :@[]int @source`, `type(reference)` gives `@[]int` and `type@(reference)` gives `[3]int`. Dereferencing follows the whole chain and returns `nil` on a null pointer. See [general admission](LMX_semantics.en.md#admission).

For an actual graph payload at address p, one pointer-width load from
`p - LMX_POINTER_SIZE` obtains its TYPE description. `LMX_POINTER_SIZE` is the
platform-dependent graph address-slot size in bytes, defined as `sizeof(TypeRef)`
in the C projection. The field stores one TypeRef pointer, not an additional size
or integer type code. `size_t` remains the size/length type; equality of its own
width with `LMX_POINTER_SIZE` is not required.
Dense Array elements have no
individual prefix. Once filled, an Array record's `value` contains its instance descriptor. Before filling, omission follows the same argument/default and required-input rules as other declarations; it is not an automatically constructed empty Array. [Typed-record ABI](L2_spec_en.md#value-record).

<a id="type-descriptor"></a>
### 2.3. The system Structure itself: `sys.descriptor(type(obj))`

TypeRef already addresses the relevant type description. The receiver's TYPE-reference overload returns that same Structure, without an integer-code lookup or a wrapper. A permanent description is shared; a computed one belongs to its frame-local type descriptor. The query does not globalize a local type.

| Argument supplied to `sys.descriptor` | Result |
| --- | --- |
| A TYPE reference, including `type(obj)` | That same type-description Structure, with its existing lifetime. |
| An ordinary Array or Structure value | The existing Structure of three live primary-field addresses: parent, length, storage. |
| No argument | The previous current-DATA selection and instance-field-address contract. |

A type description is itself a Structure. The receiving TYPE-reference contract selects the description itself; ordinary object inspection selects live instance fields. Arbitrary integers are not descriptor-address aliases. Invalid references follow ordinary type and lifetime rules; no runtime string-name test identifies a descriptor.

```lmx
arr :[]int [1 2 3]
savedType :lmx type(arr)
@:
    instanceFields := sys.descriptor(arr)
    typeInfo := sys.descriptor(savedType)
    sameTypeInfo := sys.descriptor(type(arr))
```

Here savedType, typeInfo, and sameTypeInfo refer to the same type Structure;
instanceFields has the ordinary three live addresses. `sys.descriptor(type@(@int))`
returns the canonical primitive int description by the same rule. Description
objects have a finite bootstrapped metatype; ordinary graph cycles can support
`type(savedType)` without infinitely constructing more descriptions.

The returned Structure exposes the normalized complete type description:
applicable element/storage constraints, the written rank and axis constraints,
the policy for obtaining any dimension derivable from length, and direct
compatibility/refinement relations. Unknown axes stay unspecified. Initializer
rows never appear as extra exact dimensions.
Actual instance length and reserve are not copied into a shared type description.
For a dynamic Array, `sys.capacity(obj)` reads the optional reserve entry or
returns length when the entry is absent. A fixed Array has no capacity. No new public field names or large mandatory
metadata schema are required.

A permanent description is system-owned and read-only; a computed description retains the lifetime of its local descriptor. Reserve and admitted
resize do not replace it. A saved TypeRef continues to identify that same type
under ordinary ownership/lifetime rules. The query creates no secondary Array
descriptor even for compact multidimensional values. A TYPE description's own
ordinary graph representation is not a disguised per-Array shape allocation.

The [descriptor receiver draft](../core_catalog/types/array_descriptors/README.ru.md)
provides narrow actual-target-TypeRef, rank, written-axis, derived-extent and
dense-stride contracts, with a C99 reference algorithm. Declared axes are reused
from the canonical TYPE; only an explicit View context adds transformed access
geometry. `FxKernel.arrayInfo.arrayType` remains a normalized linear-result
requirement and must not be used as the input Array's actual rank/shape.
The draft does not add implemented `sys` exports.

<a id="direct-storage"></a>
### 2.4. Declared element storage, `lmx`, and pointer slots

An Array stores elements of its **declared element type directly**. The storage
of `[]int` is a contiguous sequence of int values, not addresses of separate
`{int value}` records. `[]@` stores void-pointer values directly. Those addresses
need not refer to typed arena records. `[]lmx` stores validated pointers to
existing LMX Structure Arrays directly. A typed wrapper around the Array itself does
not add a `{type value}` prefix before each dense element.

The existing LMX Structure has a different element contract: its storage holds
addresses of the `value` parts of typed arena records. A pointer of type `lmx` refers to
that Structure Array; it is neither a newly allocated pointer Array nor a copied
`parent/length/storage` header. The conversion table admits `lmx` to `[]@` under
the declared receiving/admission contract. Writing an existing `[]@` Array
copies admitted pointer elements into its storage; it does not replace its descriptor.
`entries :lmx myArray` stores the address of `myArray` itself. Its elements
keep their type. Reading a raw address as a Structure link requires checking the target.

A name belongs to the **record**, not to the storage slot that holds the record's
address. When a slot takes the address of another record, the field there bears
that record's name, and the former name stays with its own record. These two
write contracts are therefore distinct:

| Target | What changes |
| --- | --- |
| Named place `T\y` | A scalar/pointer write changes its admitted payload; an Array write copies elements into its existing storage. Declared `type` stays. A consumed value of type `lmx` copies its target address, as any pointer value does. |
| Pointer-array element `p[i]`, where `p` has type `[]@` | The pointer value stored in element i. For a raw view of Structure storage, replacing that pointer selects another record and its name; there is no separate graph-slot name. |
| Dense element `a[i]`, where `a` has type `[]int` | The int stored directly at i; there is no implicit record-pointer replacement. |

The `copy` operation on Structure fields copies the **addresses stored in the source slots**
into destination slots. It does not copy the addresses of the slots themselves
and does not clone the addressed `{type value}` records. Destination slot
addresses can differ while both sets of slots refer to the same records.
Those records retain their parents. Changing parent is an explicit system
operation; pointer assignment or copy does not reparent the target.

The separate `merge` operation deeply copies the used graph of its admitted
sources through one source-to-clone map, including internal references and
corresponding parent relationships. Shared targets/cycles remain shared within
the copies, subject to the established immutable-independent retention rule.
This does not change shallow copy or ordinary pointer assignment.
[Composition](LMX_semantics.en.md#merge-graph-copy).

The descriptor belonging to the Structure addressed by a value of type `lmx` remains shared
when a consumer explicitly copies that link value. Array assignment copies elements into an
existing target and does not copy the descriptor; neither operation manufactures
a descriptor for each `lmx` variable.

All ordinary pointer types support admitted target operations transparently. For assignment, obtain RHS once and use its type and the existing conversion/ `satisfies` contract. A pointer RHS assigns the pointer itself under its pointer TYPE admission.

A numeric RHS is an address candidate: bare `@` accepts every numeric address, and a typed pointer checks that address against its target requirement. Addresses are stable; the TypeRef immediately before the target value supplies the type used by `satisfies` and the conversion table.

Zero is admitted by this same address contract and resets the pointer; it is not a separate assignment rule. Failed address admission does not fall back to writing the numeric value into the pointee.

A nonpointer, nonnumeric Array RHS instead copies elements into the existing target Array storage. Never dereference a pointer RHS to find another assignment interpretation or obtain RHS twice.

Repeated pointer depth preserves the full receiving requirement. An absent/null target cannot supply a write-through place. A variable of type `lmx` is such a pointer too: `@ptr` addresses the variable and `@Struct` addresses a named Structure. [Pointer assignment](LMX_semantics.en.md#pointer-assignment).

`lmx` is a typed pointer to any LMX Structure; it is not the target Array.
Its value holds the target Structure address. `@ptr` addresses the variable under the common rule; `(@ptr)@` restores its value. The receiver admits the actual pointer type without a special removed level for lmx.

In an Expression, a nonoperator link preserves the boundary of its target array; a variable of type `lmx` is read like any pointer variable: its value is the address it holds. An index selects one element. `@Struct` passes an ordinary pointer to the entire structure. An explicit consumer of an `lmx` value can copy the link itself.

<a id="indexing"></a>
## 3. Linear access, coordinates, and ordinary paths

| Form | Meaning |
| --- | --- |
| `arr[k]` | One flat element index, also when rank is greater than one |
| `arr[i][j][k]` for rank=3 | Complete coordinates into that same flat storage |
| `arr[start:stop:step]` | A one-dimensional selection of the linear sequence |
| `plane[i][:]` | An explicit row selection through an axis chain |
| `plane[1:3][::-1]` | Selection along two retained axes, reversing the latter |
| `struct\struct2\field` | Ordinary named Structure-field path |
| `struct[i]\[j]\[k]` | The same path mechanism, selecting ordinary elements by index |

When i selects the field struct2 and j selects field, the exact correspondences are:

| Named/mixed form | Indexed form |
| --- | --- |
| `struct\struct2\field` | `struct[i]\[j]` |
| `struct\struct2\field[k]` | `struct[i]\[j]\[k]` |

The second row has one further selection k; it is not equivalent to a path
with only the first two selections.

Adjacent suffixes without a path separator refer to axes of one Array.
Backslash continues the ordinary path through the selected field value; it
does not invoke an array-of-arrays operation. Names and indexes can use the
same ordinary path rules.

For extents `[d0,d1,d2]`, coordinates map to `(i*d1+j)*d2+k`. Thus for
`[2,2,2]`, `arr[5]` and `arr[1][0][1]` address the same place. A single suffix
does not manufacture a row Array. A partial coordinate-only chain creates
no hidden view: use one flat index or the complete coordinate vector.
In a chain containing slices, a scalar removes its axis, a slice retains
its selected extent, and unmentioned remaining axes stay whole.
The needed dimensions must be available from the actual TYPE and length.
Rank alone does not supply unknown strides; former initializer rows are not
runtime evidence. Flat arr[k] remains available without those dimensions.

Source and index occurrences are obtained once in their existing order.
Retaining extents does not add per-coordinate upper-bound checks: existing
linearization and final-element validation remain authoritative. Negative
scalar Array indexing never means from-end access. Interpreted L2/L3 and
L3 retain their checks; native L2 retains its absence of automatic checks.
Use ordinary pointers for relative address offsets.

A full scalar chain first computes one row-major index and validates only
that final element: at extents `[2,3]`, `[0][3]` and `[1][0]` both give k=3.
Slice bounds have their separate selected-axis normalization contract; it
must not be applied to scalar-only chains as new per-coordinate checks.

<a id="constructors"></a>
## 4. Standalone `[items]` is one VALUE

In VALUE position, standalone squares construct one ordinary anonymous Array
through the existing declaration-initializer P0 machinery. Its elements obey
the constructor's element-storage contract. The spelling does not make it a
`lmx` or turn direct numeric storage into a void-pointer Array. `[]@` specifically
requires pointer elements; the graph representation alone does not supply that
type to every square value.

```lmx
arr2 :[]int [10 20]
@:
    whole := [arr2]
    empty := []
    pair := [1 2]
```

Whole has one element holding the original arr2 value with its identity.
The constructor neither copies arr2's elements nor broadcasts the singleton.
Empty brackets yield one present empty Array. No first element is probed
to infer the complete result type.

Element expressions are obtained once in their normal order. Explicit
copy/merge streams follow the existing initializer contract. A ready VALUE
is not executed again as code. The constructed Array stays one value at
zero, one, or many elements. There is no special single-argument or
single-Structure opening rule. Its ordinary Array contract is distinct from
the expansion of a link. P0 retains the structural constructor form and original
context; the grouper consumes graph contracts without scanning brackets.

`[]T`, `[extent]T` in TYPE, `arr[i]` in VALUE/PLACE, `arr[:]`, `[items]`,
and `.(expression)op` remain distinct
by structural position and receiving role. No size tail on a declaration is
introduced. The rank-three examples may receive a ready Array with complete
extents `[2,2,2]`.

In a typed initializer the receiver supplies the element requirement.
Each numeric spelling is read directly under the receiving element TYPE:
`a :[2][2]double [2 0; 0 4]` does not first construct an int Array and convert
it. A ready source value retains its actual TYPE and follows ordinary
admission and explicit-conversion rules.
[Literal and place types](TYPE_DECLARATION_FORMS.md#initializer-literals).

### 4.1. Anonymous Structures in typed initializers

The declared rank and explicit axis sizes determine how the receiver consumes
Structures already built by common P0. A `;` finishes an anonymous Structure
at the current level. A nested group produces the same kind of structural
boundary. An ordinary line break between elements inside the square group
leaves them at the same level. These forms are equivalent:

```lmx
[][]int: [a b c; a b d; a b c]
[][]int: [[a b c] [a b d] [a b c]]
```

With `a=1`, `b=2`, `c=3`, `d=4`, both validate an initializer of shape `[3,3]`
and produce flat storage `[1,2,3,1,2,4,1,2,3]`. Their retained type is [][]int,
with unspecified extents; the row sizes do not enter it. The numeric pair
similarly validates rows of shape `[3,2]`:

```lmx
[][]int: [1 2; 3 4; 5 6]
[][]int: [[1 2] [3 4] [5 6]]
```

Row lengths must agree. The following forms have row lengths 3, 4, 5 and
receive a shape diagnostic from translation or the reached interpreter:

```lmx
[][]int: [a b c; a b c d; a b c d e]
[][]int: [[a b c] [a b c d] [a b c d e]]
```

The author's further negative example also fails: its row lengths are 3, 3, 4.

```lmx
[][]int: [[a b c] [a b d] [a b c d]]
```

These are not new catchable LMX exceptions. No ragged storage, row-boundary
table, or intermediate row Array objects are created. Above rank two, the
same contract consumes already delimited regions of the following axes.

Preparation uses common P0 and the ordinary initializer contract:

1. Preserve source nodes and contexts. The initializer gets Structure boundaries
   from the [common P0 semicolon rule](LMX_grammar.en.md#separators). Commas
   separate fields within a Structure. Separators in nested calls and bounded regions
   belong to those regions. Characters inside a literal remain its content.
2. Reconcile explicit type extents, rectangular initializer regions, and the
   element count by [the common shape procedure](#shape-inference). Check
   rectangularity of the available regions for the declared rank.
   A known mismatch is diagnosed before obtaining elements; dynamic streams
   retain their ordinary sequential admission contract.
3. Obtain each element once in source order and admit it under T. An ordinary
   Array VALUE does not implicitly become a stream. Explicit copy/merge streams
   retain the existing initialization contract.
4. Fill one flat storage with the left requirement's resolved TypeRef. Do not
   retain initializer-derived dimensions in the type or an instance-side record. Do not rewrite
   source text or the live graph into a different graph of row objects.

If empty axes remain unspecified, length=0 does not justify guessing their
sizes or rejecting otherwise valid empty storage. An explicit left type such
as [2][0][3]int preserves its complete zero-length shape.

### 4.2. Ordinary anonymous Structure fields in DATA

Rectangularity is a typed rank-constructor requirement, not a requirement on
every collection of Structures. These DATA forms are equivalent and valid:

```lmx
Struct: [a b c] [a b d] [a b c d]
Struct: (a b c) (a b d) (a b c d)
```

Each declares three ordinary anonymous Structure fields with lengths 3, 3, 4.
These are grouping regions of the clean graph, not atoms of type `lmx` and not
an inference of `[]@` storage for their contained values. This receiving DATA
role retains the three regions and imposes no shared rectangular shape on them.

The grouper does not choose this behavior by the original bracket characters.
In VALUE position, the ordinary constructor for `[arr2]` has been consumed and
returns one ready Array with one whole arr2 field. In DATA, the receiver accepts
the anonymous-field graph. No square-versus-round flags control unwrapping.

<a id="shape-inference"></a>
### 4.3. Initializer validation and the dimensions available afterward

One typed-initializer procedure consumes Structures built by common P0.
The boundaries determine validation and element order. The result retains
only the type supplied by the left requirement. A ready Array initializer follows
ordinary reference identity/admission; checking it does not copy or reshape it.

1. Normalize the complete left requirement. Each `[]` contributes an unspecified
   extent; each `[E]` contributes its once-evaluated checked nonnegative size;
   `[](R)` contributes R unspecified axes. Pointer composition keeps its ordinary
   boundaries. Use the shared description for a permanent requirement, or create the computed description in the current frame's local type descriptor.
2. At rank one, open the initializer's anonymous Structures into one stream
   in source order. At a higher rank, a list of child Structures supplies one
   axis. Siblings must describe compatible shapes. Apply the remaining axis
   constraints within each child. At any depth, validate a flat remainder by
   the product of its remaining known extents: exact equality if all are
   known, exact divisibility if some are unspecified. Siblings may use
   different nesting depths when their dimensions and element counts agree.
   Check explicit structural boundaries even when the total count fits.
3. Obtain each admitted element once in source order. Explicit copy/merge streams
   keep their contracts. A ready Array element does not implicitly become a
   stream. Check statically known contradictions before obtaining elements;
   dynamically obtained information is checked without rerunning producers.
4. Check the final count against the written constraints. With no unspecified
   axes, it must equal the known product. With one or more unspecified axes
   and a positive known product, the count must be exactly divisible by that
   product. A single residual size is then derivable when needed; with several
   unknowns, no factorization is chosen. If any written extent is zero, the
   count must be zero; other unknown extents remain unknown. Lack of a unique
   full shape does not itself prevent storing an otherwise admitted flat value.
5. Check integer products/offsets without wraparound and publish one flat Array
   with the left requirement's TypeRef and fixed/dynamic allocation contract. Do not
   append shape records, refine the type from rows, or later reread the original
   initializer as runtime shape. Existing effects/failure contracts remain;
   there is no new rollback guarantee.

| Separate source example | Required result |
| --- | --- |
| `[][3]int: [1 2 3 4 5 6]` | Type [][3]int; `[2,3]` is derivable from that TYPE and length 6. |
| `[2][]int: [1 2 3 4 5 6]` | Type [2][]int; `[2,3]` is derivable when required. |
| `[2][3]int: [1 2 3 4 5 6]` | Type and complete shape [2][3]int; length must be 6. |
| `[][]int: [[1 2 3] [4 5 6]]` | Rectangular rows validate and flatten; TYPE remains [][]int with unspecified extents. |
| `[][]int: [1 2 3 4 5 6]` | Valid flat storage under [][]int; two extents remain unspecified. |
| `[][3]int: [1 2 3 4 5]` | Invalid count: five is not divisible by the written width 3. |
| `[2][3]int: [[1 2] [3 4] [5 6]]` | Invalid explicit rows: their `[3,2]` form contradicts written `[2,3]`. |
| `[][3]int: []` | Type [][3]int, length 0; shape `[0,3]` is derivable. |
| `[2][0]int: []` | Type [2][0]int retains the complete zero-length shape. |
| `[0][]int: []` | Valid empty value; the second extent remains unspecified. |
| `[][0]int: []` | Valid empty value; the first extent remains unspecified. |
| `[][0]int: [[] []]` | Explicit empty rows validate; their count 2 does not enter TYPE or persist as an implicit first extent. |

For ordinary owned storage, a shape-requiring operation uses the actual complete
TYPE and length. An explicit View/access context has its separately validated shape.
For an [][]int value, even a former rectangular initializer does not prove
which pair of extents it had. Missing necessary information is diagnosed at
that consuming operation, while flat reads/writes/traversals remain available.
The same applies to compatible admission of a ready value: accepting it cannot
manufacture missing size evidence or silently retag it as a shaped type.

Explicit constraints continue to govern mutation. `[2][3]int` cannot retain its
type while an operation publishes length 7 or claims shape `[3,2]`. It has no
capacity or reserve operation. Dynamic reserve may grow without changing TYPE. Known contradictions are translator
diagnostics; genuinely dynamic contradictions are interpreter diagnostics.
This addition supplies no new catchable shape-error family.

<a id="mutation"></a>
<a id="array-assignment"></a>
## 5. Element assignment and explicit size operations

`destination := source` copies elements from the storage of Array `source` into the
storage of Array `destination` under the rule of lengths below and element admission.
Obtain and retain the needed RHS values before the first store, including
when source and destination overlap. Preserve the destination descriptor, parent and
TypeRef. This operation does not rebind a reference or transplant the source header. A field declared `entries :lmx` receives a pointer to the Array itself.
A field declared `entries :[]@` receives a copy of the elements in its own storage. Indexed and explicit slice writes use the same admitted element
places; `.:` retains its separate selected-slice broadcasting contract.

<a id="array-lengths"></a>
**Lengths and axes.** One check serves initialization, assignment, a group assignment and an input of a method ([the author, 23 December 2026](../DECISIONS.md#assignment-changes-length)). A source is taken where it corresponds to the receiver in exactly one way. An ambiguous correspondence is refused.

The elements always go in the order of memory. The source's own grouping must not contradict the extents written in the receiver. The grouping of a written list is its nested groups; the grouping of a typed Array is its axes. A flat source has no grouping, so the receiver's extents part its elements. An extent that the source leaves open contradicts nothing; the number of elements is checked.

1. The source is rectangular: groups of one level have the same number of parts.
2. From the outermost level inward, a written extent of the receiver equals the source's number of groups. An open axis takes any number.
3. Where the source has no more groups, or the receiver is at its last axis, the number of elements in one group equals the product of the receiver's remaining written extents. With an open axis among them, the number is divisible by that product exactly.

Nothing is cut and nothing is filled up. Examples:

| Receiver | Source | Answer |
| --- | --- | --- |
| `[3]int` | an Array of another length | Refused. |
| `[]int` | an Array of any length | Taken; the length becomes the length of the source. |
| `[2][3]int` | a flat Array of six elements | Taken. Five or seven elements are refused. |
| `[][3]int` | a flat Array of six elements | Taken; the open extent is 2. Five elements are refused. |
| `[][3]int` | `[2][3]int` | Taken. |
| `[2][3]int` | `[][3]int`, `[][]int` | Taken when the source holds six elements, checked when the program runs. |
| `[2][3]int` | `[3][2]int` | Refused: the written extents differ. |

Elements of another TYPE are admitted one by one, by the same conversion table as a single value. Where the table has no row for the two element TYPES, the assignment is refused at translation. The bytes of one TYPE are never read as another.

The TYPE and the descriptor of the receiver stay the same. Where its length changes, length and backing change as `sys.resize` changes them. In a group assignment every pair is checked before the first store.

What is constant on both sides is decided at translation. A number known only when the program runs is compared once for the assignment, in L3, in the L2 interpreter and in compiled L2; this check has to be cheap ([the author, 23 December 2026](../DECISIONS.md#native-checks-are-cheap)).

<a id="array-limits"></a>
**Limits.** An Array has at most `sizeof(size_t) * CHAR_BIT - 1` axes: 63 with a 64-bit `size_t`, 31 with a 32-bit one. Every axis counts. The product of the extents is at most `SIZE_MAX / sizeof(T)`; it is checked by division before each multiplication ([the author, 23 December 2026](../DECISIONS.md#number-of-axes-is-bounded)). A zero extent is looked for first: such an Array has no elements, whatever the order of its axes. A computed number of axes or extent is checked before anything is allocated.

If allocating storage for an Array copy fails, the operation raises the system failure `OutOfMemory()` with no arguments. During call preparation this happens before the argument is written to DATA. The caller handles `OutOfMemory` with an ordinary `catch` or declares it in its own `throws` to propagate it. [Failure handling](LMX_semantics.en.md#exceptions)

Fixed means fixed length, not immutable elements. Fixed and dynamic Arrays both
permit element writes when their ordinary rights and element requirements allow
them. Flat traversal and selection use the element contract, length and storage.
A multidimensional operation needs dimensions from TYPE/length or a valid explicit
access context and diagnoses unavailable geometry. No hidden initializer shape is
recovered.

Only dynamic Arrays have `sys.capacity`/`sys.reserve`. Reserve preserves length;
resize changes length/storage coherently while retaining the instance and TypeRef.
For `[][3]int`, the new length must respect width 3. Unknown dimensions of
`[][]int` are not invented. An optional reserve entry may be absent when dynamic
capacity equals length; that does not make the instance fixed. Fixed `[2][3]int`
has no capacity and its length remains six. Raw header writes have the same
invariant obligations. Existing resource-failure semantics are unchanged.

A fresh result or an explicit reconstruction gets its constructor-selected TYPE
and instance descriptor. That is separate from assigning into an existing Array.
A reshape/access-context contract cannot silently change a fixed owner's size or
use element assignment to replace its descriptor.

<a id="reconstruction"></a>
## 6. Copying, restoration, and native code

References to one Array share its primary descriptor and canonical TypeRef.
An explicitly copied value of type `lmx` still refers to that one descriptor. Copying Structure
fields copies stored record addresses into destination slots, without cloning
the records or changing their parents. Dense Array storage retains its own
element-copy contract: copying int elements copies ints. Copying does not create
shape that the source type lacks. A new/restored dynamic instance may choose
capacity equal to length without a separate reserve entry; a fixed instance has
no capacity and immediately allocates its fixed storage. Required access/owner context is
retained by shallow copy of field addresses or rebuilt through deep merge under their distinct contracts. Reserve is not type identity.

Type-description addresses remain stable while needed. Same-context attach
preserves references and identities under the ordinary ownership/lifetime
contract. Cross-context restoration interns the complete descriptions and
relocates TypeRefs; raw addresses are not portable serialized identifiers.
Known constraints such as [2][0][3]int remain intact, while unspecified dimensions
remain unspecified. No former row boundaries are recovered from source code.

An otherwise permitted storage move does not change Array identity. A retained
View under the initial context policy rejects an invalidating move, length/shape
change or release until the retention ends; rebinding is a separate implemented policy. An existing capacity association
is transferred or released with its owner, and reused descriptor memory must not
inherit it. Shared immutable type Structures obey the common type-context
lifetime rather than the lifetime of one Array. Copying does not multiply them
once per value when canonical descriptions can be shared.

Native code and caches may rely on the immutable complete type. Access dimensions
derived from length and operation-specific bounds checks must use the current
value or a valid proof after mutations; they do not narrow type admission.
No automatic compilation/invalidation mechanism is added. Native modules and
record readers must use the TypeRef-width ABI,
not old four-byte integer-tag layouts or old numeric-type receipts.

<a id="depth"></a>
## 7. Operation depth uses available logical dimensions

[Operation depth](OPERATOR_DEPTH.en.md#evaluation) counts one external traversal over the same flat storage. Positive d selects the first d logical axes as frame and leaves K−d axes in each cell; d>K is diagnosed. Explicit zero means maximum depth: all K axes. Absent depth remains absent and preserves the selected method's default, rather than being a universal whole-object zero.

Ordinary `A * B` multiplies elements. `A [*] B` uses matrix/tensor multiplication. For rank-two inputs, `A .(2)* B` explicitly reaches elements and `A .(1)[*] B` passes row pairs to vector multiplication. After selecting cells, the mechanism invokes the base handler without repeating automatic Map. A scalar base method that does not admit remaining Array cells diagnoses them. Explicit body operations remain ordinary calls.

An `[][]int` with unknown dimensions does not recover initializer rows when depth is requested. Required missing dimensions are diagnosed; a flat consumer can still proceed. An explicit View's valid context can describe its own coordinates without changing the owner's TypeRef or recovering forgotten initializer data. Temporary cells share backing and do not allocate graph rows; their escape follows the context lifetime rule.

The Array mechanism uses the actual element contract. `[]@` has raw address
elements; a source/merged Structure addressed by `lmx` has graph-record targets.
Neither an address element nor a graph path step adds a flat tensor axis.
Expression expansion of a nonoperator link, or of a computed `lmx`, precedes the receiving operator's
own Array contract; an explicit whole-Structure argument uses `@Struct`.
Frame agreement and actual operator admission are checked independently.


<a id="examples"></a>
## 8. Examples and verification scope

The [Array examples](examples/array_storage/README.md) distinguish initializer validation, declared type constraints, and dimensions available for later indexing. The [storage model](tools/array_storage_reference.py) and [checks](validation/array_storage_reference_test.py) cover the same cases.

- [Type declaration forms](TYPE_DECLARATION_FORMS.md).
- [Array expressions](ARRAY_EXPRESSIONS.en.md).
- [Full tensor specification](TENSOR_EXPRESSIONS.md).
- [Bracket contract](BRACKET_SUBPARSER.en.md).

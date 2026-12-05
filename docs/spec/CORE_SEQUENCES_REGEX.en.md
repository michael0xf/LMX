# Unified types, sequences, patterns, and callable adapters

**Array assignment and declaration, 2 December 2026.** An Array declaration creates its own instance descriptor in `value`; there is no `uninit:Array`. `A := B` copies admitted elements into A's existing `storage`. It preserves A's descriptor, `parent`, TypeRef, `length`, storage address and reserve; it neither aliases B nor silently resizes A. Shape/admission checks and the required RHS snapshot precede stores. An explicit allowed resize of a dynamic Array is a separate operation. References are passed as pointers.

If every axis length is specified at creation, storage for the complete fixed extent is allocated immediately; the Array has no capacity and never changes size. A zero extent is still specified. Any unspecified axis makes the Array dynamic; its reserve is proportional to the explicitly specified axes under the allocation policy. Initializer length and `capacity == length` do not turn a dynamic Array into a fixed one. Creating an Array does not promise zero values for unspecified primitive elements.

Every Array TYPE occurrence, including the target type in `@[]T`, obtains the shared canonical type descriptor. Constructing a typed pointer TYPE also obtains its canonical descriptor and retains the target TypeRef. The `type` field has an actual target; this is not deferred until an Array instance exists. A pointer declaration alone does not create that target instance. The shared TYPE descriptor and the instance descriptor in `value` are distinct. [Declaration](ARRAY_STORAGE.en.md#array-declaration) · [Fixed and dynamic](ARRAY_STORAGE.en.md#fixed-and-dynamic) · [TYPE materialization](ARRAY_STORAGE.en.md#type-materialization).

LMX Structures and groups are Arrays. The **lmx-link** type holds a reference to such an Array; a bare Structure mention in the graph is this reference. `@link` yields an ordinary pointer directly to the target Structure, with the same value address and no extra indirection. In an Expression, a data reference, including a computed one, is grouped within its own region under the common wrapper rule. `@link` explicitly passes the whole address; `[]lmx`, `[]@` and `[]int` retain their element layouts. [lmx-link](LMX_semantics.en.md#lmx-link).

Typed pointers support their structural target's operations: field access, indexing, function calls and Array operations. Assignment has a separate pointer-place contract. A pointer-valued RHS retains its TYPE; a numeric RHS is an address candidate checked by the conversion table and `satisfies`. Zero passes that same check, bare `@` admits every numeric address, and `@int: p; p := 16384` checks address 16384 for @int rather than storing the number into the target int. Failed address admission does not permit another interpretation of the same write. An Array RHS through a pointer to Array copies into the existing target storage without replacing the descriptor. The RHS is obtained once. The lmx value follows common Expression grouping; `@link` explicitly supplies the target pointer. [Pointer assignment](LMX_semantics.en.md#pointer-assignment).

The [naming review](NAMING_2026-11-22.md) records the current public words and their language analogues; the LMX contracts below remain authoritative.

**Current documentation, 2 December 2026.** This chapter applies the three specifications shipped at the root of this same archive: [types](#types), [sequences](#sequences), and [text patterns](#patterns). The callable-adapter requirements are those already present in the uploaded [semantics, §37](LMX_semantics.en.md#adapter-behavior), including its A/B acceptance cases. No earlier archive is a source for this revision.

The language contract below is normative for this documentation edition. LMX source implementations are supplied in [the core source directory](patterns/LMX_Fn_Receivers/README.md). Their integration with the actual kernel and execution of the acceptance fixtures remain to be performed. Source inspection and publication checks do not constitute runtime tests.

<a id="types"></a>
## 1. Type expressions and declarations

A type is represented by TypeRef: an ordinary direct reference to its canonical
immutable system Structure. Every `{type value}` record uses this address as its
type prefix, including primitives; there is no integer type counter or table-index
token. The normalized complete LEFT alone determines identity. `[]int` of length
2 or 3 has one TypeRef; `[][]int` and `[](2)int` are equivalent; `[2][3]int` and
`[3][2]int` are different requirements. Names, initializer rows, current length and
reserve do not enter the interning key. Equal dynamically obtained requirements
reuse the same canonical description.

In TYPE, `[]T` contributes one unspecified axis and `[extent]T` one axis constrained
to the obtained nonnegative integer. Consecutive axes run outer to inner:
`[][3]int` has rank two and a final size 3. `@T` constructs a pointer requirement.
Composition retains order: `[]@int`, `@[]int`, `[][]int` and `@@int` differ.
Repeated axes describe one flat Array, without allocated row objects. The primary
Lmx remains parent/length/storage. Declared rank and explicit dimensions belong to
the shared TYPE description. Only dynamic Arrays have capacity. For them capacity=length needs no secondary reserve descriptor, even for nD; reserve beyond length uses an optional compact capacity-only entry, with
no change of TypeRef ([storage](ARRAY_STORAGE.en.md#array-profiles)). Pointer depth
has no fixed language limit beyond finite available resources.

The common TYPE normalizer accepts a canonical TypeRef, symbolic type atom,
uninitialized scalar/pointer record or full model under its receiving contract and preserves
complete structural/callable requirements. In []@ the element type @ is the void-pointer requirement; storage contains those addresses directly. lmx is the distinct lmx-link type referencing the Array of an existing LMX graph Structure; @link yields an ordinary pointer with the same target address. It allocates no Array value or separate STRUCT/ARRAY kind. An ordinary
integer does not become a type or metadata address. Normalizing a model introduces
no special C object layout or second graph.

The [TypeRef ABI and migration](TYPE_REFERENCES.md#type-reference) supersede integer-code
listings. Existing [reflection.lmx](patterns/LMX_Fn_Receivers/src/reflection.lmx), [operation_forms.lmx](patterns/LMX_Fn_Receivers/src/operation_forms.lmx) and int-record normalizer
contracts in the source package still require the stated migration; their old
fixtures are not validation of this documentation-only ABI. Production **NOT_RUN**.

| Written form | Meaning |
| --- | --- |
| `[]: pending` | Declared generic Array instance with its own descriptor; not typed absence |
| `[]@: refs` | Declared dynamic Array of raw void-pointer values; descriptor exists immediately |
| `[]int: values` | Declared dynamic int Array; descriptor exists without an initializer |
| `[](3)` in TYPE | Complete void Array type: three unspecified axes, no element-type requirement |
| `[](3): pending` | Declared dynamic Array instance with that three-axis void Array requirement |
| `[]([2 3])` in TYPE | Complete void Array type with extents 2 and 3 |
| `[]int: values []` | Initialized empty array of int |
| `[]int: values [1 2 3]` | Initialized named typed array |
| `[]int: [1 2 3]` | One anonymous typed array value |
| `[]: [1 2 3]` | One anonymous ordinary Structure/reference-array value |
| `[]: values [1 2 3]` | Named generic-array place initialized with a Structure |
| `@: values [1 2 3]` | Universal reference to a Structure; no additional wrapper |
| `[]T: [copy(@S)]` | Typed array from the explicit element stream inside the square group |
| `[]T: destination Source` | New Array instance initialized from suitable source elements; not an alias of the source descriptor |
| `@: p` / `@T: p` | Uninitialized universal/typed reference |
| `@T: p 0` | Initialized null reference; distinct from uninit |
| `@int: 65536` | One unnamed reference-to-int value given by address 65536; no place is declared |
| `@x` | Address of the actual place x under the selected level's address contract |
| `@x` | Pointer type constructed from x in TYPE role |
| `@(name)` / `[](name)` in a completed declaration Frame | Ordinary compact declarations, equivalent to `@: name` / `[]: name` |

The author-approved structural forms `@Model: p`, `@int: left`, `[]Model: arr`, `[]int: values`, `[]Model: arr [Model Model]`, `[]Model: [Model Model]`, `[]int: values [1 2 3]`, and `[]int: [1 2 3]` are retained explicitly in the [positive-form acceptance matrix](TYPE_DECLARATION_FORMS.md). The complete type is always on the left of the colon. In the Model initializers both elements refer to the existing Model value; construction does not copy its fields, reparent it or replace the complete requirement with a coarse universal-reference requirement. Named and anonymous square initializers share ordinary element admission.

A sole declaration identifier is consumed as a NAME before lookup; a sole square group supplies anonymous data. A NAME followed by a square group supplies the explicit initializer. An existing same-named value cannot change this classification. The generic receiver path determines argument roles before attaching an initializer group as if it were an index. There is no whitespace-specific array parser.

The first argument distinguishes a named place from an unnamed value for references as well as arrays.
`@int: p` declares a place; `@int: 65536` constructs a reference value from the address. There are no unnamed
variables. This is the ordinary NAME/VALUE distinction, not a separate declaration or parser rule.

A typed anonymous array constructor requires its square group. `[]T: copy(@S)` is not an alternative anonymous
constructor. `[]@: [@S]` holds one explicit pointer to S; `[]@: [copy(@S)]` receives the explicitly emitted fields.
A type expression creates or reuses the canonical TYPE descriptor, including pointer-target descriptions. It performs no value copy, Array-instance construction, initializer execution, or compilation.

The receiving role distinguishes size constraints from indexing. In a TYPE description,
`[]T` leaves an axis extent unspecified and `[expression]T` supplies its size.
In VALUE/PLACE, `a[expression]` remains ordinary indexing: `a[()]` and
`a[copy(empty)]` do not become type constructors when their expression yields
an empty stream. The common P0 parses the complete bracket region in both
cases; it does not decide by digits, whitespace, capitalization, or trial
execution. Original groups and type prefixes remain in the source graph.
A structural colon does not turn every indexed receiver head into a type:
ordinary indexed callable receivers keep their selected receiving contract.

```lmx
[2]Struct: [a b]
[2]Struct: var [a b]
[]Struct: var [a b]
Struct[2]:= [a b]
```

The first three independent lines use the selected TYPE/declaration contract:
an anonymous value of the length-two Struct-array requirement, a named value
with that requirement, and a named value with no fixed size constraint.
Elements a and b must satisfy Struct; no variable is invented for the first
line. In the last line `:=` is one assignment operand. Its left actual is
ordinary indexed PLACE `Struct[2]`; there is no declaration colon and no type
construction. The indexed destination must already exist and admit the RHS.
The same spelling of Struct in these independent examples does not introduce
an implicit conversion between an existing value and a type description.

Sized prefixes are a **DOC_SPEC_ADDITION_ONLY** in this package; production
P0/translator/runtime acceptance is **NOT_RUN**.
[Full TYPE forms](TYPE_DECLARATION_FORMS.md#sized-postfix).

A reference to `Struct` is declared as `@Struct: p`. In TYPE a group after `@` is only the depth: `@(2)Struct` is `@@Struct`; a group is never a description of the base. In VALUE, `@Struct` obtains the address. `@D\field` takes the address of field `field` in `D`; bare `@(D\field)` now has ordinary compact-declaration reading, not an address exception.

`sys\typeof(value)` returns the canonical TypeRef of the actual consumed value.
A TYPE result is a reference, not an int containing a type number. Type descriptions
have a finite bootstrapped meta-description: querying their own type follows
ordinary graph links and does not allocate an infinite chain. For an allowed uninit scalar or pointer record, normalization reads its existing TYPE prefix without absent payload. Arrays are excluded from uninit: declaration already creates their instance descriptor in value. An uninitialized pointer to an Array is distinct from both a null pointer and an empty Array; the Array TYPE description exists in all of these cases.

### Typed initializer rows and independent DATA fields

`[][]int: [a b c; a b d; a b c]` and
`[][]int: [[a b c] [a b d] [a b c]]` validate the same rectangular 3-by-3
initializer and store its values in the same flat order. The pairs `[1 2; 3 4; 5 6]`
and `[[1 2] [3 4] [5 6]]` similarly validate three rows of two. Their TYPE stays
`[][]int`: the row boundaries neither specialize TypeRef nor persist as hidden
extents. To retain those dimensions, write `[3][3]int` or `[3][2]int` respectively.
The typed consumer obtains elements once; common P0 provides each row region.
Semicolons inside nested regions do not split an outer row; outside initializers
they retain short-form termination.

Rows of lengths 3/4/5 or 3/3/4 fail the typed constructor's rectangularity check.
`Struct: [a b c] [a b d] [a b c d]` remains valid and equivalent to
`Struct: (a b c) (a b d) (a b c d)`: three ordinary anonymous DATA fields,
not one rank-two typed constructor. No separate nested-array entity is introduced.
VALUE `[arr2]` retains one whole arr2 field. Grouping and ready-VALUE admission
do not inspect source-bracket flags.
[Contract and algorithm](ARRAY_STORAGE.en.md#constructors).

### Explicit and dynamic axis sizes

`[][3]int: var [1 2 3 4 5 6]` obtains shape `[2,3]` from its LEFT and length.
`[][]int: var [1 2 3; 4 5 6]` and `[][]int: var [[1 2 3] [4 5 6]]` can store
identical ordered values, but have a different type with two unspecified extents.
The initializer validates row boundaries without retaining them as runtime shape.
A line break inside a bounded square initializer adds no row or declaration end.
Omitting var constructs the corresponding anonymous value.

```lmx
int: columns 3
[][columns]int: [1 2 3 4 5 6]
[][columns + 1]int: [1 2 3 4 5 6 7 8]
[2][5]int: [[1 2 3 4 5] [1 2 3 4 5]]
[2][5]Struct: [[a b c d e] [e d c b a]]
```

The common parser handles full expressions inside every size region. TYPE obtains
each occurrence once in lexical order and requires a finite nonnegative integer;
zero is a size, not removal of an axis. Explicit rows are rectangular and match all
written constraints. One missing extent is derivable from length and a positive
known product when the quotient is integral. Several missing extents stay unknown:
`[][]int: [1 2 3 4 5 6]` is valid without guessing a shape. Incomplete zero shapes
`[0][]int: []` and `[][0]int: []` are valid; `[2][0]int: []` is fully specified.
Contradictory sizes/rows or impossible length/products fail. Unknown shape alone
fails only when a reached operation requires unavailable dimension information.
Without an initializer, declaration still allocates the Array instance descriptor. Fully specified axes also allocate the complete fixed storage immediately, without capacity. Incomplete axes select dynamic storage with proportional reserve for the specified axes. Allocation does not imply zero filling of primitive elements.

`[](R)T` still denotes R unspecified axes; `[R]T` denotes one axis of size R.
`@(P)T` remains pointer depth. The full algorithm and cases are in
[sized axes](ARRAY_STORAGE.en.md#sized-postfix) and
[dimension derivation](ARRAY_STORAGE.en.md#shape-inference). Invalid sizes, proven
shape contradictions and insufficient information for a reached dimensional
operation are translator/interpreter diagnostics, without a new user exception family.

### Interning, admission, and layout

The common type context interns the complete normalized LEFT, including evaluated
explicit size constraints and qualifiers. `[2]T` and `[3]T` differ; `[]T` fixes no
extent. Unknown dimensions stay unknown. A constructor uses that normalized type;
an existing value admitted through another requirement retains its actual TypeRef,
with no alias-induced specialization or retagging. Admission itself performs no copy; an Array destination separately receives an element copy under the assignment or construction contract.

Complete requirements form a directed compatibility hierarchy. Written fixed sizes
refine corresponding unsized requirements; generic flat consumers admit compatible
dimensions. Pointer identity means the same canonical type, not every compatible
pair. Capacity is a dynamic-instance property and is absent from the interning key; fixed Arrays have no capacity.
**For dynamic Arrays, capacity=length needs no secondary reserve descriptor**, including empty and nD values. Fixed Arrays have no capacity.
Only capacity>length uses a compact entry containing capacity; no hidden per-object
shape exists. Shared metadata keeps only dimensions supplied by the complete LEFT.
A missing rank-one extent comes from length; one missing nD extent may be derived
from a positive known product. Multiple unknown extents stay unknown.

All Arrays retain the primary Lmx payload size/alignment and actual element stride.
On dynamic Arrays only, reserve/resize may move backing or change length and optional capacity while keeping
TypeRef and fixed type constraints. They do not modify an interned description.
A saved TypeRef remains valid while needed. Pointer/place queries retain their
ordinary roles without recursive dereference. Type words contain no packed flags.

Same-context attach preserves record/TypeRef identities and keeps metadata alive
after the donor is released. Copy keeps the complete type. Independent restoration
interns full descriptions in the destination and relocates TypeRefs; old-process
addresses are not portable. A dynamic reserve may restore as length without changing type; fixed Arrays remain without capacity.
Known written dimensions, values and ordinary alias/copy rules are preserved.
[Complete representation](ARRAY_STORAGE.en.md#array-profiles).

`sys\typeof(obj)` already returns the canonical system type Structure reference.
The more specific canonical-TYPE contract of `sys\descriptor` returns that same
reference in `sys\descriptor(sys\typeof(obj))`. It takes precedence for canonical
TYPE descriptions, not for ordinary Structures guessed by name or fields. The
ordinary object overload still returns its three live primary-field addresses;
the no-argument form keeps current DATA. There is no integer lookup, copied type
object or secondary allocation. Descriptions expose full LEFT, storage rules,
explicit dimensions and compatibility. `sys\capacity(obj)` applies to a dynamic Array and reads its optional reserve entry, falling back to length only for such a dynamic instance. A fixed Array has no capacity to query.
Type descriptions have a finite bootstrapped meta-description, with ordinary graph
cycles where needed. [TYPE descriptor](ARRAY_STORAGE.en.md#type-descriptor):
**DOC_SPEC_ADDITION_ONLY**, production acceptance **NOT_RUN**.

For otherwise unconstrained corresponding Array axes, the element relation remains:

```text
[]A satisfies []B  iff  A satisfies B
```

As a receiving requirement, `[]B` applies this element rule to a flat
Array of any rank. Thus `[2][3]int` satisfies `[]int` and keeps its actual
type. A receiver that specifies sizes requires those sizes to follow from
the actual source type. `[2]T` satisfies `[]T`, but an actual `[]T` does not
satisfy `[2]T` merely because its current length is two. Six current
elements in `[]int` likewise do not establish `[2][3]int`. An admission
not established by the types is ambiguous and rejected; checking runtime
length is not an alternative route to a narrower requirement. The common
cache retains stable type relations, while access, bounds and mutation
operations still check current state where needed. Resize must preserve
written fixed constraints. `[]T` never acquires the length of its first
initializer as a type constraint. [Array admission](ARRAY_STORAGE.en.md#array-admission).

The common kernel maintains a table of completed checked type pairs, with their direction, complete requirements, and applicable conversion context. A repeated check of the same stable pair reuses its completed result, including between calls when the requirements and context remain applicable. An in-progress recursive comparison is not a proven success. Mutable value-dependent tests, concrete field maps, bounds, lifetime, and access rights are still checked where required. This table is type metadata, not a second executable graph or a persistent snapshot of namespaces.

Successful admission does not change actual storage or retag the Array to the receiving requirement. An admitted Array<A> is read with its current actual layout and stride; a store must be valid for its actual element requirement. A cached value-dependent fact or native backing specialization needs a valid guard/proof after a possibly mutating call; TypeRef stays unchanged, while length and reserve remain subject to their contracts. Checking types does not execute a user converter. Empty arrays follow the same type relation as nonempty arrays.

<a id="types-details"></a>
### Details of type forms

A written form is processed in one order: its source form and boundaries are kept; the consumer's role for it is established (a declaration name, a type description, or an ordinary value); it is resolved by that common contract; the reached operation then executes in the established order, each once. The outer colon and the prefix type regions and the indexed-call heads are determined structurally; a fragment is never executed first and recognized afterwards, by its result or failure, as part of a head or a type description. In a standalone TYPE position `[5]type` describes an Array type without declaring a name. `type[5]` reads a physical index and `struct\[5]type` selects occurrence 5 of the field named `type`. In TYPE `@type` describes the address type, while in VALUE the same `@type` takes the address. `T[n]: args` calls the target selected by ordinary indexing; `[n]T:` starts a sized Array declaration. Missing square brackets are not guessed, and no branch is chosen by the success of an evaluation.

An omitted Array element type means void: `[](3)` is a complete TYPE
with three unspecified axes, and `[]([2 3])` is a complete TYPE with extents
2 and 3. `[](3)int` and `[]([2 3])int` add the explicit int requirement.
The attached group determines the rank or extents whether or not a base
follows. Void does not mean `[]@`; an admitted value retains its actual
element type and storage. [Omitted element type](TYPE_DECLARATION_FORMS.md#omitted-array-element-type).

A typed declaration puts its complete requirement in the head, as in `[]int: values …` or `@Model: p Other`. The complete typed requirement precedes the colon; the declaration tail supplies only the NAME and optional initializer. In a completed declaration Frame, `@(name)` and `[](name)` have the ordinary meanings `@: name` and `[]: name`. The receiver consumes the written NAME and applies its ordinary name diagnostics. In TYPE a group attached to a prefix is always a count and never a description of the base. `@(2)T` is `@@T`, `[](2)T` is `[][]T`, and an array of sizes gives the axes: `[]([2 3])Model` is `[2][3]Model`. An Array of `Model` is written `[]Model`. The receiving role and the written boundary determine the reading before evaluation.

```lmx
int: value 7
@: valueType sys\typeof(value)
@: numbersType []int
[]int: numbers [1 2 3]
```

`valueType` holds the canonical int description. In VALUE, `@valueType` addresses its
reference-variable cell. In TYPE, `@valueType` constructs pointer-to-int TYPE and
`[]valueType` constructs Array-of-int TYPE. A colon in `@valueType: p` uses that
already resolved pointer requirement. It does not change address-operand semantics.

`numbersType` and `sys\typeof(numbers)` are the same canonical reference because
the constructor's complete LEFT is []int. Length three and reserve do not change
that type. A value constructed with `[3]int` has a different, compatible complete
requirement. `sys\typeof` on a reference-variable place retains the ordinary
place/value contract; it does not recursively inspect whatever that cell points to.

Distinguish a shared TypeRef (`[]int`/`@int`), a declared Array instance (`[]int: pending` or `[]int: [1 2 3]`) and an uninitialized pointer place (`@int: ptr`). An Array declaration is not an absent value.
`typeof` denotes the same query as `sys\typeof`, not another API. TypeRef is an
ordinary reference to the system description, not a user box, numeric code or new
lexical token class. Invalid TYPE candidates receive the ordinary type diagnostic.

The compact form exists at every depth: `@@(name)` in the position of a completed Frame is `@@: name`, and so on for `@@@(name)`. It declares a universal reference of that depth and never obtains a type from `name`.

The group following a TYPE prefix is the count of that prefix: the rank or the array of axis sizes after `[]`, the depth after `@`. A group is never a description of the base: an explicit base is written after the count without parentheses, `[](axes)Struct`, and without a count `[]Struct` and `@Struct`. With no following element type, `[](3)` is a complete void Array TYPE; the count is not conditional on a following base. The axes are given by a number (axes without sizes) or by an array (axes with sizes). A more general type admits a less general one at assignment, and the types do not change; the reverse is not admitted (the author's clarification of 2026-12-01). `[]: [Name]` holds a group with one element and is not `[]: Name`. `[]: []` and `[]int: []` hold a present empty group and construct an empty value; a missing initializer still creates the Array descriptor and never means uninit:Array; it does not supply element values. Empty and one-element groups are kept in the clean graph and in roundtrip. Standalone `[]` in VALUE position constructs an ordinary empty Array; `[items]` constructs an anonymous Array as `[]@: [items]` does. The symbolic head `[]:` retains its declaration role. The declaration Frame supplies its NAME and optional initializer.

`[]@int` is an array of pointers to int, `@[]int` a pointer to an array of int, `[][]int` one flat int Array with two logical axes, `@@int` a pointer to a pointer to int, `[]@@int` an array of depth-2 pointers to int. A depth beyond the available resources is refused by the ordinary resource failure; a depth is never truncated or wrapped. The depth of a type orders no chain of objects: `@@@int: p 0` initializes one null reference and allocates no intermediate cells.

`[]@[]int` is an ordinary composition of reference and Array requirements.
A graph Structure is an Array reached through the distinct lmx-link type. Copying a link under its receiving contract retains the target address without another Array header. @link returns an ordinary pointer directly to that same Structure, not to the link record. []lmx stores link values. []@ stores raw void addresses and admits the declared lmx-to-[]@ direction, without an implicit conversion back from an arbitrary pointer array. Nested graph references do not create tensor axes. Pointers to Arrays support the target’s operations under its type. In an Expression, a data reference retains its own group.

In the TYPE role, n prefixes `@` mean n levels of pointer, and the nested requirement of each level is kept. In a chain of addressable places

```lmx
int: value 7
@int: p1 @value
@@int: p2 @p1
@@@int: p3 @p2
```

each level addresses the real place of the previous level: `p2` holds the address of the cell `p1`, not the target stored in it, and no level is skipped because machine pointers have one size. The same holds for n > 3.

Standalone `[arr2]` in VALUE position creates one outer element holding the original complete arr2 value. It retains identity, does not expand fields, and enables no implicit singleton broadcasting. Expression does not unwrap `[items]` as a transparent group.

An anonymous constructor yields one Array value and declares no name; an ordinary expression consumes it directly: `2 * ([]int: [1 2 3 4])` gives `[2 4 6 8]` with no internal variable. A named construction uses the ordinary place, scope and admission rules of declarations; its initializer is not executed a second time to obtain the result of an expression.

Collecting a stream into a constructor follows its declared element type. copy copies the address stored in a graph storage slot; it does not copy the slot address or duplicate the addressed {type value} record. The name remains bound to the destination slot, and ordinary copying does not change the target parent. merge deeply copies the used source graph under one source-to-copy map for the operation, preserving sharing and cycles and redirecting internal references and lexical parents to their copies. It does not mutate the original targets. An empty explicit stream contributes zero elements. Obtaining a demanded initializer expression executes it once; consuming a stored record does not execute its declaration initializer.

In DATA, `array(int: first 1; int: second 2)` and its vertical form `array:` with the same fields declare an ordinary named Structure, which is also an Array. Its name keeps the declaration contract of a Structure; it is not an assignable variable holding a reference. In CODE the same forms keep their ordinary role of a call. Sequence operations receive that named Structure explicitly as @array; its named fields and physical elements stay its ordinary fields and elements. Reading the graph does not execute the receiver forms stored in it, and methods in it do not create a separate callable container. Two separately written groups construct their own values. An Array declaration with `[]` creates its own descriptor and initializes its storage from the admitted source elements. A pointer declaration with `@` can retain a reference to the existing Structure. These are distinct value-copy and alias contracts; passing type admission alone does not choose one or reparent the source.

Within the common canonical type context, equal complete normalized requirements
return the same descriptor address. The key contains constructor, element/model
requirement, qualifiers, explicit dimensions and pointer composition/depth; it
contains neither names, row boundaries nor current length/capacity. Unspecified
axes remain unspecified. `[]int`, `[]char`, `@int` and `@@int` are not merged just
because their machine sizes match. A full structural/callable requirement is not
erased to a coarse universal-reference description, and a type description does
not create a distinct C layout for each named user model. The common interner
publishes stable immutable descriptions, without local numbering or a second
registry. Restoration resolves descriptions and relocates TypeRefs in its destination.

One normalization and resolution path serves every consumer: type operands `[]T` and pointer types, typed heads and declarations, `sys\typeof`, descriptor checks and layout access, `satisfies` and complete signatures, the interpreter, native lowering and the common call transports, copy/merge, and saving and restoring values. Prepared native code keeps the same type contract without automatic tracking of graph writes.

The relation above keeps its direction; it is not pointer equality of the TypeRefs of A and B, equality of storage sizes, or a symmetric relation. Complete models, reference requirements, nested Array types and callable signatures remain part of A and B and are not erased to a common Structure or void-pointer tag. For pointer types the existing common contract of correspondence of their complete requirements applies at every level of depth; this edition adds no other rule for pointers. Type compatibility is not a check of a text against a Pattern, a function call, a converter run or a check of mutable object state.

<a id="expressions"></a>
## 2. One Expression mechanism

::, ->, record, prefix type construction and the pattern word operators use one Expression mechanism. Infix declares left/depth/right, prefix depth/right, suffix left/depth; the bilateral template is checked first. Each side is one argument. PRIORITY remains constant metadata; PASS_ARGS_AS_IS is removed. The method consumes selected occurrences according to its declared roles, without a second operand ABI or regex parser.

Expression uses the ordinary graph and one [grouper](EXPRESSION_GROUPING.md), which selects occurrences without executing them. Every group is an LMX Structure and Array. A data reference is grouped within its own region: with `S: 2 + 3`, `10 * S` corresponds to `10 * (2 + 3)`. The space between data values S1 and S2 in `1 + 2 + S1 S2 + 4` separates two Expressions; with `S1: 3` and `S2: 5`, their results form the group `(6 9)`. During runtime Expression evaluation, the grouper removes single-element wrappers: `(((1)))` → `1`, while `(((1 2 3)))` → `(1 2 3)`. An empty or multi-field group remains one occurrence. The source graph stores every Structure as written. A group with several elements occupies one side or one actual position; the method consumes its elements. `(a b c) := (a c b)` passes two complete groups. Operator lmx values are identified by their templates; a binary operator has one left and one right. A computed result resumes the same grouping on demand without repeated effects, retaining its source context. `@Struct` explicitly passes a whole address. `::` extracts frame-variable requirements from DATA, including `int: x f()`, while ignoring names, initializers and ordinary Structure definitions.

`map`, `apply`, `partial`, `compose`, `pipe`, sequence mutations and searches
retain their real receiving contracts in both forms. The parsed role selects
the receiver or operand representation of one published operation family,
the target definition is explicitly selected before filling DATA. The shared translator preserves
omissions, named actuals, source order and all non-VALUE roles; it does not
blindly reinterpret one callable's DATA as another ABI. Built-in receivers
already enter Expression through P0 and need semantic lowering. Square
operation configurations use the [delegated source subparser](BRACKET_SUBPARSER.en.md);
it reuses the common expression parser rather than introducing a second one. Library-built VALUE operands reuse `FxAsOperand`. See
[operation forms](OPERATION_FORMS.md) and [publication](GENERIC_OPERATIONS.md#32-публикация-под-одним-именем-и-пересечение-перегрузок).

Array presence selects the admitted Array contract; explicitly passed graph structures and ordinary Arrays participate according to their actual element types, and text remains an ordinary `[]char` Array. Ordinary `*`, `+`, `-`, `/` and comparisons are elementwise. Matrix multiplication is explicitly `A [*] B`; whole `[op]` and explicit indexed `[op rules]` retain their distinct method contracts. An absent axisRules list is not an empty list, and options alone do not create one. `:=` assigns corresponding elements, including `(a b c) := (b c a)`; `.:` is slice assignment with explicit right-aligned broadcasting to a fixed target shape.

The common depth transport accepts a signed integer and preserves absence. A custom method may interpret it as another setting and need no Map. Zero-as-maximum, nonnegative depth and the d<=Array-rank check belong to the selected standard Array traversal profile; they are not universal syntax or transport restrictions.

The infix inputs are left/depth/right; prefix has depth/right and suffix left/depth, with one argument per side. Explicit depth=0 selects maximum traversal; positive d selects d outer logical axes and rejects d above the iterated Array rank. The selected base body runs on each cell without another automatic Map. Absent depth keeps the method's default: maximum for ordinary pointwise arithmetic, whole/default for the corresponding square method. No generic `.op` aliases remain. Shape comes from the complete TYPE/access description and dimensions uniquely derivable with length; multiple unknown extents are not guessed from initializer rows or nested objects. [Tensor contract](TENSOR_EXPRESSIONS.md), [depth](OPERATOR_DEPTH.en.md).

Minimum [fuse](FUSION.en.md) admits supported Scalar/Map plans with a fresh result. Reductions, contractions and merged stores need separately declared support. Configuration, numerical policies and View contexts are ordinary Structures and method references; the system parent supplies an instance's access context without adding a required user field to every Array. Production support remains **NOT_RUN**.

<a id="sequences"></a>
## 3. Universal sequence operations

An actual value retains its type description. A sequence method uses that description to read elements: []T stores T directly; []@ reads a stored void-pointer value; graph Structure storage contains addresses of typed value records. Validating a graph-record address is not automatic for arbitrary []@ entries. Preparing an addressable primitive actual uses ordinary call/value machinery and sufficient lifetime, without boxing the complete dense source. Indexing the structure pointer is permitted by the general pointer-to-Array rule.

Every Array has its own primary parent/length/storage descriptor. Fully specified extents create fixed storage without capacity; incomplete extents create dynamic storage. For dynamic Arrays, capacity comes from the optional association or length without selecting another TypeRef. Mutation preserves the complete LEFT constraints; assignment copies elements and cannot resize or replace the descriptor. Dimension information comes only from TYPE and permitted derivation with
length. New selection results have a new outer container; referenced targets and
their actual parents stay shared. Dense selection copies values. Selection is not
a writable view and does not infer a rectangular shape from its result count.

Here preserving the element/storage profile means dense T remains dense T and
reference slots retain their record references. It does not promise the source's
reserve or complete fixed Array requirement. A selection's result TYPE is selected
by the operation's declared result contract before construction; fresh length does
not specialize an unspecified axis. A flat []T result may have a different complete
TYPE from a sized source [5]T. A dynamic result with capacity=length needs no extra reserve entry even if the source had reserve. A fixed result has no capacity at all. Admission alone never changes the source TypeRef.

| Receivers | Contract |
| --- | --- |
| `map(items; transform)` | One ordinary callback per item; reference-array of result records |
| `filter(items; accepts)` | Stable selection preserving the actual element storage profile |
| `foldl(items; seed; step)` | Left fold; empty source returns seed |
| `scanl(items; seed; step)` | Seed followed by all accumulated result records |
| `zip(first; second)` / `zipWith(first; second; combine)` | Pair/combine up to the shorter length; unlike equal-length array arithmetic |
| `traverse`, `bind`, `list`, `groupBy`, `transpose` | Existing container meaning, now accepting dense and reference sources through shared access |
| `select`, `omit`, `reorder` | Physical indices; selection preserves storage profile; reorder requires a full permutation |
| `project` | Selection followed by deep merge composition under one shared graph map |
| `range(start; stop; step := 1)` | Materialized half-open range through an explicit step/order profile; the default exact-integer profile retains dense int output and checked extent |
| `slice(source; begin; end)` | Existing strict half-open interval profile |
| `slice(source; spec)` / `source[start:stop:step]` | Common normalized strided selection, signed slice bounds and distinct omitted endpoints; [contract](TERNARY_AND_SLICES.en.md#slice-contract) |
| `reverse(source)` | New container in reverse physical order |
| `concat(parts)` | Same dense T when all parts have the same dense T; otherwise a reference-array |
| `compress(source; mask)` | Same-length int truth mask, stable selection |
| `any`, `all`, `index`, `count` | Ordinary predicate calls in order; early stop where specified; index returns Maybe of an int index, none() when absent |
| `replaceRange`, `append`, `insert`, `deleteAt` | Explicit mutation, same target descriptor returned |
| `splice(target; begin; end; values)` | Same interval mutation, fresh removed-elements snapshot preserving the target's actual element type and storage profile |

Exact bounds, defaults, empty cases, and failure names are defined in the [sequence specification](#sequences-details) and the [implementation contract](patterns/LMX_Fn_Receivers/SEQUENCES_IMPLEMENTATION.md). Public names are direct kernel receivers. There is no `toArray` conversion family and no separate user collection kind.

Callbacks receive one explicit actual for map/filter/query and two for fold/scan/zipWith. This counts supplied actuals, not the total arity of a permissible target: ordinary optional inputs, full types, receiving dynamic/required rules, and declared exits remain applicable. Nested Structures and returned callables are single values and are not implicitly called. Omission is not a zero, nil, empty array, or uninit record. Effects occur left to right in one Message; callbacks must not alter the traversed sequence's membership or length. Failure stops further callbacks and does not return a partial success.

### Mutation and graph editing

`replaceRange(target; begin; end; values)` replaces the half-open interval `[begin,end)` with the immediate pre-write insertion values and returns the **same target descriptor**. The new `splice(target; begin; end; values)` performs that same mutation but returns a **fresh outer container of the removed pre-write elements**. These are separate ordinary receiver names. See the [naming contract differences](NAMING_2026-11-22.md#1-sequences-and-mutation).

Both entrances first validate bounds, resulting size, source kind, and all dense-target admissions. Overlapping insertion values and the removed interval needed by `splice` are stabilized before the first write or resize that could change them. Thus appending A to itself duplicates its original elements once. Commit runs no user converter or callback. Range/type errors leave target unchanged; already evaluated actual effects and resource failures do not acquire general transactional rollback.

The removed result preserves the actual element requirement and storage profile of target. Dense []T yields a new dense []T; graph Structure storage yields a new []@ holding the original record references. This is a shallow snapshot: referenced nodes retain identity and actual lexical parents. Replacing an outer result slot does not replace a target slot; mutation of a shared referenced object remains shared. With `begin == end`, the result is an initialized empty container of that same profile. Removing the whole interval returns all original elements while leaving the original target descriptor in place. `replaceRange` need not allocate an unused removed-result snapshot.

`append`, `insert`, and `deleteAt` delegate to the same mutation algorithm and return target. `insert` accepts a sequence of inserted values; `deleteAt` takes an explicit half-open interval. Structure slots accept direct references without inheriting a removed field's former requirement. Dense slots retain their actual type. An L3 element reference retains descriptor plus index, so insertion changes the content at that position; it does not track a moved logical item. A separately retained record reference still designates that record. L2 raw addresses are not repaired after storage moves. The unrelated selection operation `compress` continues to require equal source/mask lengths.

Code is the same editable graph. These operations can inspect or edit its immediate fields without executing stored forms. Runtime edits and subsequent interpretation require neither text roundtrips nor compile/endturn. Explicit native compilation and turn-boundary installation retain their existing independent rules; writing a graph does not discover reverse dependencies or rewrite old native callers.

<a id="sequences-details"></a>
### Exact sequence contracts

`unique(items; same := 0)` preserves the first representative of each equality
class and its original order in a fresh outer container of the source's actual
storage profile. `same=0` is an explicit API policy selecting default equality;
it is not a language-wide equivalence of omission, null and uninitialized
state. A supplied comparator consumes two whole typed records, previous
representative first, candidate second, and its result is admitted by the common
predicate consumer. Source membership and length remain unchanged.

`equalFields(first; second; same := 0)` checks ordered lengths/elements.
`FxValueSame` chooses the comparator; the sole paired traversal is
`FxSequenceDifference`, with independent first/second starts and checked count.
Default scalar comparison uses the actual `=` contract. Two finite acyclic
sequences recurse through that same traversal; a scalar and a sequence differ.
Array comparison masks are not mistaken for one Boolean. Text comparison is
exact and case-sensitive, including zero characters. Physical Structure equality
does not infer field-name, model or lexical-parent equality. Cyclic or special
domain values require an explicit comparator. Type errors and callback failures
propagate rather than becoming inequality. There is no extra `sameText` loop.
The [complete equality contract](GENERIC_EQUALITY.md) includes all failure,
identity, numerical-profile and complexity guarantees.

`range(start; stop; step := 1)` uses a step/order profile and materializes its
finite result. The default exact-integer profile returns dense `[]int`. Positive
steps include values below stop, negative steps values above stop; stop is
excluded. A zero or nonprogressing step is refused with `SequenceStep`. Equal
bounds or a step directed away from stop give an empty result. Each actual is
evaluated once. The exact-integer profile computes count in `bigint`, checks
maxLength and byte extent before allocation and does not evaluate a value after
the last included element: `range(MAX_INT - 1; MAX_INT; step := 2)` has one
element without an artificial overflow. Other admitted numeric/domain profiles
define next-value construction, order, direction, length limits and the complete
element requirement. Rounded arithmetic checks actual advancement; the sign of
the written step alone is not a termination proof. The result is not a lazy
iterator or a grammatical meaning of colon.

`slice(source; begin; end)` returns a new container of the immediate elements with `begin <= i < end`. It requires `0 <= begin <= end <= length(source)`; an empty interval is allowed, including at the end of the array. A negative index is not counted from the end, and a bound out of range is refused with `ReceiverIndex`, not clipped. The result has the storage profile of the source. This strict three-argument profile has no step parameter; use the signed/strided `slice(source; spec)` overload or `source[start:stop:step]`, which share the selection traversal, or explicitly compose `select` with `range`.

`reverse(source)` returns a new outer container in reverse physical order with the storage profile of the source. Empty and one-element sources are allowed. The source does not change; reference targets are neither copied deeply nor reparented.

concat(parts) takes one sequence of sequences and joins immediate elements in order. Dense parts of one complete T can produce a new dense []T; heterogeneous parts require the declared graph-value construction contract, not an untyped reinterpretation of numeric payloads as []@ addresses. Empty input uses the declared empty-result contract. A nested Array remains one element. No implicit numeric conversion chooses a common T; callers request a dense result with a typed constructor. Name matching is unrelated to physical concatenation, so concat does not use merge. A named structural parts source is passed as @Parts.

`compress(source; mask)` takes a source and an int truth mask of the same length: 0 excludes an element, any nonzero int includes it. The result is a stable selection with the storage profile of the source. The mask is a dense `[]int` or an ordinary sequence of integers through `@`; its values are checked by their actual type, and an array of references is not a mask because its addresses are nonzero. Length and element types are checked before the result is formed; an empty mask is valid exactly for an empty source. The separate name keeps the indices `[0 1]` apart from the mask `[0 1]`.

`any`, `all`, `index` and `count` take `items; accepts`. `accepts` receives one explicit actual, the current value, and its result is read as int zero or nonzero. `any` stops at the first true and gives int 0 or 1, and 0 for an empty input. `all` stops at the first false and gives 0 or 1, and 1 for an empty input. `index` stops at the first true and gives the existing Maybe of the zero-based index, `some(i)`, or `none()` when nothing matches or the input is empty. `count` visits every element from left to right and gives the number of true results, 0 for an empty input. After the deciding element no further callback is called, and no callback is called in advance to determine a type. There is no SearchResult, no −1 sentinel and no second wrapper around the Maybe.

| Condition | Failure |
| --- | --- |
| An invalid physical index; invalid bounds of strict `slice(source; begin; end)`, `replaceRange` or `splice` | `ReceiverIndex` |
| Not a complete permutation | `ReceiverPermutation` |
| Unequal lengths of numeric arrays or of a mask; rows of unequal length | `FxShape` |
| An invalid or unsupported type token | `FxTypeToken` |
| A zero `range` or signed/strided slice step | `SequenceStep` |
| A size or length that cannot be represented without overflow | `SequenceSize` |
| An element not admissible for a dense target; a mask element that is not int | `SequenceElement` |
| The `accepts` result of a new query is not int | `FxPredicate` |
| A declared failure of a user callback | `FxCallFailure`, with the original name and payload |

These are ordinary declared failures, not a new exception mechanism. Failures of direct scalar arithmetic, of the admission of a user method, system memory limits and implicit failures keep their existing channels. A new query checks the type of the `accepts` result explicitly before consuming it as int; this neither intercepts nor renames an implicit failure raised by the call of the callback or by its return. The existing `filter` keeps its ordinary admission of the result as int. "A sequence was expected" is reported by the ordinary admission of that requirement: a reference to a number is not turned into a one-element array, and a raw address is not accepted merely because it has the machine size of a pointer.

`foldl` gives the step two explicit actuals, the previous accumulator and the element, in a strictly left fold, and returns a reference `@` to the last accumulator value; for an empty input it returns the original seed without a callback. `scanl` returns the seed followed by the n later accumulators and stores references to the returned states: when a step returns the same mutable target, the history refers to that target, and no deep snapshots are made; an empty `scanl` holds the seed alone. `bind` calls `next` once per element and joins the returned sequences one level deep into a new []@ of explicitly prepared typed-record addresses; a nested array stays one element. `traverse` returns the existing Maybe and stops at the first `none`; on success it holds an ordinary sequence with its declared element contract of the results. `groupBy` uses the current whole element as key when `keyOf=0`, otherwise calls the selected `keyOf` once per element; `sameKey=0` chooses the shared default equality, and keeps a stable order of groups and members; each group has the fields `key` and `items`, and `items` is an ordinary sequence with its declared element contract. A dense source does not make these nested results dense. Empty `map`, `filter`, `zip` and `bind` give an empty result of their established kind. `zip` keeps its pair form with the fields `first` and `second`; for Structure elements the fields refer to the source values, and for dense primitives a stored value is an ordinary primitive record: an address inside dense storage is never presented as the address of an independent `{type value}`.

`select`, `omit` and `reorder` accept indices through `@` as a sequence of integers: a dense `[]int` or an ordinary Structure of integers. `select` allows repeats, and the order of its result is the order of the indices. `omit` keeps the order of the remaining elements, and a repeated exclusion index removes no further element. `reorder` requires a complete permutation: the right length, valid indices and no repeats. Indices are validated completely before an observable result is built. A graph Structure storage source gives direct references to the selected values; a dense source gives the selected values in new typed storage. `transpose(rows)` takes a sequence of rows of equal length, each of them a sequence read through the same universal access, and returns a sequence of columns, each an ordinary sequence with its declared element contract. An empty outer `rows` gives an empty result, and n empty rows give zero columns. Rows of unequal length fail with `FxShape`; `transpose` is not an implicit reshape of a flat rectangular array. `list(values)` makes a new []@ of explicitly prepared, stable typed-record addresses for the values of an admitted sequence and is never required before `map`, `filter` or `foldl`.

replaceRange requires `0 <= begin <= end <= length(target)` and checked new length `oldLength - (end - begin) + length(values)`. The values sequence is supplied under its own actual type. []T receives admitted T payloads directly; []@ receives pointer values; a graph storage slot receives only an admitted address of a typed value record. Validate the entire replacement before mutation. No arbitrary []@-to-lmx narrowing is implied. append uses begin=end=length(target); insert uses begin=end=position; deleteAt supplies an empty values sequence. Names remain associated with slot addresses under the ordinary graph rules.

Dense Arrays, pointer Arrays and explicitly passed graph sequences use the same declared elementwise operation mechanism. Each reached pair must admit the selected scalar action under its actual types. []@ entries are void-pointer values, not automatically unboxed arbitrary records. A graph container may expose typed values through its own validated access contract; no implicit numeric promotion or recursive pointer chasing is added. Shape and length checks precede element effects; inputs remain unchanged until an explicit assignment. Ready Array destinations keep identity, length, shape and type, and compound assignment obtains its destination once. Material groups `(2; 5; 9) * (3; 4; 2)` remain two complete operand sides consumed by the chosen method. [Array assignment](ARRAY_EXPRESSIONS.en.md#assignment).

An explicit actual suppresses the initializer of its input. An omitted input with its own default keeps that default, and an unused computed default is not executed for the sake of the common transport. An omitted actual is never replaced by zero, an empty Structure, null or an artificial uninit record. Only a visible receiving dynamic declaration permits additional filling from another caller namespace. Ordinary binding to active lexical DATA needs no such modifier; plain receiving names stay lexical and explicit passing stays allowed. Traversal state uses ordinary lexical declarations and explicit arguments/paths. Adapters preserve the callback input policy without marking every input required or dynamic, and without a source export filter. A service format of already prepared actuals, such as the one of `attempt`, is internal and is not a required user format of a collection. An explicitly passed whole structural pointer is one actual. Reached lmx data retain their own group; a computed result occupies one occurrence, and adjacent Expressions are not joined. The actual DATA/parent of the callback is kept; the items container, the internal engine and the call site do not become its lexical owner. Dynamic binding follows the actual call chain: an operation that adds an ordinary call of its own does not promise to skip that level and restore an alias to an outer caller, and there is no global snapshot of the environment. During a traversal the callback does not change the membership of the traversed sequence, its length and stored elements; other objects may change, and the change is visible to later calls. No deep snapshot of the source is taken, and the rule needs no system that tracks every write. A failure on element i stops the traversal: elements i + 1 and later are not processed, no partial result of `map`, `filter` or `scanl` is returned as a success, and the effects already made remain. Generic calls keep `FxCallFailure` with the original name and payload; an implicit or system failure is not turned into `FxCallFailure`, `none`, false, a retry or a universal Result.

The new receivers use ordinary input declarations, without blanket `required`. Their own data and defaults, such as `step := 1`, are kept; lexical and permitted dynamic binding follow the common rules. An explicitly chosen `required` contract would demand a new explicit actual on every call, even with a default or retained DATA value. Service places use ordinary lexical declarations. These rules do not change the input policy of a supplied callback.

A zero value, a null reference, an empty sequence, void, `None` and `uninit:T` remain different cases. Moving a reference to an `uninit:T` record reads no payload; reading the value, or its admission by a particular callback, is the ordinary check of that use, not a duty of every traversal.

Preserving the storage profile keeps the kind of the elements and their way of storage; it does not guess a new multidimensional shape. A linear traversal visits the immediate elements in physical order, and `length` stays the total number of elements. A new selected result has a linear description: an operation neither builds rows or a shape from one length nor rewrites external dimension descriptions, and an insertion or deletion in a flat backing does not promise to recompute an external multidimensional description.

A new outer container and shallow `copy` preserve the stored target addresses and the original lexical parents. Replacing an outer slot leaves its source slot unchanged; writing a shared value record remains shared. `merge` creates the deeply copied graph under one common map, and `project` uses that merge contract for its selected fields. Internal references, cycles and copied method owners are redirected consistently; collecting the emitted fields does not make the collector the method’s parent. Distinct merge operations use distinct maps. An explicit graph write changes its selected graph; a local assignment changes the activation’s place. A physical Structure-slot replacement adds no check against the former element’s requirement. Compatible native implementation references may be retained for unchanged method bodies; later graph writes neither refresh nor clear their entries automatically.

A char array is an array of physical char elements of exact length: an inner NUL is an ordinary element, and no terminator is added. Slicing char elements is not Unicode slicing; positions of Unicode scalar values use an explicitly selected text profile of [text patterns](#patterns).

New results follow the ordinary Message and arena rules; a reference alone does not extend the life of a finished activation. A stored primitive value never points to a finished C-stack local, and moving or returning references does not authorize a hidden deep copy of the environment to repair a lifetime. A result holding source references is an independent outer container, not a promise that every reachable object is independent; independent graph construction uses the explicit deep `merge`/`project` contract. Shallow `copy` preserves shared targets.

The sequence profile adds no general broadcasting of dimensions, no hidden row views, no reshape storage, no lazy pipeline, no recursive flattening and no synonyms of `foldl`, `scanl` or `each`. Multidimensional arrays, iterator/yield and the ordinary description of other algorithms by Structures remain. `each` keeps its iterator/yield/Stop rules. `compose` constructs a callable while preserving the source input policy and exact result; `pipe` applies stages to a whole typed value and returns the actual final result. `repeat` and `lazy` retain their distinct execution contracts, including lazy's cached result. [Canonical operations](GENERIC_OPERATIONS.md) distinguish construction from value application.

<a id="patterns"></a>
## 4. Patterns over typed sources

A Pattern is an ordinary callable structural requirement over
`RxPreparedSource`, a position and the current capture state. A prepared source
contains a typed sequence of units, its original view and an explicit domain
profile. `arrayView(xs)` retains a finite Array's complete typed elements.
`utf8Text` and `byteText` retain their existing decoding and byte-boundary
profiles. One cursor, capture journal and candidate ordering serves every
domain. Text in a text-pattern role remains literal text, never a regex-string
parser. Ordinary LMX structures and callables implement the mechanism without
regex bytecode or a second working graph.

| Expression | Operation | Priority |
| --- | --- | --- |
| `P times n`, `P atLeast n`, `P atMost n`, `(P optional)` | Exact, lower-bounded, upper-bounded, or 0..1 repetition | Existing multiplication priority |
| `P then Q` | Ordered adjacent sequence | Existing addition priority |
| `P \| Q` | Ordered alternative with backtracking | Existing bitwise-or priority |

Priority values come from sys\priority. Pattern words use their declared infix or suffix templates: then, |, times, atLeast and atMost have one left and one right; optional is suffix with left/depth and no right. Each method requests the values it needs. The Pattern branch of | requires an actual Pattern; unrelated numeric/array behavior is preserved. A raw named Pattern structure is passed with @Pattern, while P/Q/R below denote already obtained ordinary Pattern pointer values. No branch is guessed from arbitrary object fields.

The operand forms then and Pattern | are binary. Longer expressions use chains such as P then Q then R or P | Q | R. An ordinary then/choice receiver can accept its declared sequence argument, including 0/1/N parts; zero and one retain the existing contracts. times/atLeast/atMost have a Pattern on the left and one count on the right; optional is suffix. The operator header never becomes variadic because neighboring atoms remain. Composition of two compound alternatives is `(P | Q) then (R | S)`.

| API group | Direct names |
| --- | --- |
| Primitive builders | `literal`, `element`, `oneOf`, `noneOf`, `within`, `satisfy` |
| Composition | `then`, `choice`, `repeated`, `atomic` |
| Captures/context | `capture`, `sameAs`, `ahead`, `notAhead`, `behind`, `notBehind`, `boundaryOf` |
| Ready patterns | `emptyPattern`, `neverPattern`, `anyElement`, `lineChar`, `lineBreak`, `asciiDigit`, `asciiLetter`, `asciiWord`, `asciiSpace`, `start`, `end`, `lineStart`, `lineEnd`, `wordBoundary` |
| Repetition values | `extendFirst`, `stopFirst`, `unbounded` |
| Source views | `arrayView`, `utf8Text`, `byteText` |
| Matching/search | `matchAt`, `wholeMatch`, `find`, `eachMatch`, `contains`, `matches`, `hasPrefix`, `hasSuffix` |
| Result access | `matchedSpan`, `matchedValue`, `captureSpans`, `lastCapture`, `captureValue`, `captureValues` |
| Profile-preserving production | `replaceFirst`, `replace`, `split` |

`then/choice` accept any suitable array through @, including []Pattern and Structure, without converting its kind. Empty sequence succeeds with zero consumption; empty choice never succeeds. `repeated` defaults to minimum 0, maximum `unbounded`, order `extendFirst`. Bounds are nonnegative and finite maximum is at least minimum. `unbounded` is a distinct ordinary setting value, not a negative counter. `stopFirst` tries stopping before another iteration at each permitted point; this is a local order of attempts, not a promise of the globally shortest result of a composite Pattern. Existing `some`, `none`, `repeat`, `lazy`, `record`, `guard`, and `match` retain their meanings. In particular, `lazy` remains a first-success-caching nullary callable wrapper.

### Whole-source and boundary predicates

All these operations accept a Pattern or an explicit compatible literal-source role. Text is never parsed as regex syntax. Positions use the selected source profile's units and valid boundaries; an Array element remains whole.

| Receiver | Result | Accepted match |
| --- | --- | --- |
| `wholeMatch(source; pattern)` | Maybe of Match | Begins at 0 and ends at source end |
| `matches(source; pattern)` | int 1/0 | The same whole-source condition |
| `hasPrefix(source; pattern)` | int 1/0 | Begins at 0; may end before source end |
| `hasSuffix(source; pattern)` | int 1/0 | Begins at any valid position and ends at source end |
| `contains(source; pattern)` | int 1/0 | May begin and end anywhere |

`hasSuffix` considers candidates at every relevant valid start, including overlapping starts and later alternatives at the same start. It cannot be defined as checking the last nonoverlapping `find`/`eachMatch` result. For source `ab`, pattern `literal("a") | "ab"` succeeds as a suffix: rejection of the earlier incomplete candidate must allow the later complete candidate. For `ababa` and literal `aba`, the candidate starting at 2 succeeds even though a nonoverlapping enumeration may have selected the match at 0. This does not undo a Pattern's explicit `atomic` restriction.

An empty Pattern is a valid prefix at 0 and suffix at the end; the same boundary rules apply to an empty source. `wholeMatch`/`matches` still require complete coverage. Anchors and lookaround see the original whole-source context: suffix testing does not reverse text or match a sliced substitute. A matching error propagates as an error, never false. Existing predicate termination and effect requirements remain unchanged.

### Candidate ordering, captures, and zero progress

Sequence explores continuation after each earlier candidate, backtracking when needed. `matchAt` selects the first candidate at its start; `wholeMatch` may reject an earlier incomplete candidate and accept a later complete one. `atomic(P)` retains only the first local success of P, without suppressing alternatives outside P.

Repeating an empty match can fulfill the finite minimum, but further zero-progress extension stops. Each capture belongs to its successful branch; failed attempts discard their capture changes. Repeated names keep history. Missing capture and present zero-length capture differ. `sameAs` compares the preceding captured range with the current range through `FxSequenceDifference` using both starts; its behavior is the explicitly extended, not purely regular, profile. Lookaround restores both outer cursor and capture journal; a matching error is never interpreted as negative-lookaround success.

`eachMatch` distinguishes a zero-length candidate from a nonempty candidate at the same start and does not skip the latter. It advances through valid source-unit positions and terminates, including at end of input. `emptyPattern` on `ab` yields positions 0, 1, 2; replacement with `-` yields `-a-b-`; splitting yields four parts including the two empty ends. Each returned Match keeps its own stable ranges and capture history. Replacement callbacks run once per selected match, and inserted units are not searched again. `replace` returns a fresh value assembled by the source profile without mutating source; `replaceFirst` keeps its one-match limit. Text retains its encoding and Array output retains the documented element/result requirement. These operations are independent of interval mutations `replaceRange` and `splice`.

`matchedSpan` returns a Span retaining its source view and `[begin,end)`.
`matchedValue` materializes the selected fragment through that source's profile:
text yields text, an Array view yields the corresponding Array. `captureSpans`
and `captureValues` preserve capture history; `lastCapture` and `captureValue`
return Maybe and distinguish absence from a present empty capture. The view and
prepared-source references retain identity and lifetime; no pointer into movable
backing is published. Materialization copies the outer selected fragment;
source-backed ranges themselves do not promise a snapshot.

### Source profiles, effects, and lifetime

Search takes an explicitly admitted source view. `arrayView` exposes whole typed elements without converting dense storage to reference arrays. The following text-specific rules apply to TextView. `utf8Text` counts Unicode scalar values, not bytes or grapheme clusters, and rejects malformed UTF-8 under the specified validation policy. `byteText` counts bytes and validates its substrate through the actual char layout. No locale, normalization, or case folding is implicit. ASCII classes are fixed; `lineBreak` treats CRLF as one logical separator and does not also match its LF independently.

Predicate callbacks used during candidate exploration must terminate and have no externally visible writes on which backtracking relies. The matcher modifies only its own attempt state. Builder arguments are evaluated once at construction, even for a subsequent repetition count of zero; matching is deferred. Replacement effects occur after selecting a match. Declared/system errors remain errors, not mismatch, false, None, or retry.

The public TextView retains the original source descriptor and explicit profile, not a cached units/offset index. Each public search, replacement or split operation prepares current units and offsets once; an `eachMatch` iterator retains that prepared context through suspension and completion. `Match.source` and `Span.source` preserve the original TextView identity, while their internal prepared context retains the index for the operation that produced them. New operations never overwrite an earlier result's prepared index.

The source must remain alive and unchanged during an operation, suspended iteration, and access to source-backed results. After completing those uses, the caller may mutate the source and reuse the same TextView in a new operation. That operation reads the current bytes, rebuilds scalar boundaries and validates the current encoding. This does not add a lifetime-wide immutability requirement, a source snapshot, or mutation detection during an active operation.

<a id="patterns-details"></a>
### Exact pattern contracts

`Pattern`, `RxPreparedSource`, `ArrayView`, `TextView`, `Match` and `Span` are ordinary structural requirements and values. Their complete TYPE requirements use the common TypeRef interner; they introduce no pattern-specific C object kind, extra Lmx fields, new pointer category or instruction language. A Pattern is an ordinary callable Structure with a real DATA/parent. Applying it to an input, a position and the current state of captures gives an ordered sequence of possible continuations; a continuation holds the new position and the capture journal of its path. This describes the observable contract: an implementation may enumerate the continuations with an ordinary iterator, keep explicit continuations or use prepared native code. Builders construct ready Pattern values: they match nothing, read no future input and never call the body of a supplied Pattern. A Pattern can be stored, passed, returned and assembled from run-time values; ordinary call and admission rules apply, and no statically fixed arity of the whole Pattern is required. A string in a Pattern position is accepted by the consumer's contract as a literal sequence, and an empty string is equivalent to `emptyPattern`; this is a decision of the consumer, not a P0 transformation or a regex grammar inside the string. A number alone means no character, range or repetition count: its meaning is set by the particular parameter of a receiver. A ready name such as `anyElement` is read as a value; it is not an implicit call without arguments. A `Match` holds at least `source`, `begin`, `end` and `captures`; `source` keeps the original view and its prepared source/profile with the rule for interpreting positions.

Pattern operators obtain their selected arguments under their own contracts; no PASS_ARGS_AS_IS field is present.

| Form | left | right | Meaning |
| --- | --- | --- | --- |
| `P then Q` | P | Q | Binary composition |
| `P then Q then R` | Result of first composition | R | Two binary applications |
| `P times 3` | P | 3 | Exact repetition |
| `P optional` | P | Not declared | Suffix optional pattern |

Variadic prefix spellings are removed. A multi-item group is one argument and is opened only by an explicitly declared consuming method. Whole named structures use explicit pointers, e.g. `then(patterns := @S)`; ordinary pointer-valued P remains a whole Pattern. `atomic(pattern := P)` requests that one Pattern and does not invoke its body. A complex count is grouped: `P times (n + 1)`.



`|` gets one new meaning, the ordered alternative of Patterns, used alike by `asciiLetter | asciiDigit` and `literal("cat") | "dog"`. Character classes are ordinary one-character Patterns; there is no separate branch that unites classes, removes coinciding paths or changes the error rules. When at least one logical argument of a `|` is a ready Pattern, every other one must be a Pattern or text accepted literally; an arbitrary Structure or a number does not become a Pattern. When there is no Pattern, the former contract of `|` holds, and an outer `wholeMatch` does not change the meaning of an operation already evaluated. An alternative of texts alone is written `literal("a") | "b"` or `choice(patterns := ("a" "b"))`. An LMX string is an array of type `[]char`, so `"a" then "b"` and `"a" times 3` have their meaning at once, without an initial Pattern marker and without touching `+` or `*`. Arithmetic `+`, `*` and the operations `&`, `-`, `~` get no Pattern meaning; there are no `or`, `and` or `xor` words. Sequence is `then`, look-ahead and look-behind have their explicit receivers, and a more complex set of characters is given by `satisfy` with an ordinary predicate. Logical `&&`, `||`, `!` and bitwise `&`, `^`, `~` keep their meanings.

`literal(value)` builds a Pattern for a block of source units. For a text
profile it decodes the retained text; for an Array profile it compares whole
typed elements. `element(value)` matches one complete value, including a nested
Array or a reference. Capturing the constructor argument happens once.
Domain-dependent literal compatibility is checked when the source is prepared
for matching; an explicitly typed text entry can preserve early []char admission
without a separate matching algorithm. Empty literal means successful zero
consumption, not None.

`oneOf(values)` and `noneOf(values)` use the common `FxKeyIndex` search and
`FxValueSame` equality after domain preparation. Their order and duplicate
members do not introduce alternative captures. Empty membership sets give
`neverPattern` and `anyElement`. Each successful class consumes one unit.
`within(first; last)` uses an explicitly selected ordered-value profile;
inclusive bounds and reversed-bound failure remain specified. The text profile
admits one decoded unit per bound and preserves the old numeric character
order. This contract is distinct from the numeric sequence constructor `range`.

`satisfy(predicate)` and `boundaryOf(predicate)` validate the real callable
signature at construction, without executing it: one admitted input and an
`int` result. This validation occurs even before an empty source is matched.
Each reached callback receives the actual whole typed element; the shared
predicate consumer checks its result. Incompatibility and callback failures
remain errors, not mismatch. The supplied predicate is pure and terminating
under the matching contract.

ASCII classes remain a text profile: `asciiDigit` is U+0030..U+0039,
`asciiLetter` is A..Z/a..z, `asciiWord` also includes digits and underscore,
and `asciiSpace` comprises SPACE, TAB, LF, CR, FF and VT. There is no locale
dependence. `anyElement` consumes one unit in any admitted source; `lineChar`,
`lineBreak` and line/word anchors retain their explicit text profile. CRLF is
one logical separator of two text units, with no independent match from its LF.
These domain rules do not create a second Pattern engine.

then(patterns := @S) and choice(patterns := @S) accept the ready named structural sequence S as one explicit pointer. An ordinary Array or pointer-valued variable can be supplied by value under its actual type. The method reads immediate parts, admitting a Pattern or an explicit literal-source role. A nested Pattern remains one part; no recursive method-local opening is introduced. LMX data in an Expression retain their group boundary; the Pattern method itself consumes parts under the stated contract. times n sets both bounds to n, atLeast n sets the lower bound, atMost n the range 0..n, optional 0..1; all use extendFirst. atomic receives its complete chosen Pattern under the ordinary contract.

`start` and `end` test the exact bounds of the whole input; a final line break is no exception for `end`. `lineStart` succeeds at the start of the input and right after a complete `lineBreak`; `lineEnd` succeeds at the end of the input and before the start of a complete `lineBreak`. Line anchors do not succeed between CR and LF. An empty line and the position after a final separator have both ordinary bounds. `wordBoundary` succeeds where the membership of the neighbouring units in `asciiWord` differs; outside the input counts as "not a word". It is a technical ASCII boundary, not a definition of a natural-language word. Another boundary is given by `boundaryOf(predicate := F)`: a pure terminating test of one unit sets membership. The receiver compares the results on the two sides of the position, takes the result outside the input as false without calling F, and does not try to prove by analysis that an arbitrary Pattern has one character.

At one start position every Pattern sets an order of candidates. `P | Q` considers the candidates of P before those of Q. `P then Q` considers, for the current candidate of P, the fitting continuations of Q; when they are exhausted, it returns for the next candidate of P. The order is kept under nesting. `extendFirst` tries one more iteration before stopping at each permitted point; `stopFirst` tries stopping before one more iteration. Stopping is forbidden before the minimum is reached, and continuing is forbidden at the maximum; inside the body its own order of alternatives is kept. This is a local order of search, not a global sorting by length or by the number of iterations: the alternatives `literal("aa") | "a"` may give one iteration `aa` before two iterations `a`, and neither the start position nor the order of the written alternatives is rearranged for a longer match. `emptyPattern times 3` succeeds, and `emptyPattern atLeast 0` creates no infinite chain: with `extendFirst` it makes one empty iteration, and with `stopFirst` it first offers zero iterations. When the body has other variants, backtracking keeps the possibility of trying them, and captures reflect exactly the chosen number of executed iterations. No rollback of the external graph follows from this: only the attempt's own data, the position and the capture journal, are discarded. The ordinary `retry` is not redefined and does not become a transaction.

`capture(name; pattern)` keeps the start position, runs `pattern` and adds its successful range to the history of the name. The name is an ordinary string compared by content; there is no global registry of captures. The history holds all completed captures of the successful path, repetitions included. Several occurrences of one explicit name add elements to one history, in the order of completion: an inner capture of the same name completes before the outer one. `sameAs(name)` consumes a range equal to the last completed capture of that name on the current path, using the shared two-start comparator in the selected source units. With no such capture it is an ordinary mismatch, and a later capture to the right does not count as already obtained. Captures neither write into the locals of the caller nor use them as a fallback source. `ahead(pattern := P)` tests that P has a result from the current start. `behind(pattern := P)` tests that P has a result ending exactly at the current position; its possible starts lie between 0 and that position, and no statically known width is required, although an optimization of fixed ranges is allowed. The negative forms succeed when there is no such result; the outer position does not change. Lookaround is a pure test: its inner captures are not published outward, while earlier captures can be read through `sameAs`. An error inside a test remains an error and never becomes a success of the negative form. Full compatibility with the capture behavior of Perl is not claimed.

`find` tries start positions from 0 to the length inclusive, selecting the least successful start and, within it, the first admissible candidate. `contains` tests the presence of a `find` result and `matches` the presence of a `wholeMatch` result; neither materializes capture text to obtain the Boolean. After a nonempty result `[s,e)`, `eachMatch` searches anew from e. After an empty result `[s,s)` it first tests the same start again, excluding every zero-length candidate: a nonempty candidate there is emitted, otherwise the start advances by one unit. At the end of the input the search completes after the last empty result. `eachMatch` need not emit every zero-length variant of one start again. The capture history of each emitted match starts anew. The iterator uses the ordinary `yield` and completion by `throw: Stop`; another declared exit remains an error. `replaceFirst` uses the first result of `find`, and `replace` the sequence of `eachMatch`; both return a new value assembled by the selected source profile and do not change the source. With no match the result equals the source by value; identity of the address is not promised. When a replacement callback fails, no partial result is returned, and the external effects of callbacks already made are not rolled back. The copying cursor of source fragments and the position of the next search are different values, so advancing after an empty match loses no source element between insertions. `split` uses the same order of non-overlapping separators. It produces the source-profile values between their intervals, excludes the separators and keeps empty fields, the outer ones included; captures of a separator are not added to the result, and the parts are fresh outer arrays admitted by the source profile. With no separator the result is one element, the whole input; an empty input with no separator gives one empty element. An empty input with `emptyPattern` has one empty separator and gives two outer empty fields. There are no implicit modes that remove outer empty fields, insert captures, search with overlap or limit the number of replacements.

`utf8Text(source)` makes an ordinary view of valid UTF-8. Its units and all public positions are Unicode scalar values, not UTF-16 code units and not graphemes; CRLF takes two units. The source stays the original `[]char` array of exact length: no terminating NUL is added, and an inner U+0000 is an ordinary character. `byteText(source)` reads every element as a byte with the value 0 to 255, whatever the signedness of C `char`; the byte profile requires an eight-bit byte substrate, and another machine profile does not silently get another range of values. Positions are counted in bytes. Text literals in a Pattern are interpreted in the same selected profile; ASCII examples are the same in both. Invalid UTF-8, surrogate encodings and invalid sequences included, fails with `PatternEncoding`; the decoder never inserts U+FFFD. Future Unicode properties require an explicitly supplied version of their tables and a described profile, and a change of those tables must not silently change the meaning of an already prepared Pattern. A builder keeps no temporary service references `left`/`right` to records of a finished activation. Numeric parameters are kept by value; references to Patterns, texts, capture names and sequences of parts are kept in the builder's own ordinary DATA with an admissible lifetime. Referenced dependencies stay alive and unchanged until the applications of the Pattern and the accesses to results that hold them complete; independent copies are made explicitly by the caller.

| Situation | Outcome |
| --- | --- |
| The Pattern does not fit, a missing `sameAs` capture included | No result or candidate |
| A successful empty match | A present result with equal bounds |
| A negative repetition count, a wrong arity, a reversed range | `PatternArgument` |
| Invalid encoding | `PatternEncoding` |
| A position outside 0 to length | `PatternPosition` |
| An incompatible callback, a wrong value in place of a Pattern | The ordinary LMX admission error |
| A declared exit of a callback | Ordinary propagation under its contract |
| Exhaustion of an applicable explicit resource limit | A separate limit error, never "not found" |

`PatternArgument`, `PatternEncoding` and `PatternPosition` are ordinary declared failures; no new exception channel is needed. Suppressing errors inside `notAhead` and `notBehind` is forbidden.

The main interface consumes ready Pattern values under its own VALUE contracts. A separate RAW Expression consumer may retain source and context and choose when to evaluate, without a template-wide mode flag. It does not change the Pattern contracts. No general linear-time guarantee is made for arbitrary extensions. Recursive rules, effectful predicates and custom transformations require their own exact callable contracts; the existence of sys\eval does not define those contracts automatically.

<a id="adapters"></a>
## 5. Callable adapters and exact signatures

A library publication keeps call and operand forms of an explicitly selected method. Same-named structures require indexed or qualified selection; actuals do not select an overload. Maybe, Result and sequences retain their chosen contracts, independent of physical Array layout. [Common operation contract](GENERIC_OPERATIONS.md).

The uploaded semantics' [adapter contract](LMX_semantics.en.md#adapter-observations) is retained. Type identity remains ordered input requirements plus result requirement; labels, defaults, receiving dynamic/required policies, and declared exits are additional call behavior, not invented type components. Named `Name :: DATA` and the type-token form remain interchangeable except for the specified existing relationship between named signatures and `call`.

Adapter construction must retain the source declaration policy and a positional projection. A prepared call represents actual presence and deferred places. Generated CODE must not eagerly read every `p0…pn` before entering its engine. Omitted source inputs retain their own computed defaults and context; captured prefixes are available to defaults that depend on them. Service fields use ordinary lexical declarations and explicit references. Receiving dynamic permission belongs to each actual user input, not to the generated transport. Calling a wrapper adds its documented call boundary; there is no promise of a hidden alias through every intervening frame.

`once` hits do not force unused omitted defaults. Passive trace events can describe present/deferred states without evaluating them. `guard/contract` read only the places their predicate/body needs. Memoization documents which accepted values its key observes, distinguishes omission from zero/nil, and does not cache failures. `uncurry` inspects the actual reached stage and performs exactly the number of calls specified by the flat contract, without fabricating intermediate `Ti -> @` signatures or calling a final callable result.

The LMX implementation keeps adapter algorithms in LMX and isolates access to the kernel's existing call-preparation phases. These bridges do not create a persistent environment, a new VM, or automatic native compilation. See [adapter implementation](patterns/LMX_Fn_Receivers/GENERIC_IMPLEMENTATION.md), [kernel boundaries](patterns/LMX_Fn_Receivers/KERNEL_REQUIREMENTS.md), and [acceptance](patterns/LMX_Fn_Receivers/tests/ACCEPTANCE.md).

<a id="acceptance"></a>
## 6. Acceptance and publication

The core-type scenarios, sequence scenarios, original pattern scenarios, and adapter A01–A20/B01–B11 requirements remain acceptance obligations for interpreter, native, and both transitions. Added cases cover the distinct `replaceRange`/`splice` results and both boundary predicates, including alternatives, overlap, empty boundaries, actual element profiles, and aliasing. They must be run against the actual kernel. This archive separately records source coverage, unresolved integration duties, and reproducible character counts. Neither a documentation link nor a matching source token is a runtime PASS.

Examples retain genuinely different algorithms from the uploaded archive; minor one-line alternatives become notes. Syntax migrations apply to retained algorithms too. A shorter candidate is eligible only when it preserves the complete scenario, fields, effects, failure behavior, and comparable library boundary. LMX usage calls direct core functions from the [common inventory](CORE_FUNCTIONS.md); control-language usage calls actual libraries or native facilities, not our comparison implementations. Implementation comparisons retain complete stated contracts on both sides and count shared dependencies separately. Code length is not a performance measurement.


<a id="strided-slice-profile"></a>
The strict three-argument interval profile remains strict. The new `slice(source; spec)` overload and suffix form use [normalized signed slice bounds](TERNARY_AND_SLICES.en.md#slice-contract) and the same selection traversal. Negative slice bounds are not negative scalar Array indices.

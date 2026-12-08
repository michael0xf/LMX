# LMX semantics: worked explanations

<a id="graph-records-and-execution"></a>
Written methods, operators, modifiers and expressions, including square-bracket contents, remain ordinary LMX graph Structures. They acquire their effects in the executing CODE/frame context under the selected method contract. Raw graph `\`/`[]` reads and writes use the ordinary Structure/Array rules without restrictions inferred merely from those semantic roles. Uninitialized and terminal primitive declarations instead refer directly to arena `{type value}` records; an uninitialized payload has zero bytes, not a numeric-zero value. All of that information remains reachable from the graph. [Representation and execution](LMX_semantics.en.md#pure-graph-and-execution).

**Current extension:** [types, universal sequences, generic patterns, and callable adapters](CORE_SEQUENCES_REGEX.en.md). The root specifications of this uploaded archive govern this edition; old contradictory spellings are superseded.

These worked explanations consolidate the accepted requirements through 2026-12-01. The
[semantics](LMX_semantics.en.md) and [grammar](LMX_grammar.en.md) define the language contracts.
Example results are required behavior, not claims of implementation tests.

## lmx links, pointers and Array storage

Pointers transparently support their target operations. Pointer assignment uses the existing conversion table and `satisfies`: an ordinary pointer RHS supplies its address, and a numeric RHS is an address candidate. For `@int: p`, `p := 16384` checks address 16384 against @int, not the int source value or pointee contents. Bare @ accepts numeric addresses; 0 passes ordinary address admission, so `p := 0` remains valid without a special assignment rule. Failure is not retried as pointee assignment. An Array RHS through a pointer-to-Array copies into existing target storage; to write a scalar target explicitly, use its dereferenced place. RHS is obtained once. [Full contract](LMX_semantics.en.md#pointer-assignment).

`lmx` is a distinct link type referring to the Array representing an LMX Structure. The link value is the target Structure's address, without a copied `parent/length/storage` header or extra indirection. `lmx: link @Model` is validated link initialization. `[]lmx` stores link values, `[]@` raw void-pointer addresses, and `[]int` ints. Bare or computed lmx-link retains its own group in Expression/actual processing; `@link` is an ordinary pointer with the same address value and different TYPE/translation. It addresses the target, not the link cell. Ordinary `@p` on a pointer variable still addresses that variable's cell. Pointer assignment uses `p := @link`. The directed lmx-to-`[]@` storage admission does not equate their types. [Link contract](LMX_semantics.en.md#lmx-link).

<a id="data-receiver-execution"></a>
## Preparation does not execute the program

All methods remain as written in the clean source graph. Computations, transformations, and acceptance of
method results happen exclusively in the namespace. Terminal primitive declarations use the direct
`{type value}` representation; this does not allow an arbitrary initializer to run during parsing or graph building.
Those leaves are part of the complete literal source graph, at the addresses referenced by Structure cells.
`for`, `if`, `merge`, `copy`, and `import` remain written structures just like other methods. Ordinary explicit
graph assignment can replace them; when executable edits need recompilation, the existing compile/endturn
restart boundary applies. There is no separate uneditable executable graph.

The complete program is this graph plus a binary of compiled native methods. In the clean graph, `parent` and
`length` follow logically from the written source relationships, and the rest is in the Lmx pointer array and its
referenced records. The normal stored header remains; no per-read source reconstruction is implied. R0 is an
ordinary compiled C method with a local pointer to its R0 graph. The interpreter also uses that binary R0.

A call's namespace holds its ordinary local values, descriptions/references, and selected places; it is not a
materialized copy of the source program. Neither entering a call nor taking the interpreted path creates a
working graph under another name. Explicit user `copy`/`merge` results remain ordinary program-requested values,
distinct from an automatic shadow representation of every execution.
Root declaration discovery uses the ordinary DATA/CODE and modifier contracts without scanning arbitrary nested branches or following arbitrary graph references. When the consumer needs fields supplied by `import`, `copy`, or `merge`, it processes that method's explicit CODE sources through the common namespace algorithm. Such specified consumption can execute a written source call; it does not become a general pass executing the DATA body or expanding methods in P0.

~~~lmx
mark()
int: y makeValue()
~~~

Preparation does not move `makeValue()` before `mark()`. The declaration executes when reached in CODE, or obtains
its value when the DATA contract demands it. A supplied actual suppresses the selected receiving place's
initializer. A declaration supplied as an argument is a DATA Structure: ordinary argument mapping supplies that
Structure without calling it, as explained [below](#declaration-arguments).
See [call frames](LMX_semantics.en.md#call-frame-20261115).

<a id="source-level-completion"></a>
## Reading indentation and return

P0 places each written form by its indentation and the common structural boundaries. A dedent to any established level completes the intervening blocks in both DATA and CODE. An explicit closing word or fence is optional, even after several nested levels. In a method body, if, else and a following return at the same indentation are siblings; the return executes after either branch.

A return in DATA describes the result contract. A return inside CODE performs the return from that callable:

```lmx
SquareData:
    int: x
    return: int
    square:
        return: x * x
```

The outer `return: int` describes the result, and the inner `return: x * x` produces it. Each occurrence has the role of its own written context. A headed form in CODE calls its target, so a return following that call at the same body level acts in the enclosing callable.

`end` is an ordinary source occurrence; its optional closing meaning is handled semantically. A fence of 3–80 dashes remains an explicit boundary. Blank lines, paired delimiters and protected text retain their own structural rules. See the [complete positive example](LMX_semantics.en.md#completion-semantics) and [parser boundary](LMX_grammar.en.md#parser-semantic-boundary).

<a id="blank-line-blocks"></a>
## Blank lines are full block boundaries

A blank physical line outside shielded content completes the current syntax block to the current document root,
using the same P0 mechanism as other structural boundaries. It acts at virtual level −1; its indentation is
irrelevant. It creates no field, anonymous Structure, executable instruction, or return.

~~~lmx
First:
    Child:
        int: value 1

Second:
    int: value 2
~~~

First and Second are siblings. Within either continuing block, use consecutive nonblank lines; an indented line
after a blank cannot resume the closed body. A line containing a comment or level dots is not blank. Blank lines
inside a permitted literal or raw comment remain its contents. An unmatched internal paired delimiter causes an
error at the boundary; a blank line cannot supply its missing closer. Inside Mix, this closes only the local
document block and does not replace the enclosing Mix brace. EOF closes the last ordinary block without an extra
trailer. These are recognition/round-trip expectations, not a claim that a parser rewrite or runtime test has
already been performed. See [grammar §15](LMX_grammar.en.md#levels).

<a id="admission-stages"></a>
## Admission and build checks

The flat formal `[]int: a` admits a `[2][3]int` matrix, and `length(a)` is 6. See [the direction of type admission](LMX_semantics.en.md#admission) and [the converse example](ARRAY_STORAGE.en.md#array-admission).

| Stage or execution path | What happens |
|---|---|
| Compiling a call with a statically known candidate | Applicable interface requirements are checked without executing the candidate body, initializers, or `test`. |
| Build/test phase, interpreted on the graph being accepted, after the clean graph and L1/C and before machine compilation | Checks reached through the ordinary build/test method contracts execute; their checkers may call candidates. This is not recursive discovery of every nested DATA test. |
| Reached interpreted call | The interpreter invokes standard `satisfies` for admission, including the checks required at that receiving site. The result is cached and reused within its applicability. |
| Prepared native call | An established match is reused within its scope. For `dynamic: x`, native L3 checks a use's type requirement if it depends on the received value. For both transfers and operations on `dynamic: x`, the interpreter at both levels and native L3 use the same checked `sys` method wrapper with `satisfies` and `throws`. Native L2 calls the method core without that wrapper, uses the value's actual tag, and executes subsequent `satisfies` only when explicitly called in user code. Required actual-value conversion checks retain their contract. |
| Explicit `satisfies` | The written operation executes in both native and interpreted code. |
| First required check returns `0` | That admission stops immediately; its remaining checks do not execute. |

`satisfies` checks used fields at every nesting level explicitly accessed by Consumer and primitive compatibility under the actor's conversion table. If `test` is specified, it executes `test` — the analytical part of typing. The `satisfies` result, including executed `test` checks, is cached; results established during compilation are already in the cache. The interpreter and native L3 perform maximal checks at reached operations. Compiled L2 does not automatically call `satisfies` again.

`sys\check`, `sys\checkL3`, and `sys\translate` do not execute application code or tests; `sys\compile` includes an explicit build/test phase without launching the graph's application entry. See [interface checking and test](LMX_semantics.en.md#admission).

The common kernel maintains a separate table of completed directed TYPE-pair checks. Stable full
requirements reuse their completed result under the applicable type/conversion context, including
between calls. This does not preserve a concrete field/namespace map or replace value-dependent,
range, lifetime, or access checks. An in-progress recursive pair is not a completed positive result.

<a id="callable-description"></a>
## Input description and composition

For a selected executable Structure C, the actual `parent(C)` supplies DATA. Explicit actuals are separate material;
`call(@A @C)` passes A as arguments and executes C itself. Code locals belong to the activation namespace.
A reference to C stored in another container does not reparent C.

copy transfers stored slot addresses, while merge deeply copies its composed graph with one internal-reference/parent map. Both supply result fields under the surrounding contract. The receiving DATA context accepts these
through its namespace; it is neither an implicit source nor an extra model. The source method remains in the
graph. A named signature is declared as `name :: data` and checked by ordered input types and result, while an
ordinary structural model matches only used fields, by name. See
[signatures](#fn-signature), [field streams](#field-streams), and [structural calls](#call-receivers).

<a id="receiver-arities"></a>
## Place and value with `int` and `@`

A place is declared by a method form enumerating its arguments. These are
separate examples, not consecutive statements in one program:

```lmx
int: x         # int place without an initial value
int: x 5       # int with value 5

@: ptr         # void reference without an initial address
@: ptr 0       # void reference with an explicit null address
@: ptr @myModel       # void pointer to the Structure myModel
@Model: ptr @myModel  # same target, with the Model requirement in the head
```

Typed requirements are written before the colon. These are again independent examples; the two Model initializer positions refer to the existing Model value, preserving its identity:

```lmx
@Model: p
@int: left

[]Model: arr
[]int: values

[]Model: arr [@Model @Model]
[]Model: [@Model @Model]

[]int: values [1 2 3]
[]int: [1 2 3]
```

A square initializer is valid for both named and anonymous arrays. The anonymous forms yield one array without inventing a variable name; an Array declaration without an initializer still constructs its instance descriptor; a pointer declaration may instead retain typed absence. The requirement, including compositions such as `[]@int`, `@[]int`, `[][]int` and `@@int`, stays in the complete left head. In the two examples with `myModel`, `ptr` names the declared place. The value `@myModel` supplies the pointer target and the head determines the declared type. See the [eight positive forms and complete composition matrix](TYPE_DECLARATION_FORMS.md).


<a id="sized-array-declarations"></a>
### Explicit axis sizes and an optional declaration name

The element type may be omitted: `[](3)` is a complete void Array TYPE
with three unspecified axes, while `[]([2 3])` fixes extents 2 and 3 without
an element requirement. `[](3)int` adds int. The group is a rank or an extent
vector even with no following base; it is never a base model. `[](3): volume`
creates a dynamic instance descriptor; missing axis sizes are not guessed.
For an untyped Array `[]`, the implied element size is `sizeof(unsigned char)`: one C byte. Arbitrary flat data can be copied into it bytewise. Length and allocation follow the ordinary Array rules.
Void does not mean the reference-Array requirement `[]@`.
[Complete forms](TYPE_DECLARATION_FORMS.md#omitted-array-element-type).

These independent declarations produce the same ordered payload, with distinct written type requirements:

```lmx
[][3]int: var [1 2 3    4 5 6]
[][]int: var [1 2 3;    4 5 6]
[][]int: var [[1 2 3]  [4 5 6]]
[][3]int: var [1 2 3
              4 5 6]
```

These examples produce the same ordered flat payload, but their complete
left requirements are different: `[][3]int` retains width 3 and derives the
other extent as `6 / 3`, whereas `[][]int` leaves both sizes unspecified.
Explicit row boundaries validate rectangular input and flatten it; they do not
become persistent shape metadata or specialize TYPE. To retain shape `[2,3]`
write `[2][3]int`. `[][]int` and `[](2)int` are the same normalized type, while
`[2][3]int` and `[3][2]int` are different types even at the same total length.
An ordinary newline within the bounded initializer is whitespace: it adds no
row or declaration boundary. Omitting the name yields an anonymous initialized
value of the same written requirement. An omitted initializer still creates the
instance descriptor: incomplete sizes select dynamic storage; fully specified
axis lengths allocate fixed storage immediately. Primitive elements need not
thereby receive initialized values.

A flat initializer is valid even when several axes remain unspecified:
`[][]int: [1 2 3 4 5 6]` stores six elements without guessing `[2,3]` or `[3,2]`.
Only an operation requiring undetermined axes diagnoses missing shape; flat
operations remain available. One unknown axis is derivable from length divided
exactly by the positive product of specified axes. `[][3]int: [1 2 3 4 5]`
is invalid, as are contradictory explicit rows, violated written extents and
negative or noninteger extent results. No zero padding or truncation repairs
such a mismatch. `[0][]int: []` and `[][0]int: []` are valid incomplete zero
shapes: the other extent is not guessed. `[2][0]int: []` is fully specified.
See [shape consumption](ARRAY_STORAGE.en.md#shape-inference).

```lmx
[][N]int: [1 2 3 4 5 6]
[2][5]int: [[1 2 3 4 5] [1 2 3 4 5]]
[2][5]Struct: [[a b c d e] [e d c b a]]
[2]Struct: [a b]
[2]Struct: var [a b]
[]Struct: var [a b]
```

Struct denotes the element requirement; a through e are admitted existing
values. `[2]Struct` means “Array of Struct of length 2”; its anonymous initializer
creates that value, while the NAME form initializes var. `[]Struct` retains an
unspecified length. `[2]Struct: var` without an initializer immediately creates a fixed descriptor and storage for two elements, with no capacity; the element values need not yet be initialized.

N may be a full ordinary expression, for example `[][width + 1]int` or
`[rows()][cols()]int`; the complete content of `[...]` uses the common parser.
The extent itself has VALUE role inside the outer TYPE requirement:
`[][sizes[axis]]int` uses an ordinary index, and `[][length(row)]int` uses an
ordinary call. Neither inner form adds an Array axis. The TYPE consumer obtains
each written result once in order. An extent is
nonnegative; negative, noninteger or absent results are errors. Actual rows
must match the required sizes. No zero padding or truncation repairs a mismatch,
and no factorization guesses several missing dimensions from a flat length.

The similar-looking assignment has a different consuming role:

```lmx
Struct[2]:= [a b]
```

This is `Struct[2] := [a b]`: write to the third element of an existing indexed
value. The atomic `:=` never declares a sized type. Here Struct is consumed as
an indexed value; in the earlier declarations it is consumed as a full TYPE
requirement. Role selection precedes evaluation, without trial index execution.

`[N]T` contributes one axis of size N; `[](N)T` contributes N unspecified
axes; `@(N)T` contributes N pointer levels. Rank and pointer-depth counts remain
positive, while an extent may be zero. Canonical normalization stores the full
left requirement in a shared immutable system TYPE Structure. Equal requirements
reuse its TypeRef; initializer lengths/rows, variable names and reserve are not
part of type identity. Known extents come from that description; a single missing
extent can be derived from current length only when unique. There is no hidden
per-instance shape entry, and the original initializer is not runtime metadata.
A fixed Array has no capacity. A dynamic Array may omit its separate reserve
entry when capacity equals length; otherwise only that optional entry is needed.
Reserve never changes TYPE. Generic admission does not
retag a value or discard its full original requirement. Size-changing operations
respect written bounds. Checks of current access geometry or bounds do not
permit narrowing admission when the actual type does not establish the
receiving size requirement. See [canonical types](ARRAY_STORAGE.en.md#array-profiles) and
[representation](ARRAY_STORAGE.en.md#side-metadata).

These are documentation examples; production parser/translator/runtime acceptance is **NOT_RUN**.

A declaration establishes a new place. When CODE executes two distinct variable declarations with the same name at one level, the second is rejected whether or not it supplies a candidate. Use `:=` to update an existing place. Reexecution of one source declaration in a loop/call remains ordinary execution. Same-named ordinary Structure definitions remain distinct indexed occurrences. A form with the place in an outer head, such as `x: int: 5`, does not declare int x: in DATA it declares an ordinary Structure x, and in CODE it calls x. [Declarations](LMX_semantics.en.md#receiver-args-only).

For `int: x` without a value, the graph leaf is only the TypeRef of `uninit:int`:
`sizeof(value) = 0`. There is no hidden int cell, inner int record, or reserved
payload waiting for its first assignment. The executing call can initialize its
own local x without changing that source leaf. A write into the clean graph
`S\x := 5` into such a leaf is impossible: there is no value place, and the translator and the interpreter reject it.
With `int: x -1` the write `S\x := 0` is possible. The same
distinction applies to other types admitting absence, including pointers. Array declarations always create a descriptor in value; `uninit:Array` does not exist. Absence is not a zero value. [Semantics: zero-payload `uninit`](LMX_semantics.en.md#uninit-zero-payload).

<a id="header-receivers"></a>
## Header and service tables

Lmx's flat header contains parent/length/storage. Here `S` is an array value or an existing reference to a Structure. `parent(S)`, `length(S)`, and `sys\storage(S)`
load these fields directly. `sys\native(S)` returns the native descriptor of variants from the table
`{Structure address → descriptor}`,
or 0; for a dynamic Array `sys\capacity(S)` returns length when no reserve entry exists, or reads that entry. Fixed Arrays have no capacity and this query is inapplicable. All five no-argument forms
select the data of the current call; code requires an explicit argument. Reading neither compiles nor invokes native.
`sys\changeParent(@Struct, @Parent)` changes the `parent` field. The `moveField` method moves an already named Structure in the lexical tree, preserving its name; no new name-table entry is needed ([norm](LMX_semantics.en.md#system-change-parent)).

A system method obtains a name from a known address. The reverse direction requires a search: names may repeat, and the graph catalogue prepared during compilation records their occurrences in the database. The store `struct[5] := @newField` only changes the selected element; use `sys\changeParent` for a parent-only change or `moveField` for the complete move. [Names and field moves](LMX_semantics.en.md#field-name-keys).

These resolved methods retain their contracts in DATA and CODE; merely storing or inspecting a source form does not execute it ([context invariance](LMX_semantics.en.md#receiver-context-invariance)).
For example, the path `D\length` (`D` is the data Structure) selects a user field while `length()` reads the length
of the call's data. The parameters of `call` are named `args` and `code`; node keeps its existing meaning.

An lmx-link refers to a Structure and can supply its wider raw `[]@` storage view, without equating link and pointer TYPEs. The reverse is not an implicit narrowing. Ordinary `[]T` stores T directly, and `[]@` permits raw pointer addresses without promising arena records. Shared length/capacity machinery does not make their types interchangeable. An ordinary Array's canonical TypeRef follows its complete declared requirement, including rank and explicit extents. `[]int` with length two and three has the same type; `[][]int` equals `[](2)int`, while `[2][3]int` differs from `[3][2]int`. An lmx variable never receives a fresh copy of the target's header on assignment.

`sys\resize(S,n)` is a separate dynamic-size operation respecting the original TYPE and its explicit axis constraints; `sys\reserve(S,n)` changes dynamic reserve only. Fully specified axis lengths, including zero, select fixed storage immediately: its size is immutable and it has no capacity. Any missing length selects dynamic storage, with reserve proportional to the written axes and no prescribed numerical multiplier. Only a dynamic Array may omit its reserve entry at capacity=length; its query then returns length. Dynamic resize may move storage while preserving descriptor identity and TypeRef. Ordinary Array assignment instead copies elements into the existing storage after exact-shape validation and snapshotting; it changes none of descriptor, parent, TypeRef, length or storage pointer.

`sys\typeof(arr)` returns a reference to the canonical system TYPE Structure,
not an int. A saved TypeRef remains immutable; reserve and admitted resize leave
fresh queries equal to that saved reference. Passing through a generic requirement
does not retag the target. Rebinding a pointer to a different target changes what a fresh target query selects, without changing an old type description. Array value assignment keeps the original destination descriptor and TypeRef. Ordinary directed
compatibility remains distinct from identity of TypeRefs. Address and reference-
place queries retain their own contract without recursive dereferencing.

A negative Array index is invalid; backward address offsets use a pointer. L3
and interpreted L2 reduce a full adjacent coordinate chain to one linear index
and check the final element; native L2 adds no automatic check. Dimensions needed
for coordinate access come only from TYPE plus current length, when uniquely
derivable. Missing required dimensions cause the reached operation's diagnostic,
not a blanket constructor error. An L3 element reference holds the Array descriptor
and index, not storage. A raw L2 address is not repaired after storage moves.
[Complete contract](LMX_semantics.en.md#array-capacity).

<a id="get-descriptor"></a>
## Header-field addresses and the shared type descriptor

For an ordinary Array/Structure value S, `sys\descriptor(S)` returns an ordinary Structure of three actual parent/length/storage field addresses:
Lmx **, size_t *, void **. Omitting the argument selects the data of the current call, including inside control bodies.
This value-overload result covers the primary header only; it exposes neither native call data,
shared type/shape metadata nor an optional reserve entry. Reading it does not
allocate a secondary descriptor. A direct length write must still preserve fixed-size invariants or dynamic capacity and the written type constraints.

With d = `sys\descriptor(S)`, `\(d\length) := n` directly changes S's length; `d\length := p` changes
the pointer in d itself. The first example does not allocate storage; `sys\resize` performs a consistent
resize. There is no header copy, proxy, write-back, or special assignment.

Ordinary typed dereferences and paths permit reference/function-pointer writes; restricting changes
to a bare Structure name does not restrict a path. Pointer depth and array rank are arbitrary finite
values; address lifetime remains ordinary. [Exact form](L2_spec_en.md#get-descriptor).


<a id="get-type-descriptor"></a>
### The shared system descriptor of a type

`typeof` and `sys\typeof` return **TypeRef**: an ordinary reference to the
canonical immutable system Structure describing the complete type. Consequently,
`sys\descriptor(sys\typeof(obj))` returns that same system Structure; there is
no integer-code lookup or additional description allocation.

| Argument | Result of the existing `sys\descriptor` method |
| --- | --- |
| Canonical system TYPE Structure selected by TypeRef | The same canonical immutable Structure. This more specific contract has priority over ordinary Structure handling. |
| Ordinary Array/Structure value S | The existing Structure of three actual primary-field addresses. |
| Omitted argument | The existing current-DATA value contract. |

This priority follows the canonical system TYPE contract, not a user field name,
apparent field layout or capitalization. An arbitrary integer is not accepted as
a TypeRef. A user Structure that resembles a type description is not silently
promoted to this branch.

```lmx
[]int: obj [1 2 3]
@: savedType sys\typeof(obj)
@: valueFields sys\descriptor(obj)
@: typeInfo sys\descriptor(savedType)
@: currentTypeInfo sys\descriptor(sys\typeof(obj))
@: primitiveTypeInfo sys\descriptor(int)
```

Here `obj` is a typed array value. `savedType` already refers to its type
description; `typeInfo` retains that identity. The description exposes primitive
or element storage, rank and the axis constraints written in the normalized
TYPE and compatibility relationships.
Unspecified axes stay unspecified. Neither inspecting a type nor observing
initializer rows manufactures per-object shape metadata.

`sys\capacity(obj)` reads a dynamic Array's optional reserve entry or returns its length if that entry is absent. Fixed Arrays have no capacity. Every Array has its primary descriptor in value. Every mentioned Array TYPE has a shared canonical description, including the target TYPE behind `@[]int`; pointer-only declarations and TYPE inspection do not create an Array instance or execute an initializer.

A saved TypeRef and its canonical description remain immutable. Reserve or an
admitted resize does not change the Array's type, so fresh and saved queries
agree. Rebinding a pointer to another target or explicitly replacing a graph fragment selects
the new value on a fresh query and does not mutate the old description. Address
and reference-place queries retain their own contract; this is no universal
recursive dereference rule. System TYPE Structures themselves have a finite
bootstrapped meta-description: `typeof(typeof(obj))` uses ordinary graph links,
including permitted cycles, without an infinite tower of allocations. See
[the complete TYPE-descriptor contract](ARRAY_STORAGE.en.md#type-descriptor).

<a id="system-indexof"></a>
## A field's index

`sys\indexof(field parent)` returns the physical index of the unique occurrence of `field` among
the immediate elements of Structure `parent`. An absent field or multiple occurrences of the same
reference produce an error under the ordinary failure rules.

`sys\indexof(field index parent)` selects occurrence `index` of that same reference, counted from zero,
and returns its physical index in `parent`. A missing selected occurrence is an error.
The occurrence number and returned index differ: when a reference occurs at positions 2 and 5,
`index = 1` returns 5. Both forms receive `parent` explicitly; there is no zero-argument form.

Lookup uses the field's identity/reference, not an equal name or primitive value. It follows neither
nested Structures nor graph references. Structure and `Array<@>` use one mechanism for reading immediate
elements. Reuse existing addressing; no reverse-index table or per-write maintenance is needed.

<a id="callable-admission"></a>
## What the callable interface check proves

`satisfies` checks an ordinary structural model's used fields at every nesting level explicitly accessed by Consumer and primitive compatibility under the conversion table. If Consumer calls `lookup`, the requirements of that call are checked.

A named signature requirement instead compares the number and ordered LMX types of the callable's explicit inputs and its
result description. Parameter names, initializer values, and method-body trees are not comparison keys. Defaults,
required inputs, and throws still belong to the actual candidate and govern each concrete call.

For a used call interface, contracts with inputs (int: x; int: y 5) and (int: x) both permit `f(1)`, but the written
call `f(1, y := 25)` requires the former. The written call sets the requirements. If the receiving expression specifies `test`, it executes after interface checking.
See [admission](LMX_semantics.en.md#admission) and [named signatures](#fn-signature).

<a id="method-pointer"></a>
## A method name and a pointer to it

`myFunc()` calls the selected method. `@: ptr @myFunc` declares a whole method pointer; `ptr()` calls it. Assign another compatible target with `ptr := @otherFunc`. Executing a second distinct `@: ptr ...` at that level in CODE raises a duplicate-declaration error. A bare myFunc is an lmx link and follows common expression processing; explicit `@myFunc` passes it whole. For an ordinary pointer variable, `@ptr` instead addresses its selected logical cell and must not be substituted for reading an already stored pointer. `(@...)` creates no hidden lifetime extension.

<a id="native-structures"></a>
## Native and interpreter frames

The rules below consolidate the [binding and callable norm](LMX_semantics.en.md#binding-places),
including the named positional signature clarification. The interpreter, native paths, and their bridges must preserve the
same logical places and effects. Documentation examples specify acceptance behavior; they do not establish which
parts a particular repository build already implements.

<a id="call-receivers"></a>
<a id="structural-call"></a>
### Structural call: `call`, `C()` and `C(args)`

Select one target C by name/path and explicit occurrence index when needed.
Its actual `parent(C)` alone supplies DATA and the result description.

| Form | Executed | Actual material | DATA |
| --- | --- | --- | --- |
| `call(@C)` | C | None | `parent(C)` |
| `call(@A @C)` | C | A's supplied arguments | `parent(C)` |
| `C()` | C | Empty sequence | `parent(C)` |
| `C(args)` | C | Written actual sequence | `parent(C)` |

A and C here name known Structures, passed whole by address. A pointer variable
already holding a target address is passed by its stored value, without another
`@`. The method formals retain their names args and code and requiredness:
`call(code := @C)` or `call(args := @A, code := @C)` supplies the corresponding
resolved form. No whole/expanded candidate search selects a declaration.

Prepare C's ordered DATA places, then fill them with the one actual sequence.
Common grouping preserves each Expression and each data link within its own
region, including a computed result. When evaluating an Expression, the runtime removes single-element wrappers: `(((1)))` → `1`, `(((1 2 3)))` → `(1 2 3)`. The graph retains all Structures as written; nothing is unwrapped in it. Empty and multi-field groups remain single occurrences. A demanded
argument executes once under the consumer's value/place/raw contract.
The call does not execute unused defaults. Active DATA is reused under its
established rule; CODE state remains local to each call.

`NewContainer: ExistingCode` stores a link and leaves ExistingCode's parent
unchanged. Copy also retains that original target and parent. Merge instead
constructs the used graph with corresponding copied DATA/code relationships
through one map. A different existing target parent may be changed explicitly
through the separate system operation. Merely placing a copied pointer
in another container does not make that container the method's DATA. Ordinary
calls, pointer calls, call, test and converters use one execution mechanism.
[Full call contract](LMX_semantics.en.md#call-receivers).

<a id="data-name-and-explicit-path"></a>
**A bare name and an explicit path to the same Structure**

Lexical visibility determines which Structure a name finds. The selected target's actual parent determines its DATA and result contract. A modifier can preserve a declaration's visibility while remaining a physical node in the graph.

```lmx
@: D (
    return: int
    const:
        Inner(return: 7)
    end: const
    Call(return: Inner())
)
int: a 0
a := D\Call()
send: exit(exit_code: a; stdout: ""; stderr: "")
return
```

This version cannot obtain a result from `Inner()`. Inner's parent is the `const` record, which has no result description. The result-consuming call is rejected before Inner executes. The `return: int` in D describes Call, a direct child of D; it does not describe Inner through the intervening const node. Finding Inner by its bare name does not change that parent.

Now replace only the declaration of D, keeping the lines from `int: a 0` through `return`:

```lmx
@: D (
    return: int
    Inner(return: 7)
    Call(return: Inner())
)
```

Without const, Inner is a direct child of D. Its actual DATA now contains `return: int`, so `Inner()` yields 7, a becomes 7, and the program sends exit code 7.

In the version with const, consuming a result inside Call has these outcomes, assuming D resolves to the original Structure:

| Expression inside Call | Outcome |
| --- | --- |
| `Inner()` | The visible name finds Inner, but result admission fails: its parent const has no result description. |
| `D\Inner()` | Field selection fails: D has no direct Inner field. |
| `D\const\Inner()` | The path finds the same Inner; result admission fails for the same missing result description. |
| A pointer call to that Inner, or `call(@D\const\Inner)` | The target still has const as its parent; consuming a result fails. |

The same outcomes apply to a result consumed in R0. In `call(args code)` the arguments fill inputs declared in `parent(code)`.

A Structure declaration already binds its name permanently in the frame. When an explicit `D\const\Inner` path accesses the graph, frame modifiers do not apply. Each step selects a physical field, and writes obey the selected slot's ordinary type and storage rules. [DATA declarations and physical paths](LMX_semantics.en.md#data-root-declaration-execution).

<a id="graph-field-occurrences"></a>
### Repeated graph occurrences and call validation

```lmx
@: S (
    int: field 10
    7
    int: field 20
    7
)
size_t: i 1
int: selected S\[i]field
```

`S` retains both `field` records and both `7` literals. `S\[0]field` gives 10, and `S\[i]field` gives 20 when `i = 1`. In `S\[choose()]field` any call to `choose()` returning `size_t` is valid as the index. The grammar builds the graph and the direct path reads the selected record. If these two variable declarations appear at one level in executing CODE, the second is an error.

```lmx
@: D (
    return: int
    int: v 1
    int: v 2
    Run(return: v)
)
int: result D\Run()
```

Here `parent(Run) = D`. The call `D\Run()` fails to compile because its DATA declares the variable `v` twice at one level. Changing the call to `D\Run(v := 5)` gives the same error before the argument is bound or the body runs. Without the call the two fields are accessible through `D\[0]v` and `D\[1]v`. A different method that does not use `D` can compile with both records present. [Declaration levels](LMX_semantics.en.md#shadowing-levels)


<a id="root-entry"></a>
R0 is a procedural entry without DATA and without user arguments. It receives no artificial D = C binding,
empty service Structure, or special field data. Its executable declarations and ordinary accessible references
remain available; runtime launch parameters are not user actuals.
See [R0](LMX_semantics.en.md#root-entry).

Startup always executes the root as an ordinary L3 Thread, without DATA or user actuals. CODE locals and calls use the common execution mechanism. A parent stub with values to deliver may send the root an ordinary Message. There is no alternate host-selected Main or library-body entry. A published test invocation such as `Example\run()` is an ordinary later call by already running root code or a reached message handler; DATA fragments and dependencies are not replacement entries. See [root startup and observations](LMX_semantics.en.md#source-entry-profiles). If `child` holds a reference to an immediate child of the root, `parent(child)` returns a reference to the root. Without such a reference the norm defines no universal source-level R0 self-name; zero-argument DATA queries and lexical `node` do not supply one ([root reference boundary](LMX_semantics.en.md#root-reference-boundary)).

<a id="removed-builtins"></a>
Removed built-in meanings are the special data name, a separate call-DATA parameter, fncall, sub, and executable
fn. The former named signature method is also removed: `Name :: DATA` replaces it without a public `fn` alias. The word data can still be an ordinary user name or a role description. Reserved node remains the lexical
operator: `node\x` starts in the lexical space above the selected method and stays fixed throughout its activation,
including nested control bodies. It is not a general synonym for `parent(C)`, the current namespace, or the recipient
of a copied field stream. Use an ordinary explicit path such as `D\x` when that is the intended graph source.
See [names and paths](LMX_semantics.en.md#fields).

<a id="fn-signature"></a>
### Named signatures and ordinary templates

`Name :: DATA` is an ordinary expression-operand application. Its left occurrence is the declaration identifier, consumed without reading an existing value; its DATA-template form has one complete right DATA Structure. The declaration inspects that template's fields to describe the signature, without unwrapping the operand argument vector or executing nested forms. A ready signature is consumed through its established profile, and a producer follows ordinary CODE Expression semantics under the [method contract](LMX_semantics.en.md#signature-description-consumption); obtaining a descriptor does not execute a template's initializers.

`Name :: A B` has two right arguments; `Name :: (A B)` has one whole right Structure. The signature contract consumes one DATA description through the common immediate-field reader; [structural grouping](LMX_semantics.en.md#expression-structural-grouping) does not recursively flatten it. `::` opens no extra Frame and creates no automatic `end: Name` target. It introduces a constant signature name and creates no executable body or native entry. `return` describes the result and is not an input; omitting it describes a procedure. The term signature match below retains its positional compatibility meaning, not a public method named `fn`.

~~~lmx
SumSignature :: (int: a; int: b; return: int)

SumContext:
    int: lhs
    int: rhs
    return: int
    sum:
        return: lhs + rhs

@SumSignature: sumPtr @SumContext\sum
~~~

The typed head `@SumSignature` supplies the requirement; its two fields are the reference name
and actual candidate. In `@: p @Model`, `@` declares `p` as a void pointer to the value `Model` itself.
The typed head checks the already selected implementation; it does not search for a different target by signature.

The candidate's DATA is still SumContext. Signature matching compares two int input positions and an int result, so lhs/rhs
may differ from the signature's a/b. A call through the typed reference uses its public labels:

~~~lmx
sumPtr(b := 3, a := 2)
SumContext\sum(rhs := 3, lhs := 2)
~~~

Both return 5. The first maps b → position 2 → rhs and a → position 1 → lhs. Each RHS is evaluated once in written
order, so a call that supplies effectful b before a keeps that effect order. Naming at the current formal position
keeps the positional counter enabled; naming out of position disables it, after which all actuals must be named.
The map does not rename the candidate or give its own formal names a second public alias.

For mixed types, order matters:

~~~lmx
SelectSignature :: (int: count; []char: text; return: int)
~~~

A candidate with inputs int then `Array<char>` can match even with different names. A candidate with `Array<char>`
then int fails signature match even if its names match count/text and a direct named call could supply them in reverse.
Optional inputs, including computed-type `dynamic: x` in actual DATA, still occupy signature positions. Hidden native arguments, names external to actual DATA/CODE, and code locals do
not add formal positions. The computed type stays associated with its source declaration; it is not replaced by `@`. Candidate defaults, required, throws, and hidden binding use the candidate's real declarations and names;
defaults written in a signature template are neither compared as values nor copied into the candidate.

The contrast with an ordinary minimal model is explicit:

~~~lmx
PrioritiesTemplate:
    []char: name
    return: int

PrioritySignature :: @PrioritiesTemplate

PriorityProvider:
    []char: query
    return: int
    lookup:
        return: sys\priority(query)

@PrioritySignature: priorityCall @PriorityProvider\lookup
~~~

PrioritySignature accepts lookup by its one `Array<char>` input and int result. In executable context, `priorityCall(name := "+")` maps name to the candidate's query. Ordinary `satisfies` with PrioritiesTemplate matches used fields by name. If the receiving expression uses `name`, PriorityProvider's `query` does not meet that requirement even though lookup's signature matches. When Consumer explicitly calls lookup, the requirements of that call are checked at every accessed nesting level. The template does not replace the selected method's parent.

A structural result is described normally inside return, for example:

~~~lmx
PairData:
    int: count
    return:
        int: x
        int: y

PairSignature :: @PairData
~~~

In `PairSignature :: @PairData`, the left occurrence is the declaration identifier and the single right occurrence is the whole DATA template. `@PairData` passes the address. A declaration group and primitive types in a signature expression are written directly, as in `f :: int -> (int int)`. The DATA reader extracts frame-variable requirements without executing initializers; there is no alternative whole/expanded candidate search.
[Full contract](LMX_semantics.en.md#fn-signature).

<a id="return-in-data"></a>
The result is described by the field `return` in data: `return: int` or a nested block. This declaration assigns
nothing and is not a shared mutable cell of recursive activations. In code `return` is the return method: `return`
without a value is preserved, `return: value` passes the result to where it is described, and reaching the end of the
code does not create a `return`. Both `call` and an ordinary Structure call may return a value; the former ban "a
Structure launch has no result" is lifted together with `fncall`. One `catch` may contain shared DATA and several named handler CODE children.
Each admits an ordinary call with arguments and a result under the common function-call rules.
Failure delivery selects one handler and preserves its delivery scope and continuation after the entire `catch`;
an explicit ordinary call returns to its call site.
[named signature](LMX_semantics.en.md#fn-signature), [`return` in data](LMX_semantics.en.md#return-in-data),
[`catch`](LMX_semantics.en.md#catch-common-model).

<a id="whole-arguments"></a>
### One actual sequence and preserved groups

A call supplies no actuals or one ordered Array of actual occurrences. The common grouper first establishes Expression boundaries, then processes each expression within its own boundary. A link to data S retains S as a group; a computed result likewise retains its occurrence. The resulting actuals are mapped to the known DATA places. TYPE, DATA, WHOLE and source contracts preserve the whole value they require. Use `@Struct` to pass the Structure address.

`f(a b)` has two written occurrences; `f((a b))` has one group. `f()` has no actuals; `f(())` has one empty group. The grouper simplifies singleton atomic groups: `f((1), (2))` supplies two arguments, 1 and 2. Empty and multi-field groups remain single occurrences; alternative readings are not tried to select the target. An explicit outer assignment selects a formal and obtains its RHS once under the typed assignment contract. Ordinary pointer RHS values retain their TYPE; bare/computed lmx-links retain their own group, while @link supplies the ordinary pointer; numeric RHS values are admitted as addresses, while an Array RHS through a pointer-to-Array copies into its target storage. `f(arg := @S)` explicitly passes S as one pointer. [Pointer assignment](LMX_semantics.en.md#pointer-assignment).

<a id="two-kinds-of-receivers"></a>
### Argument roles belong to methods

| Consumer | Contract |
| --- | --- |
| Ordinary callable and CODE-consuming method | Common sequence processing, then each selected actual's VALUE/PLACE/body contract |
| `::`, modifiers and other DATA consumers | Inspect the selected DATA under their declaration contract, without executing initializers |
| `copy`, `merge`, `import` | Their ordinary source-argument contracts; pass a whole named source with `@Source` |
| Retained declaration or associated body | Preserve the written form and the established execution context |

There is no special argument algorithm based on method placement or number of written Structures. `copy` requires one source, `merge` at least two, and `import` at least one under their established contracts. Their output fields or constructed lmx results enter the same surrounding consumer mechanism; a computed result retains its own group boundary.

An anonymous group used as a standalone CODE statement still executes in place under its consumer, without creating a callable activation. At a value, DATA or retained-body position that position's contract determines consumption.

<a id="declaration-selection"></a>
### Resolve the target, then fill its DATA places

1. Resolve the explicitly named/referenced target by ordinary visibility. Same-named Structures remain distinct and must be selected explicitly by index, for example `S\[1]func()`. Argument types do not choose between them.
2. Read the target's DATA variable declarations, preserving their known order. Establish or reuse the active DATA frame under [the retained-frame rule](LMX_semantics.en.md#retained-data-frame). Ordinary Structure definitions are not variable places.
3. Process the one actual sequence with the common expression/link mechanism, without evaluating unneeded occurrences or repeating effects. Checks possible before effects remain before them; processing resumes after a computed lmx becomes available.
4. Fill the already determined places by index. A named actual selecting the current position also advances the positional counter. Naming a different position disables further positional supply; it never restarts. Unknown names, repeated supply of a place and excess actuals are errors.
5. Apply normal admission and the selected target's required/default/dynamic contracts. Missing actuals retain their ordinary behavior; explicit zero is not omission. An error does not try another target or another interpretation of the same actuals.
6. Enter the selected CODE with its separate CODE-local state. Later omitted actuals continue to observe active DATA reuse as previously specified; binding does not recreate an otherwise active DATA frame.

A signature-constrained pointer maps its public labels to the known target positions and checks their ordered type requirements. Names and defaults do not select a target. Native variants of an already resolved call follow existing execution dispatch; they are not alternative language overloads.

<a id="selection-examples"></a>
#### Required call observations

| Source/condition | Required behavior |
| --- | --- |
| Two same-named Structures with compatible inputs | Explicit occurrence index; no selection by arity or input types |
| `f(S)` where S is data | Group S within its own boundary and supply one actual under the selected place contract |
| `f(@S)` | One whole structural pointer |
| `f((a b))` | One multi-field group; its fields do not become outer actuals |
| `f(makeLmx())` | Producer runs once; process its lmx result before continuing |
| `f(a := 1, b := 2)` in a,b order | Named supply also advances positional order |
| `f(b := 2, 1)` for a,b inputs | Positional supply after an out-of-position name is rejected |
| Two written same-level variable declarations x | Reject before treating them as selectable frame positions |
| Same source declaration runs again in a loop | Normal repeated execution of that declaration |
| An active DATA frame is reused by a later call | Fill supplied positions; preserve the established retained-DATA behavior |

<a id="binding-places"></a>
<a id="dynamic-binding"></a>
### Receiving `dynamic` and ordinary logical places

The method opts into contextual binding: **a visible `dynamic` declaration permits fields of the caller namespace to override same-named lexical sources. The caller needs no modifier for reading or own-place filling; a direct dynamic write to its selected place additionally requires source `dynamic` and the ordinary lexical write rules.** Unmarked receiving names are lexical; an ordinary omitted input is not auto-filled merely because the caller has the same name. This is the existing common resolver and the ordinary declaration/place model. [Full contract](LMX_semantics.en.md#dynamic-binding).

`dynamic: int: x` combines dynamic permission with an ordinary explicitly typed declaration. `dynamic: x` is a full declaration with a computed type. In the actual DATA/parent either is an argument position; in CODE either is an ordinary own local. Reflection, signature matching and partial application retain that position and the written type computation. They must not omit it, pretend it is a free-name-only mark, or substitute universal `@`. Types are determined by the ordinary admitted actual/source rules, using the original declaration and its context.

`dynamic: x` has no separate non-dynamic counterpart with a computed type: type computation and receiving dynamic permission form one declaration. `dynamic: int: x` keeps dynamic permission and fixes int. This does not restrict computed values of explicitly typed variables or ordinary type expressions.

For `dynamic: x`, `type` in the received `{type value}` gives the actual type. Translation rejects a use if its required `satisfies` is known to return `0`. The interpreter checks the reached operation against the actual type. Native L3 checks any outstanding type requirement before that operation. Native L2 uses the type information it needs without a mandatory check at every use. [Computed type and admission](LMX_semantics.en.md#dynamic-binding).

**An omitted argument can be supplied by binding.** A current lexical DATA place needs no dynamic modifier; a source in another caller namespace requires receiving `dynamic`. A caller variable of a type admitting absence, declared without an initializer, can acquire its value in the frame and provide it through binding or an explicit actual. Its source graph stays uninitialized and cannot receive a write to that absent payload. This restates the ordinary call rule; selection, admission, existing own values and `required` remain in force. [Full clarification](LMX_semantics.en.md#binding-omitted-actual) and [actual LMX examples/check](examples/dynamic_binding/008_frame_value_binding.lm3).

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
**Removed method.** The former `private` method is removed; these anchors remain only for old links. The current default is lexical receiving, with explicit `dynamic` opt-in. Do not replace the old modifier mechanically with dynamic. Removing its wrapper also changes source-graph paths; new dynamic wrapper records retain their ordinary written paths such as `S\dynamic\x`.

Source lookup does not merge namespaces or modify the lexical graph. Explicit paths retain their targets, and actual parent links are unchanged. Interpreter and native use the same declaration, source and place rules; native bridge locals do not become an extra language caller.

<a id="shadowing-levels"></a>
### Declaration levels and repeated execution

When CODE executes a second distinct declaration of the same variable name at the same level, it raises an error even if the types agree or the initializer is omitted. Assignment to an existing place uses `:=` or another admitted assignment operation. The former last-declaration-wins and same-level redeclaration-as-write rules are removed.

An own declaration in a nested lexical level creates its own place and shadows the visible outer declaration. Sequential visibility remains: before that declaration is reached, lookup uses already visible bindings. After leaving that nested level the outer place is visible again. A future declaration is not hoisted into an earlier use.

This restriction concerns distinct **source declarations**. Executing one declaration again in a loop, executing a retained declaration form again, or invoking the same method in another activation is not a duplicate declaration. Initializer timing follows the existing reached/deferred contract, and the DATA frame still follows its established active-reuse rule.

Same-named ordinary Structure definitions remain legal and retain distinct indexed occurrences. They are not frame variables. Access/call selects the intended occurrence explicitly, such as `S\[1]func()`; neither a last declaration nor argument-type selection resolves the name.

<a id="inline-declaration-control"></a>
In the [control example](LMX_semantics.en.md#inline-declaration-control), the new local `missing` has no actual, initializer, or available lexical/dynamic source. `int: seen missing` rejects the distinct `uninit:int` type; initializer 9 permits consumption while outer x stays 5. This is a negative control for absent sources. An empty source-graph record does not itself cancel binding to an initialized active lexical DATA place; the [frame-value example](examples/dynamic_binding/008_frame_value_binding.lm3) provides the positive omitted-actual control.

<a id="retained-data-frame"></a>
### Reusing DATA while invoking CODE

The general CODE-nesting rule reuses the frame at the CODE level and deeper, except for the part local to the invoked CODE. Retaining DATA is a particular application of that rule: the shared namespace/frame part survives calls, while each invoked CODE keeps its own local part. Actual `parent(C)`, expected arguments, optional-input rules and the source graph are unchanged.

DATA is the selected CODE's actual `parent(C)`, possibly `0`. Every invocation has separate CODE locals/control/result. At any call depth, when the retained execution context already has an active frame for that DATA, its DATA places are reused; otherwise the ordinary call creates them. Same-level methods with the same active DATA are one example of shared argument places. A source-graph pointer alone does not share an activation across unrelated contexts or Threads.

Every call repeats the existing ordinary actual-selection, evaluation, binding, admission according to the execution mode, and applicable `required` mechanism over those places. An admitted explicit actual updates the shared DATA field in the namespace/frame, not its source-graph declaration/default. For an existing Array field this is an element copy into its retained storage, with exact-shape validation and RHS snapshot before writes; descriptor, parent, TypeRef, length and storage pointer remain unchanged. Initial construction of a new Array field is separate. A pointer formal receives an admitted reference/alias. An omitted actual keeps an existing value or retained computed description; it does not reinstall a source default. Default, dynamic-fill and uninitialized rules apply where no source/value is established. Signatures, arity and optional inputs are unchanged; all DATA fields need not be passed explicitly. Only a `required` input demands a new explicit actual on every call, regardless of its ready DATA place. Calls do not restore old DATA values at return or copy them back into source graph. Recursive calls follow this same reuse rule, without a fresh-DATA exception; a caller can explicitly keep a needed old value in its own CODE local.

Active outer lexical DATA owners are retained at arbitrary depth and across descendant branches. Own declarations still shadow farther owners; inactive intermediate DATA is not initialized. A saved CODE reference does not keep an ended frame alive, and an independent later call does not reuse an ended activation. Executable CODE declares no nested functions and implicitly captures no non-dynamic CODE locals. Explicit values/references/addresses and passed RAW/body source contexts keep their established contracts. See the [full DATA-frame rule](LMX_semantics.en.md#retained-data-frame) and [paired witness](examples/data_frames/README.md#own-and-retained-outer).

<a id="call-frame-20261115"></a>
### The call frame

A normal call has separate CODE-local state and creates or reuses DATA places under [the active-frame rule](#retained-data-frame). Its input descriptions come from the actual parent of the selected
code Structure; actuals and code locals are accepted by the common mechanism. Root declaration discovery uses the ordinary DATA/CODE and modifier rules and adds no fields to the source graph. Required `import`, `copy`, and `merge` contributions are consumed through their ordinary CODE-argument algorithm in the namespace; this explicit source processing is not arbitrary traversal or eager execution of all DATA contents. An ordinary actual fills
the corresponding logical place and suppresses its initializer. A declaration-form actual follows the same
receiving-place rule: the supplied value is the preserved DATA Structure, whose internal name is not a receiving
argument name. Supplying it does not call it or execute its initializer, as described [below](#declaration-arguments).

There is no eager initializer pass. An unused computed DATA input does not run. When its selected namespace place
is first needed, the common mechanism evaluates the stored initializer and retains the value in that activation's
place. Later reads use that place's current value rather than invoking the initializer again; reexecution of that same original
declaration can obtain and assign a new value under its existing contract. A second same-level source declaration is forbidden. A resulting reference does not automatically call its referent. For @: fptr `getFuncPtr()`, the explicit call `fptr("hello world")` first obtains the pointer as
needed and then calls the selected function. A direct source path only inspects the written source record;
it neither obtains a transformed namespace result nor runs a method. A computed declaration `int: field f()` is
the Structure `int`: the path to it is `D\int`.

DATA variables, const and Structure/callable declarations become visible from their declaration onward in the lexical DATA scope and below. A CODE local is visible within that activation’s reached control scopes, not as a captured field for another call; bare-name two-way visibility exists neither in DATA nor in CODE. A new branch local does not escape
the branch. Previously written code does not resolve a bare name to a later declaration; a written forward reference
or cycle is built only by direct hops from an accessible base over fields/slots, e.g. `S\[n]x`; the ordinary
clean-graph construction collects them. At entry the runtime fills only the arguments and executes CODE; a headed
record (`K: ...`) in CODE is a call.
Reexecuting the same original `int: x bump()` performs its required computation. When CODE executes a second distinct declaration of x at that level, it raises an error. Same-named ordinary Structure definitions remain separate occurrences selected with `S\[n]name`.

Bare x and `@x` select the place established by binding: an own place for an ordinary actual, autofill, or preserved
fallback without an active lexical owner, the retained place of an active outer DATA owner, or the caller's real place for transparent dynamic binding. Own selected values/descriptions remain independent
of later source-field replacement without deep-copying referenced objects. A write to an own local has no copy-out;
an admitted write through transparent binding changes the caller's place immediately, with source dynamic and ordinary lexical write conditions. Explicit `D\x` := value stores
the value into the `{type value}` record of the addressed field under the normal type and write restrictions. For a
field without a value and for the Structure of a computed declaration such a write is impossible.

For a computed namespace input int: x `next()`, `@x` obtains its value and the local cell's address. By contrast,
`@D\int` with source int: field `getValue()` addresses the original declaration record, the Structure `int`, not the result of
`getValue()`. Terminal primitive places are already direct typed values. Address-taking never extends lifetime.

<a id="declaration-arguments"></a>
### A declaration argument is a DATA Structure

A declaration supplied as an argument is read as a DATA Structure. It is supplied, not called: transmission
does not execute the declaration or its initializer. An ordinary `Producer()` actual remains a CODE call; this
distinction follows the resolved method contract and introduces no second parser.

After that distinction, ordinary argument mapping applies. The internal name of the declaration is never
searched among the receiving inputs. An unnamed declaration goes to the current positional receiving variable
as one structural argument, subject to that variable's ordinary admission rules. A named supply uses the usual
outer `name := value` form, whether the value is a declaration, another Structure, or another admitted value.

| Supplied form | Receiving place | Supplied material |
|---|---|---|
| An unnamed declaration argument | The current positional variable | The whole declaration Structure |
| `formal := declaration` | The variable selected by the outer name `formal` | The same declaration Structure |
| A declaration's internal name happens to equal a receiving name | No change to either rule above | The internal name remains part of the declaration |

For inputs `a` then `b`, `g(int: b producer())` supplies the declaration Structure to `a`, even though a receiving
`b` exists. It does not run `producer()` or switch to named supply. To select `b`, write
`g(b := int: item producer())`; the receiving variable is `b`, and the declaration still declares `item` when
executed. Renaming `item` does not change the receiving variable. If the selected variable cannot admit this
Structure, ordinary admission refuses it; there is no retry based on the declaration's internal name and no
automatic substitution of the initializer's result. A receiving `int` variable is not turned into a Structure
method merely by a coinciding name.

The following complete example was supplied by the author to clarify the rule; the order of the definitions is rearranged (first `cycles`, then `numbers`), so the bare name `cycles` in `numbers\demo` resolves by declaration order:

~~~lmx
cycles:
    @: iteration
    @: body
    iterate:
        while: 1
            iteration()
            catch:
                Stop:
                    break
            ---
            body()

numbers:
    int: position 0
    return: int
    next:
        throws: Stop
        if: node\position >= 3
            throw: Stop()
        node\position += 1
        return: node\position
    demo:
        node\position := 0
        int: total 0
        cycles\iterate: int: item numbers\next()
            item *= 2
            total += item
        return: total
~~~

The call to `cycles\iterate` supplies two Structures positionally. The first, `int: item numbers\next()`, goes to
`iteration`; the following indented body goes to `body`. No lookup of `item` in `cycles` selects this mapping.
The iterator is fully defined here: `node\position` is its persistent graph field, while `total` is a live local
place of `numbers\demo`.

`iteration` retains the declaration Structure. Each reached `iteration()` executes it again, calls
`numbers\next()` once, and establishes or updates `item` by ordinary same-level declaration rules. This logically
supplements the receiving execution's CODE namespace; it adds no field to the source CODE, reparents no form,
and does not replace the stored declaration with its last result.

The associated body uses that established `item` place and the existing `total` place of its supplied source
context, `numbers\demo`. `item *= 2` changes the current item, and `total += item` changes that original live
total. Entering `body()` creates neither a separate item nor a fallback copy of total. Its physical parent is
still the written argument Structure. This is the established associated-body/source-context contract; it does
not add a closure object or change fallback binding for unrelated ordinary calls. True nested declarations
still shadow normally, independent receiving executions have independent contexts, and retaining a form does
not extend an expired activation's lifetime.

For a CODE call `numbers\demo()`, the expected trace is:

| Iteration | Step | Associated body | `total` afterwards |
|---|---|---|---:|
| First | `next()` advances position to 1; item becomes 1 | Item becomes 2 | 2 |
| Second | `next()` advances position to 2; item becomes 2 | Item becomes 4 | 6 |
| Third | `next()` advances position to 3; item becomes 3 | Item becomes 6 | 12 |
| End | `next()` throws Stop before another increment | Body is skipped | 12 |

There are four `next()` calls and three body calls; `demo` returns 12 and the iterator position remains 3.
Passing the declaration causes no extra `next()` call. The covering `Stop` in `catch` handles the terminating call
under the ordinary loop-block handler rules. These are expected observations from the specification, not a
claim that a language runtime was executed here.

Ordinary explicit names can select the same two arguments. For example, in the same active demo context:

~~~lmx
cycles\iterate(
    iteration := int(item numbers\next()),
    body := (item *= 2; total += item))
~~~

The outer names are `iteration` and `body`; `item` stays inside its declaration. The normal named/positional
counter is unchanged: naming the current position keeps it active, whereas naming another position requires
later actuals to be named. A present empty body `()` is one Structure, not a skip. Through a signature-constrained
reference, an explicit outer public name follows the ordinary public-name → position → candidate-place map;
the declaration's internal name does not participate. [Full rule](LMX_semantics.en.md#declaration-arguments).

<a id="binding-executors"></a>
Mandatory copying of executable code at entry is withdrawn, including the former copy of only
the corresponding C function's code. Selected local values/descriptions remain independent, and there is no
environment copy. The four combinations native → native, native → interpreter, interpreter → native, and
interpreter → interpreter give one observable behavior: autofill is lowered as a parameter `T`, the transparent
caller place as the hidden address of the cell, and the fallback gives an own place; a native local place has no
arena header `[type][value]`. Methods and ordinary Structures share compilation; distinct actual supplies produce
distinct C signatures. Known native calls known native directly in C. Graph writes do not clear native: updating it
requires explicit compilation and an endturn boundary. Before that boundary, the point at which an updated
machine-code implementation becomes active is unspecified. A direct read of the graph observes an explicit
write immediately under ordinary alias/order rules, and subsequent interpreter execution reads the changed
graph; neither observation waits for native recompilation. There is no hidden compilation, permanent cache of source-expression results,
shared local-publication cache, or copy-out on exit. Ordinary activation values and scoped admission correspondences
retain their separate contracts. A transparent link does not extend lifetime, and at `yield` the selected link
is not rebound to the same-named place of a new caller.

Local frames are not published. Load-dirty, the shared direct-access cache, and `flush()` are cancelled;
explicit writes are observed through actual aliases in execution order.
[Agreed norm](LMX_semantics.en.md#call-frame-20261115),
[executors](LMX_semantics.en.md#binding-executors),
[binding decisions](LMX_semantics.en.md#binding-decisions).

<a id="flush-receiver-contract"></a>
<a id="direct-access-cache"></a>
The old `flush()` and shared-cache examples are withdrawn: only explicit operations change the source graph;
local variables are never written back.

<a id="native-merge"></a>
## Compilation, mutation, and the next turn

Native descriptors for executable Structures are found through the arena table
`{Structure address → native implementation descriptor}`, built like the name table; compilation adds nothing to the
Structure itself. A named signature description creates
no native entry. Known native calls may remain direct C calls with appropriate value/place parameters.
Copying a method occurrence and reusing a compatible machine implementation are distinct operations.

copy and merge retain permitted reusable native implementation references under the existing contract. They do
not implicitly compile a new implementation or register a call-table binding; explicit compilation or restoration
establishes the binding. A common implementation address does not replace the selected occurrence's lexical links.

`sys\compile(@S)` builds/checks the clean graph, translates to L1/C, runs the required build/test phase in interpretation mode on the graph
being accepted, and only after the tests pass compiles/links machine code, registers a successful result, and returns diagnostics. That test phase may
execute checkers and their candidate calls; it does not launch S's application entry or scan all nested DATA for
tests. `sys\check`, `sys\checkL3`, and `sys\translate` execute neither application code nor `test`.
Graph writes neither clear native nor trigger hidden change tracking.
If A directly calls B, updating that call requires compilation of the unit containing the relevant caller/callee
code, rather than assuming that recompiling B alone changes A's direct call.

The graph, the frame and the machine implementation are three separate things. An edit is written straight into the clean graph and an explicit read takes the current graph; the local values and bindings of the current frame are not changed by a graph write through any automatic mechanism (no refresh, no cache coherence, no namespace synchronization, no mandatory copy of the tree, no forced snapshot for a test); a new machine implementation is installed at `endturn` after a successful explicit compilation. The tests are interpreted by the general rules; when a test needs isolation the programmer copies explicitly, and a failed test leaves machine compilation undone without undoing the effects of the code already executed. See the [acceptance boundary](kernel-implementation.en.md#acceptance-boundary).

`sys\endturn()` exits through registered finally blocks to the normal turn boundary. Catch does not intercept it;
control does not return to its call site, and it does not itself terminate a Thread/Message.
Before the boundary, the time at which executable graph edits become effective is unspecified.
Successful explicit compilation followed by the boundary guarantees the update at the next entry.
Endturn alone compiles nothing and publishes no locals.
[Compilation contract](LMX_semantics.en.md#explicit-compilation).

`sys\toLmx(@Thread)` saves the selected Thread and serializable contents of its arena tables, including native/call
tables. After a same-platform restart, module/entry identifiers allow ready binaries to be reused without
retranslation. Tables are not silently added to arbitrary S; R0 is one particular Thread, not the only persistent
root.

<a id="field-streams"></a>
## Copying slots and retaining their targets

Copy receives one whole source through `@Source`. It copies the addresses held in source storage into distinct receiving slots. It does not duplicate the records at those addresses or change their parents. Import selects original root constant declarations. Merge has the separate deep-copy contract described below, preserving relationships through a map instead of retaining ordinary mutable target addresses.

```lmx
Source:
    int: x 5
    int: y 8

Destination:
    copy(@Source)

[]@: sourceSlots @Source
[]@: destinationSlots @Destination
```

Initially each pair of corresponding slots holds the same address. `destinationSlots[0] := sourceSlots[1]` changes the address held in destination slot 0, whose name remains x. Source slot 0 is unchanged. A named write `Destination\x := 9` now changes the shared record selected by destination x; Source's y sees that value. The names remain properties of their slots, not of the shared record.

<a id="stream-grouping"></a>
### Groups and sources

The source graph retains every written group boundary. `f((a b))` has one group, while `f(a b)` has two occurrences. A data lmx link, including a computed result, retains one grouped occurrence. When evaluating an Expression, the runtime removes single-element wrappers: `(((1)))` → `1`, `(((1 2 3)))` → `(1 2 3)`. The graph retains all Structures as written; nothing is unwrapped in it. A multi-field group remains one outer argument. Use `@Destination` to pass the existing Structure as one pointer. A raw `[]@` is not implicitly narrowed to lmx.

<a id="import-selection"></a>
### Names and import

Imported declarations retain original targets and parents. Ordinary Structure definitions remain constant and may be same-named, with explicit occurrence indexing. CODE applies the same rule to declarations it executes from import or a received sequence. The pure graph retains every written occurrence, including repeated Structures and literals. This is separate from replacing a model slot within one merge.

<a id="copy-relations"></a>
### Sharing is not independent state

A copied method pointer still uses its original actual parent/DATA. Changing the receiving container does not reparent that method. `sys\changeParent` is explicit and affects the one existing target seen through all aliases. Copy does not clone the owner's graph, capture activation locals or extend their lifetime.

<a id="factory-result"></a>
## Deep merge and independent results

Merge accepts at least two sources and uses one source-to-clone map for their
complete used graph, internal references and required lexical chains. Shared
targets and cycles remain shared/cyclic inside the new graph. Model slots retain
their order; later compatible sources replace their admitted values. The source
graph is not changed. The methods of a result use the corresponding copied DATA
owners, not the container that later collects the output stream.

```lmx
Product:
    int: payload 0
    return: int
    read:
        return: payload

Factory:
    return: Product
    small:
        return: (merge(@Product (int: payload 10)))
    large:
        return: (merge(@Product (int: payload 20)))

Demo:
    return: int
    run:
        @Product: first Factory\small()
        @Product: second Factory\large()
        Product\payload := 99
        return: first\read() + second\read()
```

`Demo\run()` is expected to return **30**. The two merge operations have separate
maps and copy Product's mutable payload and method owner independently. The
first product reads 10, the second 20; the later explicit source write to 99
does not change either copy. These are normative expectations, with production
parser/translator/runtime execution **NOT_RUN**. A shallow `copy(@Product)`
would retain the original records and cannot make that independence claim.

A qualified `independent: immutable` branch retains its original physical
reference after the existing preflight, and reusable native implementations
remain terminal machine references. Mutable callable occurrences and required
lexical owners are copied. Neither merge nor copy captures a stack frame,
extends stored stack-address lifetime or compiles code. A grouping container
has distinct outer slots; it does not perform another deep copy or become node.
[Deep merge contract](LMX_semantics.en.md#merge-graph-copy).

A factory result declared lmx retains its own group during caller-side
processing after acquisition. A whole structural/callable pointer follows its declared pointer
and receiving contract; `@pointerVariable` addresses that variable's cell and
is not a way to read its stored target.

<a id="dynamic-fallback"></a>
## Dynamic and lexical sources

This numerical observation assumes an external receiving `dynamic` declaration and a lexical source record `x = 10`. An available caller place containing 25 supplies the dynamic read; explicit `node\x` still reads the source graph’s 10. A later independent call with a caller place containing 40 reads 40. A direct dynamic write to that selected caller place additionally requires source `dynamic` and ordinary write admission. With no permitted dynamic source, lexical lookup uses the applicable active DATA owner’s current place; only in the absence of such an owner does the source fallback supply its own working value from 10. The caller overlay, retained DATA frame and explicit graph path are distinct parts of the [common binding order](#binding-places).

<a id="message-conversion-context"></a>
## Actor conversion table

Each actor has its own primitive compatibility and conversion table; a child actor inherits it from its parent. Delivering a letter to an existing actor does not transfer the sender's table.

The scheme `a → int` in Message A and `a → String` in Message B is not LMX syntax: one symbolic requirement gets its meaning from the current Message's context. A primitive `Foot → Meter` conversion does not establish `satisfies` for two arbitrary Structures. A call may need different conversions for an `int → double` argument and a `double → int` result; both must be available in the executing actor's table.

<a id="post-transport"></a>
## post: one call, multiple deliveries

Three `getPixel` requests execute three times. If each result has three
`answer` destinations, that is three original replies and nine deliveries,
not nine executions. The source Message, not a branch position or new numeric
ID, correlates reply and request. Prepare `answer` before sending `ask`;
one undelivered request does not stop the others.

`undelivered` receives the source request's already formed arguments;
a declared failure goes to `catch`. Timeout starts at the original send:
a 500 ms threshold may yield an observed 512 ms while its threshold field
remains 500. A late reply is not automatically discarded. The full contract
and the [T01–T26 matrix](LMX_semantics.en.md#thread-message-observations) are in the
[semantics](LMX_semantics.en.md#thread-message-api).

<a id="tables-and-registries"></a>
## Tables and providers as data

An explicit Table can provide a spelling `u8 → "uint8_t"` or an
implementation key `plus[decimal][int] → decimal_int_add`. It does not
declare types, create a runtime namespace, or search providers automatically.
Source precedence, conflict resolution, and a missing-cell marker belong to
the profile selected by the Table's consumer, not a universal hidden registry.

### Groups and operator inputs

An expression (**Expression**) is an ordinary LMX Structure used to obtain a value or perform operations. The [grammar](LMX_grammar.en.md#expression) describes its four structural written forms.

Within an expression, parentheses, short form and block form are **fully equivalent**: they group the same contents. Square brackets hold Array operations in the same structural LMX representation; their contents recursively admit every written form, including nested square brackets.

The full grouping and execution rules appear in the [expression section](LMX_semantics.en.md#assignment-inside-expression).

The grouper selects source occurrences without executing them and establishes Expression boundaries. A binary operator binds one left and one right side; a unary operator binds its declared side. A data link S retains its group: with `S: 2 + 3`, `10 * S` corresponds to `10 * (2 + 3)` and yields 50. In `1 + 2 + S1 S2 + 4`, the space between S1 and S2 separates two Expressions: `1 + 2 + S1` and `S2 + 4`. Here S1 and S2 are data, not operators. Their evaluated results form an LMX group with two elements: with `S1: 3` and `S2: 5`, the result is `(6 9)`. Each result occupies one position, including a result that is itself an Array. When evaluating an Expression, the runtime removes single-element wrappers: `(((1)))` → `1`, `(((1 2 3)))` → `(1 2 3)`. The graph retains all Structures as written; nothing is unwrapped in it. Empty and multi-field groups remain single occurrences. Every group is an LMX Structure and Array; parentheses delimit its contents. Grouping does not change source nodes.

An infix receives left/depth/right, a prefix depth/right and a suffix left/depth.
Right is one argument, which may be a group or Array. `(a b c) := (a c b)`
supplies one left PLACE group and one right group; assignment decides how to
consume their elements. Several right groups must themselves be grouped when
one operation is meant to consume them. `arg0 op arg1 arg2` does not grant op
a variadic right tail. VALUE, PLACE, DATA, NAME, TYPE and retained-expression
contracts determine consumption and effects. Known material may be analyzed
statically; a computed lmx continues the same mechanism after acquisition.
[Grouping](LMX_semantics.en.md#expression-structural-grouping).

<a id="expression-priority"></a>
## Priorities, value dependencies, and assignment effects

**Shared implementation requirement, 2026-11-27.** The target has one main LMX parser, which reads the square brackets as ordinary structure together with every expression and `{...}` region. Semantic analysis at compilation or interpretation resolves each square Structure from the graph, by its position and content, operation first ([bracket contract](BRACKET_SUBPARSER.en.md)). After parsing, every Expression consumer calls one shared implementation of semantic grouping. Duplicate parsers, independent binding algorithms and their tables are removed; independent scale adapters do not satisfy this requirement. Backend emission and actual preparation consume the common grouping result. [Architecture contract](EXPRESSION_ALGORITHM.md#single-parser-and-grouper).

LMX precedence is a superset of C precedence: every operation corresponding to a C operation has identical relative precedence and associativity. LMX `:=` corresponds to C assignment `=`, and LMX `=` to C equality `==`. Additional operations extend the scale; assignment remains right-associative. Standard power has `sys\priority("**") = 131`, the least integer strictly above multiplication level `110` and the prefix-sign argument threshold `130`: `max(110, 130) + 1`. Its derived RHS minimum is `131`, which includes an equal-level power; increasing a level alone would not establish right associativity. The [full derivation](EXPRESSION_ALGORITHM.md#power-priority) uses the existing common binding policy, without adding a public field to the operand template.

| Expression | Grouping | Result for admitted integers |
| --- | --- | ---: |
| `a ** b ** c` | `a ** (b ** c)` | Depends on values |
| `2 ** 3 ** 2` | `2 ** (3 ** 2)` | `512` |
| `2 * 3 ** 2` | `2 * (3 ** 2)` | `18` |
| `2 ** 3 * 4` | `(2 ** 3) * 4` | `32` |
| `-2 ** 2` | `-(2 ** 2)` | `-4` |
| `2 ** -2` | `2 ** (-2)` | Selected numeric contract |

The existing asymmetric unary relationship is preserved. Depth and Array selection do not alter grouping: `.(depth)**` and `[**]` use the same power policy, whereas `**=` retains the low assignment priority. These are normative outcomes, not evidence of production support. Priority and value dependency are different questions: a method first obtains any needed result, even from an operation of lower priority, while that operation keeps its entire RHS.

~~~text
f(1 + v := 2 + 3)       → v = 5; one argument 6
f(10 * v := 2 + 3)      → v = 5; one argument 50
f(1 + (v := 2) + 3)     → v = 2; one argument 6
f(v := 2 + 3, 6)        → two arguments: named v = 5, then positional 6
~~~

In the first two cases, the particular v occurrence supplies the result of that particular assignment; an old v=100
does not substitute for it. The assignment affects f's receiving activation-local input place described by its
DATA; it neither overwrites the source DATA declaration nor targets a same-named caller local. The outer expression is one actual. The last line is admissible with v first in the formal order, because
naming on the current position retains positional mode; an out-of-position v would require the next actual to
be named too.

Ordinary `v := v + 1` reads the old v on its RHS and writes one increment. Mere adjacency does not create a value
dependency: `10 * 2 + 3` remains 23. Assignment-result consumption uses the value assigned by that occurrence,
not a later reread of a mutable place.

Within one dynamic evaluation an occurrence executes once. With `read_once()` returning 4,
`f(1 + v := read_once() + 3)` performs one read, writes v=7, and passes one argument 8. A subsequent call or loop
check starts a new evaluation; there is no persistent result cache in the source graph.

Short circuit remains demand-driven: `0 && (x := 1)` and `1 || (x := 1)` skip the assignment. No preliminary pass
executes every bracketed form. `while ((c := getchar()) != EOF)` uses the selected c place in the enclosing
activation and does one read per check. For A, B, EOF there are three reads and two body executions; c finally contains EOF.
`while(c := getchar() != EOF)` is different: the RHS comparison produces the assigned Boolean, and the standalone
named actual must also satisfy while's contract. See [expression semantics](LMX_semantics.en.md#assignment-inside-expression).

<a id="operand-templates"></a>
## Three operator shapes

The shared structural test first checks a bilateral operator, then unilateral forms:

| Form | Inputs |
| --- | --- |
| Infix | left, depth, right |
| Prefix | depth, right |
| Suffix | left, depth |

The right side is one argument. It may be a group or an Array, but is not a collected variadic tail. `PRIORITY` remains an explicit ready constant. The removed argument-passing flag has no field or runtime role.

<a id="operand-values"></a>
<a id="operand-raw"></a>
### Select occurrences; consume them when required

The grouper does not run the selected arguments. Each operation consumes its occurrence as a VALUE, PLACE, DATA or retained expression according to its contract. For `(a b c) op (d e f)`, the resolved operation receives two whole groups and decides what to do with their elements. Short-circuiting can leave a selected branch unexecuted; a retained expression is executed only when its contract demands it, using the common evaluator.

```lmx
int: normal 2 + 3 * 4
int: sequential linear(2 + 3 * 4)
```

Normal gives 14, linear gives 20. `linear` processes left to right without priorities at that level, with the same group boundaries and consuming contracts. It does not change operator arity or execute skipped branches.

<a id="operand-references"></a>
### Links, groups and computed results

```lmx
Parts:
    int: first 2
    int: second 3

Producer:
    return: lmx
    make:
        return: @Parts
```

In an ordinary actual sequence, bare Parts is an lmx link to data: it retains its own two-field group. The declared lmx result of `Producer\make()` likewise retains that group after make is called once. The receiving contract determines field consumption; the field count does not become the outer argument count. Pass a whole pointer as `@Parts`. Typed Arrays retain their requirements, and pointers support target operations with a separate assignment contract.

Known material may be analyzed statically; a computed lmx continues the same mechanism after acquisition. No preliminary sweep runs producers or defaults only to settle every future role. Source graph links and lexical parents stay unchanged.

<a id="operand-name-priority"></a>
### Depth, names and priorities

`.(depth)op` passes depth in the position shown above. Absence retains the selected operation's policy; standard Array depth 0 means maximum and positive depth selects outer axes. `sys\name` reads a name under its NAME contract, while `sys\priority` reads the ready priority of an available operation. These queries do not execute the method. See [full semantics](LMX_semantics.en.md#operand-receiver) and [reference checks](EXPRESSION_GROUPING.md).

<a id="general-receiver-guide"></a>
## General methods: values, records and callable factories

Ordinary method and operator forms retain their declared contracts. For
signatures, inputs come first and the final TYPE is the result. The operator
`->` has one right argument: `A -> B` describes one input and one result;
`A -> (B R)` describes inputs A/B and result R. Its TYPE consumer reads the
contents of that explicit right group. A nested signature is one complete TYPE.

```lmx
f :: (int -> (int int))
fFlat :: int -> (int int)
f3 :: int -> (int int int)
fNested :: int -> (int -> int)
f0 :: (return: int)
```

The first two have two int inputs and result int; f3 has three int inputs.
fNested has one int input and a callable result; f0 has no inputs.
The method projection is `` `->`(tokens := (A B R)) ``, with one token
sequence. Nullary construction is `` `->`(tokens := (R)) ``. The former
variadic call `` `->`(A B R) `` is not this operator/method contract.

`::` consumes one DATA description, with declaration NAME on the left. It
extracts frame-variable requirements: `int: x f()` contributes int without
executing f, while a nested ordinary Structure contributes no input. Names
and defaults do not enter type identity. The weaker assignment priority of
`::` and addition priority of `->` make the outer parentheses optional;
multiple TYPEs on the right of `->` still require one explicit group.
`int -> int int` is not the same two-input constructor. An empty right group
supplies no final result TYPE and does not mean nullary construction. Anonymous
groups are not automatically stripped or recursively opened as TYPE lists.
[Signature grouping](LMX_semantics.en.md#signature-grouping).
These are normative targets; parser/translator/runtime execution is **NOT_RUN**.

The source-form role chooses a declared representation of one family, after
which the concrete receiving contract applies ordinary admission. Maybe, Result and Array do not become
interchangeable merely because they share Structure storage. Whole-value capture
does not expand a nested Array and does not erase a reference result.
The [complete monadic example](MONADIC_OPERATIONS.md#7-полный-пользовательский-пример)
retains all declared failures.

The [method chapter](LMX_semantics.en.md#functional-receivers) and
[public API](patterns/LMX_Fn_Receivers/API.md) describe the core implementations.
The [common inventory](CORE_FUNCTIONS.md) lists every direct public function.
The kernel exposes these names through its ordinary constant namespace;
application code needs no `import: fun`. The method still receives its actual
parent's DATA. Word names follow lowerCamelCase; symbolic names such as `->`
use their exact identifiers in method calls.

For an ordinary Structure S, `length(S)` and `S[i]` already provide the
reference-sequence interface. A captured argument prefix and a List can be S
itself. Creating an `items` field only to wrap this sequence is unnecessary.
Dense primitive Arrays retain their physical representation and are not
reinterpreted as pointer arrays.

There are two useful result contracts. `apply` transports a typed value-record
reference, and the caller reads that record according to its actual type.
`partial`, `curry`, `flip` and composition factories return references to
ordinary callable Structures whose result remains the precise R in their
generated DATA. Returning a reference to a function does not turn that
function's return requirement into `@`.

`trampoline` also returns a typed value-record reference. For an integer final
value, `@: result trampoline(first)` followed by `int: answer \result` makes
the two steps explicit. The compact `int: answer \trampoline(first)` has the
same meaning: the call binds more tightly than prefix dereference. The leading
`\` reads the returned record; it is not a root-namespace qualifier or an
instruction to call the saved final value again.

Declared failures are handled by a covering `catch` or forwarded through the
caller's own `throws`. Repeated finite lists can use ordinary field-stream
composition, for example `throws: copy(@Steps\throws)` with an explicit source
path. Sharing the list does not install a handler. The [failure chapter](LMX_semantics.en.md#shared-throws)
shows list reuse together with actual handlers; the [package API](patterns/LMX_Fn_Receivers/API.md#ошибки)
separates declared failures from implicit failures and explains the generic
`FxCallFailure` boundary.

The examples in [functional computation](patterns/09_functional_computation/README.md)
show Maybe/bind, a trampoline, bracket and partial application. LMX clients use
direct core functions; control-language clients use real standard or established
libraries. The separately written implementations remain comparisons, not client
dependencies. A procedural alternative retains full code only when it demonstrates
a different approach. Minor spelling changes are notes. Shared implementation
dependencies are reported separately and are not assigned zero cost.

The new name `satisfies` retains admission's previous direction and phases.
`Name :: DATA` and `->` construct signature descriptions with the same positional compatibility rule: input
labels may differ, but count, order, complete requirements and the result must
fit. The existing named-signature relationship with `call` is deliberately unchanged;
all other uses accept either signature description. See [the equivalence rule](LMX_semantics.en.md#fn-forms-equivalent).

The supplied source bodies require the explicitly listed kernel integration
interfaces. Their acceptance cases are prepared tests, not a claim that LMX
execution was performed during this documentation revision.

<a id="unified-20261122"></a>
## Current worked forms

Exact identifiers name the same operations without inspecting their contents:

```lmx
a + b
`+`(a, b)

items[next()]++
`var++`(items[next()])
```

Each pair shows alternative spellings. The second pair determines the indexed
place once and returns its previous value after incrementing it. `++var` returns
the new value. `var` is the sole argument slot in the operation name; exact
`` `++counter` `` remains an unrelated whole identifier. The existing `@`
method remains unquoted in its ordinary use.

```lmx
[]int: values [1 2 3]
@: selected compress(source := values, mask := values > 1)
@: joined concat(parts := (values; values))
@: found index(items := values, accepts := @Positive\run)
```

Here Positive\run is an ordinary predicate declared by the example's caller. Found is Maybe, not an index sentinel. Values has dense int storage; selection retains that storage profile. `[]: pending` has a dynamic instance descriptor with an untyped element contract and implied element size `sizeof(unsigned char)`; it is not uninit:Array. `[]int: []` is an empty int Array. Absent names use `uninit:@[]char`; a ready name is a pointer to an existing character Array. `[]@int` and `@[]int` differ. Use `@node\x`, not the compact declaration `@(node\x)`, for the address of a graph field. [Full examples and contracts](CORE_SEQUENCES_REGEX.en.md).

```lmx
wholeMatch(utf8Text("AB-09"), (then (within("A" "Z") times 2) "-" (asciiDigit times 2)))
```

The Pattern is assembled by ordinary operands. The text is literal, the view explicitly chooses UTF-8 scalar positions, and wholeMatch tests the whole input. Builder evaluation is distinct from matching; no regex-string parser is implied.

The common depth transport accepts a signed integer and preserves absence. A custom method may interpret it as another setting and need no Map. Zero-as-maximum, nonnegative depth and the d<=Array-rank check belong to the selected standard Array traversal profile; they are not universal syntax or transport restrictions.

[Traversal depth](OPERATOR_DEPTH.en.md) is the optional middle input left/depth/right. Plain Map and explicit depth=0 select maximum depth. Positive N traverses N outer logical axes and invokes the selected base handler without automatic remapping. rank remains the number of Array axes. Absent depth is retained for whole-profile selection. `:=` is pointwise assignment; `.:` is slice assignment with broadcasting: RHS axes align on the right to the fixed destination shape and have matching extents or extent 1. [Full contract](TENSOR_EXPRESSIONS.md), [bracket contract](BRACKET_SUBPARSER.en.md).

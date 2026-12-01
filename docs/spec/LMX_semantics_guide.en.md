# LMX semantics: worked explanations

<a id="graph-records-and-execution"></a>
Written receivers, operators, modifiers and expressions, including square-bracket contents, remain ordinary LMX graph Structures. They acquire their effects in the executing CODE/frame context under the selected receiver contract. Raw graph `\`/`[]` reads and writes use the ordinary Structure/Array rules without restrictions inferred merely from those semantic roles. Uninitialized and terminal primitive declarations instead refer directly to arena `{type value}` records; an uninitialized payload has zero bytes, not a numeric-zero value. All of that information remains reachable from the graph. [Representation and execution](LMX_semantics.en.md#pure-graph-and-execution).

**Current extension:** [types, universal sequences, generic patterns, and callable adapters](CORE_SEQUENCES_REGEX.en.md). The root specifications of this uploaded archive govern this edition; old contradictory spellings are superseded.

These worked explanations consolidate the accepted requirements through 2026-11-21. The
[semantics](LMX_semantics.en.md) and [grammar](LMX_grammar.en.md) define the language contracts.
Example results are required behavior, not claims of implementation tests.

<a id="data-receiver-execution"></a>
## Preparation does not execute the program

All receivers remain as written in the clean source graph. Computations, transformations, and acceptance of
receiver results happen exclusively in the namespace. Terminal primitive declarations use the direct
`{type value}` representation; this does not allow an arbitrary initializer to run during parsing or graph building.
Those leaves are part of the complete literal source graph, at the addresses referenced by Structure cells.
`for`, `if`, `merge`, `copy`, and `import` remain written structures just like other receivers. Ordinary explicit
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
Root declaration discovery uses the ordinary DATA/CODE and modifier contracts without scanning arbitrary nested branches or following arbitrary graph references. When the consumer needs fields supplied by `import`, `copy`, or `merge`, it processes that receiver's explicit CODE sources through the common namespace algorithm. Such specified consumption can execute a written source call; it does not become a general pass executing the DATA body or expanding receivers in P0.

~~~lmx
mark()
int: y makeValue()
~~~

Preparation does not move `makeValue()` before `mark()`. The declaration executes when reached in CODE, or obtains
its value when the DATA contract demands it. A supplied actual suppresses the selected receiving place's
initializer. A declaration supplied as an argument is a DATA Structure: ordinary argument mapping supplies that
Structure without calling it, as explained [below](#declaration-arguments).
See [call frames](LMX_semantics.en.md#call-frame-20261115).

<a id="blank-line-blocks"></a>
## Blank lines are full block boundaries

A blank physical line outside shielded content completes the current syntax block to the current document root,
using the same P0 completion mechanism as other admitted closers. It acts at virtual level −1; its indentation is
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
| Graph construction, known candidate | Applicable interface requirements are checked without executing the candidate body, initializers, or `test`. |
| Build/test phase, interpreted on the graph being accepted, after the clean graph and L1/C and before machine compilation | Checks reached through the ordinary build/test receiver contracts execute; their checkers may call candidates. This is not recursive discovery of every nested DATA test. |
| Reached interpreted call | The interpreter invokes standard `satisfies` for admission, including the checks required at that receiving site. Concrete field maps and value-dependent admission facts remain scoped to their operation/reception. |
| Prepared native call | An established match is reused within its scope. For `dynamic: x`, native L3 checks a use's type requirement if it depends on the received value. For both transfers and operations on `dynamic: x`, the interpreter at both levels and native L3 use the same checked `sys` method wrapper with `satisfies` and `throws`. Native L2 calls the method core without that wrapper and uses the value's actual tag. Required actual-value conversion checks retain their contract. |
| Explicit `satisfies` | The written operation executes in both native and interpreted code. |
| First required check returns `0` | That admission stops immediately; its remaining checks do not execute. |

Known interface facts do not waive checks required at an actual receiving site. They also do not imply that
every native store or graph edit reruns all tests. `sys\check`, `sys\checkL3`, and `sys\translate` do not execute
application code or tests; `sys\compile` includes its explicit build/test phase without launching the graph's
application entry. See [admission and test](LMX_semantics.en.md#admission).

The common kernel maintains a separate table of completed directed TYPE-pair checks. Stable full
requirements reuse their completed result under the applicable type/conversion context, including
between calls. This does not preserve a concrete field/namespace map or replace value-dependent,
range, lifetime, or access checks. An in-progress recursive pair is not a completed positive result.

<a id="callable-description"></a>
## Input description and composition

For a selected executable Structure C, the actual `parent(C)` supplies DATA. Explicit actuals are separate material;
`call(A C)` passes A as arguments and executes C itself. Code locals belong to the activation namespace.
A reference to C stored in another container does not reparent C.

copy and merge explicitly copy graph material and emit field streams. The receiving DATA context accepts these
through its namespace; it is neither an implicit source nor an extra model. The source receiver remains in the
graph. A named signature is declared as `name :: data` and checked by ordered input types and result, while an
ordinary structural template requires its entire explicitly described tree. See
[signatures](#fn-signature), [field streams](#field-streams), and [structural calls](#call-receivers).

<a id="receiver-arities"></a>
## Place and value with `int` and `@`

A place is declared by a receiver form enumerating its arguments. These are
separate examples, not consecutive statements in one program:

```lmx
int: x         # int place without an initial value
int: x 5       # int with value 5

@: ptr         # void reference without an initial address
@: ptr 0       # void reference with an explicit null address
@: ptr myModel       # void pointer to the Structure myModel
@Model: ptr myModel  # same target, with the Model requirement in the head
```

Typed requirements are written before the colon. These are again independent examples; the two Model initializer positions refer to the existing Model value, preserving its identity:

```lmx
@Model: p
@int: left

[]Model: arr
[]int: values

[]Model: arr [Model Model]
[]Model: [Model Model]

[]int: values [1 2 3]
[]int: [1 2 3]
```

A square initializer is valid for both named and anonymous arrays. The anonymous forms yield one array without inventing a variable name; an omitted initializer preserves uninitialized absence. The requirement, including compositions such as `[]@int`, `@[]int`, `[][]int` and `@@int`, stays in the complete left head. In the two examples with `myModel`, `ptr` names the declared place. The value `myModel` supplies the pointer target and the head determines the declared type. See the [eight positive forms and complete composition matrix](TYPE_DECLARATION_FORMS.md).


<a id="sized-array-declarations"></a>
### Explicit axis sizes and an optional declaration name

The element type may be omitted: `[](3)` is a complete void Array TYPE
with three unspecified axes, while `[]([2 3])` fixes extents 2 and 3 without
an element requirement. `[](3)int` adds int. The group is a rank or an extent
vector even with no following base; it is never a base model. `[](3): volume`
declares an uninitialized place, not allocated or zero-filled storage.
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
value of the same written requirement; an omitted initializer remains typed
absence and allocates no elements.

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
unspecified length. `[2]Struct: var` without an initializer still declares typed
absence and allocates no elements.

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
At capacity=length no secondary Array descriptor exists; reserve needs only its
optional capacity entry and never changes TYPE. Generic admission does not
retag a value or discard its full original requirement. Size-changing operations
respect written bounds. Checks of current access geometry or bounds do not
permit narrowing admission when the actual type does not establish the
receiving size requirement. See [canonical types](ARRAY_STORAGE.en.md#array-profiles) and
[representation](ARRAY_STORAGE.en.md#side-metadata).

These are documentation examples; production parser/translator/runtime acceptance is **NOT_RUN**.

A first definition establishes the place; in code a repeated form with a
candidate writes after admission, and a repeated form without a candidate
only checks the requirement (in data a repeated form is one more occurrence
of the name, [names and paths](LMX_semantics.en.md#fields)). The composed forms with the place in the outer head —
`x: int()`, `x: int: 5`, `ptr: @()`, `ptr: @: 0`, `ptr: @: Model` — are
withdrawn by the author's decision of 2026-11-10
([semantics](LMX_semantics.en.md#receiver-args-only)): in data `ms: int: time`
declares a Structure `ms` with a field `time`, not a place `ms`.

For `int: x` without a value, the graph leaf is only the TypeRef of `uninit:int`:
`sizeof(value) = 0`. There is no hidden int cell, inner int record, or reserved
payload waiting for its first assignment. The executing call can initialize its
own local x without changing that source leaf. A write into the clean graph
`S\x := 5` into such a leaf is impossible: there is no value place, and the translator and the interpreter reject it.
With `int: x -1` the write `S\x := 0` is possible. The same
distinction applies to other T; absence is not a zero value. [Semantics: zero-payload `uninit`](LMX_semantics.en.md#uninit-zero-payload).

<a id="header-receivers"></a>
## Header and service tables

Lmx's flat header contains parent/length/storage. `parent(S)`, `length(S)`, and `sys\storage(S)`
load these fields directly. `sys\native(S)` returns the native descriptor of variants from the table
`{Structure address → descriptor}`,
or 0; `sys\capacity(S)` returns length when no reserve entry exists, or reads that entry. All five no-argument forms
select the data of the current call; code requires an explicit argument. Reading neither compiles nor invokes native.
`sys\changeParent(Struct, Parent)` changes the `parent` field, and `sys\moveStruct(Struct, Parent, index)` moves a
Structure in the lexical tree ([norm](LMX_semantics.en.md#system-change-parent)).

These resolved receivers retain their contracts in DATA and CODE; merely storing or inspecting a source form does not execute it ([context invariance](LMX_semantics.en.md#receiver-context-invariance)).
For example, the path `D\length` (`D` is the data Structure) selects a user field while `length()` reads the length
of the call's data. The parameters of `call` are named `args` and `code`; node keeps its existing meaning.

Structure and `Array<@>` are interchangeable; numeric `Array<T>` stores T
in one flat backing. All Arrays use the same length/capacity mechanism. Their
canonical TypeRef is determined by the normalized complete left requirement,
including declared rank and explicit extents. Initializer rows check and flatten
input but do not turn unknown axes into persistent type metadata. Thus `[]int`
with length two and three has the same type, `[][]int` equals `[](2)int`, and
`[2][3]int` differs from `[3][2]int`.

`sys\resize(S,n)` respects that original type and its explicit size constraints;
`sys\reserve(S,n)` changes reserve only. Neither creates a new type for reserve
or length. At capacity=length there is no secondary descriptor or hidden shape
entry. A larger reserve needs only its optional compact capacity entry, removed
when capacity again equals length. `sys\capacity(arr)` consults that entry or
returns length. The primary descriptor remains stable; storage may move.

`sys\typeof(arr)` returns a reference to the canonical system TYPE Structure,
not an int. A saved TypeRef remains immutable; reserve and admitted resize leave
fresh queries equal to that saved reference. Passing through a generic requirement
does not retag the target. Rebinding a place to a different value changes what a
fresh query selects, without changing an old type description. Ordinary directed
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
allocate a secondary descriptor. A direct length write must still preserve
capacity and written type constraints.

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

| Argument | Result of the existing `sys\descriptor` receiver |
| --- | --- |
| Canonical system TYPE Structure selected by TypeRef | The same canonical immutable Structure. This more specific contract has priority over ordinary Structure handling. |
| Ordinary Array/Structure value S | The existing Structure of three actual primary-field addresses. |
| Omitted argument | The existing current-DATA value contract. |

This priority follows the canonical system TYPE contract, not a user field name,
apparent field layout or capitalization. An arbitrary integer is not accepted as
a TypeRef. A user Structure that resembles a type description is not silently
promoted to this branch.

```lmx
@: savedType sys\typeof(obj)
@: valueFields sys\descriptor(obj)
@: typeInfo sys\descriptor(savedType)
@: currentTypeInfo sys\descriptor(sys\typeof(obj))
@: primitiveTypeInfo sys\descriptor(int)
```

Here obj is an ordinary Array/Structure. `savedType` already refers to its type
description; `typeInfo` retains that identity. The description exposes primitive
or element storage, rank and the axis constraints written in the normalized
TYPE and compatibility relationships.
Unspecified axes stay unspecified. Neither inspecting a type nor observing
initializer rows manufactures per-object shape metadata.

`sys\capacity(obj)` reads the optional capacity entry for that Array or returns its
length when the entry is absent. When capacity=length there
is no secondary per-Array descriptor, even for nD values.

A saved TypeRef and its canonical description remain immutable. Reserve or an
admitted resize does not change the Array's type, so fresh and saved queries
agree. Rebinding a place to another value or replacing a graph fragment selects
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

An ordinary structural model requires every field and subtree explicitly written in that model. Additional fields
in the candidate are allowed under ordinary satisfies; they do not become extra model requirements. A model
that explicitly contains a lookup method requires that branch too. A minimal model containing only an input and
return does not invent a lookup requirement.

A named signature requirement instead compares the number and ordered LMX types of the callable's explicit inputs and its
result description. Parameter names, initializer values, and method-body trees are not comparison keys. Defaults,
required inputs, and throws still belong to the actual candidate and govern each concrete call.

For a used call interface, contracts with inputs (int: x; int: y 5) and (int: x) both permit `f(1)`, but the written
call `f(1; y := 25)` requires the former. This call-use check does not replace full-tree checking when a structural
model is explicitly supplied. User behavioral tests remain a separate admission stage.
See [admission](LMX_semantics.en.md#admission) and [named signatures](#fn-signature).

<a id="method-pointer"></a>
## A method name and a pointer to it

`myFunc()` directly calls a declared method. After `@: ptr myFunc`,
`ptr()` calls through the pointer; repeated `@: ptr otherFunc` in code
assigns another compatible method to that same execution place (in data a repeated
form is one more occurrence of the name). Bare `myFunc` or `ptr` only
reads a value. `(\ptr)()` calls after explicit dereference; `\ptr()`
applies `\` to the **result** of the call under ordinary precedence,
not through a special pointer-call rule.

<a id="native-structures"></a>
## Native and interpreter frames

The rules below consolidate the [binding and callable norm](LMX_semantics.en.md#binding-places),
including the named positional signature clarification. The interpreter, native paths, and their bridges must preserve the
same logical places and effects. Documentation examples specify acceptance behavior; they do not establish which
parts a particular repository build already implements.

<a id="call-receivers"></a>
<a id="structural-call"></a>
### Structural call: `call`, `C()` and `C(args)`

The selected Structure `C` executes. In every call form DATA comes solely from `parent(C)` and describes the inputs and result. Within DATA, a modifier preserves the root declaration role of the record it modifies. There is no special word for data, no separate data parameter of `call`, and no substitution of
data by the call itself.

| Form | Executed | Actual arguments | Data |
|---|---|---|---|
| `call(C)` | `C` | not supplied | `parent(C)` |
| `call(A C)` | `C` | Structure `A` | `parent(C)` |
| `C()` | `C` | empty tail | `parent(C)` |
| `C(args)` | `C` | the written `args` | `parent(C)` |

The parameters of `call` are named `args` and `code`: the one-argument form requires `code`, the two-argument form
requires `args` and `code`, so `call(code := C)` does not fit the two-argument form. `call` executes the selected `C`
itself; a child field `code` is not searched for automatically. `args` is the Structure of actual supplied values,
exactly the argument Structure of an ordinary call: it is not formal declarations and not a signature. Input
places, requirements, and defaults are described by the data, that is, `parent(C)`.

Other data cannot be substituted by the call itself. To execute code over other data, first create a structural
link — a declaration, a copy, merge, under their rules about `parent` — and then call the selected occurrence.
`NewContainer: ExistingCode` stores a reference and does not change `parent`. The former `call(D C)` and `C(D)` no
longer substitute data: the first argument of the two-argument form is now `args`.

Every call — `call`, `C()`, `C(args)`, a call through a pointer — follows one interpreter path:
declaration selection → binding actuals to data → common admission → applicable retained DATA plus separate CODE state → execution and result.
Receiving actuals neither changes source data nor runs entry initializers. Calls from test and converters use the
same mechanism. Known native-to-native calls may still go directly through C without graph packaging.
[Full contract and named arguments](LMX_semantics.en.md#call-receivers),
[structural call](LMX_semantics.en.md#structural-call).

<a id="data-name-and-explicit-path"></a>
**A bare name and an explicit path to the same Structure**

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

In the second program, replace only the declaration of `D`. The lines from `int: a 0` through `return` are the same.

```lmx
@: D (
    return: int
    Inner(return: 7)
    Call(return: Inner())
)
```

Both programs give `a = 7` and exit code `7`. In both, `Inner` is declared in the DATA `D` before `Call` and is visible in its lexical namespace. The name `Inner` has a permanent binding in both examples. In the first, the `const` record also appears on the physical path `D\const\Inner`. Addressing the slot on that path follows the array rules for the execution mode. An assignment stores a value into that slot and does not change the type of the place. `D\Call()` selects the field `Call` by an explicit step. While `Call` runs as CODE, the bare call `Inner()` executes the declared `Inner`. Its `return: 7` satisfies the `return: int` in `D`.

For the two explicit-path checks, keep `const:` and the outer `a := D\Call()` as in the first program. Inside `Call`, the base name `D` must resolve to the original Structure `D`.

| Replacement `Call` line | Observation |
| --- | --- |
| `Call(return: D\Inner())` | `D` has no direct field named `Inner`. The path fails at field selection, before a body has been selected. |
| `Call(return: D\const\Inner())` | The path goes through `const` and selects the same `Inner` as the bare name. The call’s DATA is the `const` record, which has no `return` description. Result admission fails before `Inner` executes. |

Calling `a := D\const\Inner()` directly from R0 also fails for lack of a result description. In the version without `const`, `Inner` is a direct physical field of `D`.

For an ordinary call through a pointer variable `p`, DATA comes from the target’s `parent`. In the first graph let two pointers receive the same `Inner`, one by its visible bare name and one by `D\const\Inner`. While both hold the same address, calls through either receive the `const` record as DATA. In the version without the modifier the target is a direct child of `D` and its `parent` is `D`. The scope of `p` and how it acquired the address do not change this result. For example, with `@: p 0` declared in `D`, `p := Inner` followed by `return: p()` fails result admission before `Inner` executes when the target is under `const`. The two-argument `call` uses the same target parent. Its `args` parameter fills the target’s inputs. [DATA declaration semantics](LMX_semantics.en.md#data-root-declaration-execution).

<a id="root-entry"></a>
R0 is a procedural entry without DATA and without user arguments. It receives no artificial D = C binding,
empty service Structure, or special field data. Its executable declarations and ordinary accessible references
remain available; runtime launch parameters are not user actuals.
See [R0](LMX_semantics.en.md#root-entry).

Startup always executes the root as an ordinary L3 Thread, without DATA or user actuals. CODE locals and calls use the common execution mechanism. A parent stub with values to deliver may send the root an ordinary Message. There is no alternate host-selected Main or library-body entry. A published test invocation such as `Example\run()` is an ordinary later call by already running root code or a reached message handler; DATA fragments and dependencies are not replacement entries. See [root startup and observations](LMX_semantics.en.md#source-entry-profiles). An accessible direct child gives an ordinary route to its root through `parent(child)`. Without such a reference the norm defines no universal source-level R0 self-name; zero-argument DATA queries and lexical `node` do not supply one ([root reference boundary](LMX_semantics.en.md#root-reference-boundary)).

<a id="removed-builtins"></a>
Removed built-in meanings are the special data name, a separate call-DATA parameter, fncall, sub, and executable
fn. The former named signature receiver is also removed: `Name :: DATA` replaces it without a public `fn` alias. The word data can still be an ordinary user name or a role description. Reserved node remains the lexical
operator: `node\x` starts in the lexical space above the selected method and stays fixed throughout its activation,
including nested control bodies. It is not a general synonym for `parent(C)`, the current namespace, or the recipient
of a copied field stream. Use an ordinary explicit path such as `D\x` when that is the intended graph source.
See [names and paths](LMX_semantics.en.md#fields).

<a id="fn-signature"></a>
### Named signatures and ordinary templates

`Name :: DATA` is an ordinary expression-operand application. Its left occurrence is the declaration identifier, consumed without reading an existing value; its DATA-template form has one complete right DATA Structure. The declaration inspects that template's fields to describe the signature, without unwrapping the operand argument vector or executing nested forms. A ready signature is consumed through its established profile, and a producer follows ordinary CODE Expression semantics under the [receiver contract](LMX_semantics.en.md#signature-description-consumption); obtaining a descriptor does not execute a template's initializers.

`Name :: A B` has two right arguments; `Name :: (A B)` has one whole right Structure. The signature contract consumes one DATA description through the common immediate-field reader; [structural grouping](LMX_semantics.en.md#expression-structural-grouping) does not recursively flatten it. `::` opens no extra Frame and creates no automatic `end: Name` target. It introduces a constant signature name and creates no executable body or native entry. `return` describes the result and is not an input; omitting it describes a procedure. The term signature match below retains its positional compatibility meaning, not a public receiver named `fn`.

~~~lmx
SumSignature :: (int: a; int: b; return: int)

SumContext:
    int: lhs
    int: rhs
    return: int
    sum:
        return: lhs + rhs

@SumSignature: sumPtr SumContext\sum
~~~

The typed head `@SumSignature` supplies the requirement; its two fields are the reference name
and actual candidate. In `@: p Model`, `@` declares `p` as a void pointer to the value `Model` itself.
Selecting an implementation by signature uses the typed head.

The candidate's DATA is still SumContext. Signature matching compares two int input positions and an int result, so lhs/rhs
may differ from the signature's a/b. A call through the typed reference uses its public labels:

~~~lmx
sumPtr(b := 3; a := 2)
SumContext\sum(rhs := 3; lhs := 2)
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

PrioritySignature :: PrioritiesTemplate

PriorityProvider:
    []char: query
    return: int
    lookup:
        return: sys\priority(query)

@PrioritySignature: priorityCall PriorityProvider\lookup
~~~

PrioritySignature accepts lookup by its one `Array<char>` input and int result. In executable context,
`priorityCall(name := "+")` maps name to the candidate's query. Ordinary satisfies with PrioritiesTemplate instead
checks all of that model's named fields. If lookup and a subtree were explicitly added to the model, they would
also be required; signature comparison does not silently erase them. The shown `PriorityProvider` has `query` rather than `name`, so a structural requirement for `name` is not satisfied merely by a positive signature match. The template is never substituted for the selected method's parent.

A structural result is described normally inside return, for example:

~~~lmx
PairData:
    int: count
    return:
        int: x
        int: y

PairSignature :: PairData
~~~

In `PairSignature :: PairData`, the left occurrence is the declaration identifier and the single right occurrence is the whole DATA template. Its own DATA opening reads the input/result declaration list without changing outer arguments. Ordinary-call CODE W/E does not expand that template or execute its nested forms.
[Full contract](LMX_semantics.en.md#fn-signature).

<a id="return-in-data"></a>
The result is described by the field `return` in data: `return: int` or a nested block. This declaration assigns
nothing and is not a shared mutable cell of recursive activations. In code `return` is the return receiver: `return`
without a value is preserved, `return: value` passes the result to where it is described, and reaching the end of the
code does not create a `return`. Both `call` and an ordinary Structure call may return a value; the former ban "a
Structure launch has no result" is lifted together with `fncall`. One `catch` may contain shared DATA and several named handler CODE children.
Each admits an ordinary call with arguments and a result under the common function-call rules.
Failure delivery selects one handler and preserves its delivery scope and continuation after the entire `catch`;
an explicit ordinary call returns to its call site.
[named signature](LMX_semantics.en.md#fn-signature), [`return` in data](LMX_semantics.en.md#return-in-data),
[`catch`](LMX_semantics.en.md#catch-common-model).

<a id="declaration-selection"></a>
### Declaration selection: readings W and E

First the ordinary rules resolve the name of the callee and the set of its visible declarations; then a declaration
is selected only from the explicitly supplied material; then the selected variant is executed and implicit binding is
applied. The unit of selection is (a visible declaration, a reading of the explicit actuals, a map actual → formal).
There are two readings, and they are equal:

- W — "as written": the explicit actuals are matched to formals in the supplied form.
- E — "the single Structure expanded": exactly one actual is supplied, it is a Structure or a reference to one, and
  it is not supplied by an assignment to a formal; its immediate fields form the sequence of actuals. The expansion
  is performed once, one level deep, and the graph does not change. `f(arg := S)` creates no reading E.

There is no preference for a whole Structure, for arity, or for the first declaration found; E is not tried after W
fails. No candidates — a refusal; exactly one — it is executed without a second expansion; more than one — an
ambiguity error. Selection executes nothing: no assignments, no defaults, no `test`. The one implicit binding rule,
including autofill and external-place selection, does not take part in selection, rescue a rejected candidate, or restart selection.
This replaces the rule of 2026-11-18 "expansion is an attempt to find other signatures; a signature with one argument
expands nothing".
[Full contract](LMX_semantics.en.md#declaration-selection).

<a id="selection-examples"></a>
The contract notation in the table is analytic: it is not a new grammar for declaring overloads.

| Conditions | Call | Result |
|---|---|---|
| `f(int a)` and `f(int a; int b)`, `b` optional | `f(5)` | two variants, an error |
| `f(int a)` and `f(int a; required int b)`; the caller's `b` exists | `f(5)` | the first; the caller's `b` does not rescue the second |
| the same contracts | `f(5; 6)` | the second |
| only `f(required int b)` without a default; the caller's `b` exists | `f()` | no variant |
| only `f(required int b = 9)` | `f()` | the own default is admissible |
| only `f(int a; int b)`; the caller has `b = 6` | `f(5)` | selection without `b`; then an admissible autofill may fill `b` |
| `S` as a whole fits one formal; E does not fit | `f(S)` | W; `S` is passed as a whole |
| `h(int x)`; `Arg` contains `int: x 9`, whole `Arg` does not fit | `h(Arg)` | E with one field; `h` receives 9 |
| the fields of `S` fit two formals; whole `S` does not fit | `f(S)` | E; the selected fields are passed |
| W and E fit one declaration | `f(S)` | two resulting variants, an error |
| W fits one declaration, E another | `f(S)` | an error, no priority between them |
| `S` is explicitly assigned to a formal | `f(a := S)` | W only, no E |
| whole `C` fits `call(code)`, the fields of `C` fit `call(args code)` | `call(C)` | an ambiguity error |
| the same `C` is explicitly supplied as `code` | `call(code := C)` | no expansion; hidden `args` creates no second form |
| A named signature uses a nested data template | `SignatureName :: DataTemplate` | Left declaration identifier and one whole right DATA template; the receiver opens DATA into a declaration list without changing outer actuals; CODE W/E does not apply |

[The table in the semantics](LMX_semantics.en.md#selection-examples).

<a id="binding-places"></a>
<a id="dynamic-binding"></a>
### Receiving `dynamic` and ordinary logical places

The receiver opts into contextual binding: **a visible `dynamic` declaration permits fields of the caller namespace to override same-named lexical sources. The caller needs no modifier for reading or own-place filling; a direct dynamic write to its selected place additionally requires source `dynamic` and the ordinary lexical write rules.** Unmarked receiving names are lexical; an ordinary omitted input is not auto-filled merely because the caller has the same name. This is the existing common resolver and the ordinary declaration/place model. [Full contract](LMX_semantics.en.md#dynamic-binding).

`dynamic: int: x` combines dynamic permission with an ordinary explicitly typed declaration. `dynamic: x` is a full declaration with a computed type. In the actual DATA/parent either is an argument position; in CODE either is an ordinary own local. Reflection, signature matching and partial application retain that position and the written type computation. They must not omit it, pretend it is a free-name-only mark, or substitute universal `@`. Types are determined by the ordinary admitted actual/source rules, using the original declaration and its context.

`dynamic: x` has no separate non-dynamic counterpart with a computed type: type computation and receiving dynamic permission form one declaration. `dynamic: int: x` keeps dynamic permission and fixes int. This does not restrict computed values of explicitly typed variables or ordinary type expressions.

For `dynamic: x`, `type` in the received `{type value}` gives the actual type. Translation rejects a use if its required `satisfies` is known to return `0`. The interpreter checks the reached operation against the actual type. Native L3 checks any outstanding type requirement before that operation. Native L2 uses the type information it needs without a mandatory check at every use. [Computed type and admission](LMX_semantics.en.md#dynamic-binding).

**An omitted argument can be supplied by binding.** A current lexical DATA place needs no dynamic modifier; a source in another caller namespace requires receiving `dynamic`. A caller variable declared without an initializer can acquire its value in the frame and provide it through binding or an explicit actual. Its source graph stays uninitialized and cannot receive a write to that absent payload. This restates the ordinary call rule; selection, admission, existing own values and `required` remain in force. [Full clarification](LMX_semantics.en.md#binding-omitted-actual) and [actual LMX examples/check](examples/dynamic_binding/008_frame_value_binding.lm3).

<a id="binding-autofill"></a>
**Own input/local.** Explicit actual → own ready value/initializer → caller filling only for a dynamic empty receiving declaration → ordinary uninitialized/unresolved state. A computed initializer is not absent because it has not run. Own places keep their own writes. An explicit actual and a default are not replaced by a same-named caller local. Input requiredness still participates in ordinary selection; hidden binding does not rescue a rejected call.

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

<a id="shadowing-levels"></a>
### Shadowing of levels

The author's rule in the section on [declaration levels](LMX_semantics.en.md#shadowing-levels) is:

> A declaration at a nested level shadows the outer declaration of the same name. At one level there is nothing to
> shadow; the parent one is used.

The rule is applied through the owner of the declaration and the lexical scope, not through a coincidence of a string
anywhere in the body. An inner `Text x` shadows an outer `int x`: this is not a write of `Text` into the outer `int`
cell, and after leaving the inner scope the outer one is visible again with its own place, write mode, and receiving binding policy.
At the same level there is nothing to shadow: repeating a declaration works with the already existing place under the
receiver contract — a new right-hand side is evaluated and assigned, the absence of a right-hand side does not zero
the value, and there is no second cell. Sequential visibility is preserved: a use of `x` before a later own
declaration is resolved in the ordinary way through the outer context.
[Shadowing of levels](LMX_semantics.en.md#shadowing-levels).

<a id="inline-declaration-control"></a>
The [control example](LMX_semantics.en.md#inline-declaration-control) asks for this derivation:
the current frame has outer x = 5; a nested inline block declares a new int: x with no RHS/default; there is no
new callable invocation and the actual caller has no x. The new inner place is `uninit:int`. A lexical inline
scope does not become a new caller for autofill, so the outer local 5 is not implicitly copied into the new
declaration. A reached required check refuses the absent value; declaration alone supplies no zero. After
leaving the inner scope, the original outer x is still 5. This follows from the common caller-source and
shadowing rules, without an added initialization pass or another author decision.

<a id="retained-data-frame"></a>
### Reusing DATA while invoking CODE

The general CODE-nesting rule reuses the frame at the CODE level and deeper, except for the part local to the invoked CODE. Retaining DATA is a particular application of that rule: the shared namespace/frame part survives calls, while each invoked CODE keeps its own local part. Actual `parent(C)`, expected arguments, optional-input rules and the source graph are unchanged.

DATA is the selected CODE's actual `parent(C)`, possibly `0`. Every invocation has separate CODE locals/control/result. At any call depth, when the retained execution context already has an active frame for that DATA, its DATA places are reused; otherwise the ordinary call creates them. Same-level methods with the same active DATA are one example of shared argument places. A source-graph pointer alone does not share an activation across unrelated contexts or Threads.

Every call repeats the existing ordinary actual-selection, evaluation, binding, admission and applicable `required` mechanism over those places. An admitted explicit actual updates the shared DATA field in the namespace/frame, not its source-graph declaration/default. An omitted actual keeps an existing value or retained computed description; it does not reinstall a source default. Default, dynamic-fill and uninitialized rules apply where no source/value is established. Signatures, arity and optional inputs are unchanged; all DATA fields need not be passed explicitly. Calls do not restore old DATA values at return or copy them back into source graph. Recursive calls follow this same reuse rule, without a fresh-DATA exception; a caller can explicitly keep a needed old value in its own CODE local.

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
place. Later reads use that place's current value rather than invoking the initializer again; an executed repeated
declaration can explicitly obtain and assign a new value. A resulting reference does not automatically call its referent. For @: fptr `getFuncPtr()`, the explicit call `fptr("hello world")` first obtains the pointer as
needed and then calls the selected function. A direct source path only inspects the written source record;
it neither obtains a transformed namespace result nor runs a receiver. A computed declaration `int: field f()` is
the Structure `int`: the path to it is `D\int`.

DATA variables, const and Structure/callable declarations become visible from their declaration onward in the lexical DATA scope and below. A CODE local is visible within that activation’s reached control scopes, not as a captured field for another call; bare-name two-way visibility exists neither in DATA nor in CODE. A new branch local does not escape
the branch. Previously written code does not resolve a bare name to a later declaration; a written forward reference
or cycle is built only by direct hops from an accessible base over fields/slots, e.g. `S\[n]x`; the ordinary
clean-graph construction collects them. At entry the runtime fills only the arguments and executes CODE; a headed
record (`K: ...`) in CODE is a call.
In CODE, a reached same-level declaration int: x `bump()` evaluates/adopts the new RHS and updates the same place.
In DATA, repeated physical declarations remain separate occurrences addressed with `S\[n]x`.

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
distinction follows the resolved receiver contract and introduces no second parser.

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
receiver merely by a coinciding name.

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
    iteration := int(item numbers\next());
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

`sys\compile(S)` builds/checks the clean graph, translates to L1/C, runs the required build/test phase in interpretation mode on the graph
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

`sys\toLmx(Thread)` saves the selected Thread and serializable contents of its arena tables, including native/call
tables. After a same-platform restart, module/entry identifiers allow ready binaries to be reused without
retranslation. Tables are not silently added to arbitrary S; R0 is one particular Thread, not the only persistent
root.

<a id="field-streams"></a>
## Import, copy, and merge supply fields through the namespace

These receivers process only their explicit admitted sources. All three always use the ordinary CODE argument algorithm, independent of whether their result is consumed in DATA or CODE. A DATA placement does not make their source arguments DATA.

| Receiver | Argument role in every placement | Number of admitted sources | Output |
|---|---|---|---|
| `import` | CODE | One or more | Selected root constant declarations by original reference |
| `copy` | CODE | Exactly one | Copied fields |
| `merge` | CODE | Two or more | Composed fields |

The source record remains intact. DATA acceptance uses the namespace and does not replace an import/copy/merge
Frame with physical output fields in the clean graph. A terminal primitive declaration is represented there
as `{type value}`; it remains part of the full source. An unevaluated RHS remains its written form.

~~~lmx
Struct:
    merge(A B)
    merge(C D)
    copy(E)
~~~

Struct is an ordinary DATA declaration. The first merge composes A and B using A as its model; the second
independently composes C and D using C as its model; copy has only E. Their streams are accepted in source order.
Struct is not an implicit source or model, and the three operations do not share one hidden copy map. Their bare A/B/C/D/E references are source values, not implicit calls. Anonymous Structures work through that same algorithm:

~~~lmx
Struct:
    merge((int: x 1) (int: y 2))
~~~

The two groups are structural values, not calls merely because they are anonymous containers. Their contents can still contain explicit calls and computed initializers, processed under the ordinary contracts when needed. Grouping is not a special quotation mechanism that suppresses those calls, and CODE argument processing is not a blanket eager-initializer pass. These receivers use the same common algorithm without a DATA-argument variant.

Inside one merge, compatible overlapping fields replace values in the first source's model slots, preserving
their indices; new fields append. Across independently supplied streams, collisions use ordinary DATA
redeclaration/occurrence rules, not merge overlay. For example, an already written `int: x 1` in `Struct` does not
become a model slot of `merge(A B)`.

The short form `Struct: merge(A B)` has the same meaning as its vertical form. It does not introduce a special
“declaration by merge” syntax. `Struct: Existing` keeps its ordinary reference field and does not assign or expand
Existing.

<a id="stream-grouping"></a>
### A field stream and one explicitly grouped Structure

~~~lmx
f(copy(A))
f((copy(A)))
f(arg0 := (copy(A)))
~~~

The first supplies the copied fields to f's argument consumer. The second uses a written group to collect one
Structure; f then still applies ordinary W/E selection. The third supplies that whole Structure to actual formal
arg0, suppressing E. Groups survive even when empty or single-field: `copy(Empty)` gives zero fields, whereas
`(copy(Empty))` gives one empty Structure.

For an already declared compatible reference variable:

~~~lmx
struct := (copy(A))
struct := (merge(A B))
~~~

The grouping expresses one structural result. Ungrouped `struct := copy(A)` remains a stream consumed by ordinary
assignment rules; it is neither automatically the former single-container assignment nor automatically a syntax
error. A Structure declaration's name does not become assignable.

Ordinary CODE W/E applies to the source arguments of all three receivers in every placement, including inside DATA. Arity is checked after ordinary selection:
`merge(S)` is not forbidden by P0 merely because one source is written, since E may supply two or more admitted
sources. If W and E both fit, the result is the usual ambiguity error; import has no hidden preference for W.
The ordinary named-signature expression `Name :: DATA` separately reads its one right template in the DATA role. This declaration contract does not turn the source arguments of import, copy or merge into DATA arguments merely because their output is accepted in a DATA context.

~~~lmx
(a b) := copy(Pair)
(c b d a) := (a b c d)
~~~

For [group positional assignment](LMX_semantics.en.md#group-assign), `(a b) := copy(Pair)` and `(a b) := (copy(Pair))` consume the same two emitted fields when the source and targets satisfy the contract. The collector is optional for this sequence consumer. The grouper opens the left group and gathers references to its places back into one unnamed Structure; application adaptation passes it as the one `left` actual. By the type of `left` the operand `:=` recognizes a group of places, and the right group is its own arguments. Three sibling RHS groups remain three Structure values, not a recursively flattened stream. Obtain and retain all RHS values and check their count before the first target write; RHS names do not reorder targets and previous RHS effects are not rolled back. A function-returned Structure remains one value. Scalar `ptr := (copy(Pair))` still receives one collected Structure.

<a id="import-selection"></a>
### Import keeps original identities and parents

~~~lmx
Library:
    const: int: limit 10
    int: counter 0
    Settings:
        int: width 2
    PrioritySignature :: ([]char: name; return: int)

Other:
    Tool:
        int: value 3

Use:
    import: Library Other
~~~

Use's namespace receives limit, Settings, PrioritySignature, and Tool. User Structure declarations are
intrinsically constant without an explicit const. `Name :: DATA` declares a constant signature name under the same rule.
The mutable counter is not imported, and nested width/value are not lifted to the root. Root status follows the
ordinary DATA rules, including modifiers; it is not restricted to direct physical children.

Import preserves declaration identity, contents, original references, and parent. An imported method keeps its
original DATA parent. A constant Structure name does not make all its fields immutable. Repeated imported names
use ordinary redeclaration, not a special last-source-wins or merge rule.

`import(A Producer())` uses CODE arguments in every placement. A is a bare reference value; the explicitly written `Producer()` is called once when the source argument is consumed, and the returned source is filtered by the same constant-declaration rule. This also applies inside `Use: import(A Producer())`: parsing and source-graph construction do not eagerly execute the call or replace its receiver. Multiple computed sources keep left-to-right evaluation with no rerun during selection. `copy` and `merge` use this same ordinary argument algorithm.

A standalone import supplies its declarations to the current namespace. In `f(import(A B))`, the surrounding
argument consumer receives the stream; the caller namespace gets no second hidden import.
`f((import(A B)))` explicitly groups it, with ordinary W/E at f.

<a id="copy-relations"></a>
### Copy maps preserve graph relationships

Each copy/merge operation has one source-to-copy map spanning all its sources. Shared targets stay shared and
cycles stay cycles. Ordinary references and parent links are redirected to the corresponding copied nodes,
including necessary lexical chains. Fields are not copied as unrelated little graphs merely because output is a
stream. Grouping that stream neither starts a second copy nor redirects references back into the source graph.

The existing source domain includes admitted reference Arrays as well as Structures. Mutable fields are copied;
they do not disappear under import's const-only filter. Qualified independent: immutable branches and reusable
native implementation references retain their established exceptions. Access, ownership, and lifetime remain
ordinary. Separate receiver applications have separate maps.

Accepting copied fields does not redefine node as the stream recipient. Copied methods retain the lexical
relationships established through the copy map, and dynamic/lexical binding order stays unchanged.
The grouping container is a different Structure with its own slots, distinct from the copied lexical owner's
slots. Corresponding slots can refer to the same copied fragment without becoming one assignment destination.
Replacing the group's slot does not replace the owner's slot. To change the DATA or lexical state used by a
copied method, address its actual owner and intended field. When two routes follow a shared reference into
the same nested Structure, they can still reach that nested Structure's same slot.

Import supplies the original eligible declarations and preserves their original owners. Copy and merge
deeply copy the used graph and preserve the corresponding copied owners through one operation map.
Grouping either stream supplies a distinct container with its own cells; it neither performs another deep
copy nor becomes the lexical owner of the received methods.
[Composition](LMX_semantics.en.md#composition),
[field-stream observations](LMX_semantics.en.md#field-stream-observations).

<a id="factory-result"></a>
## A returned method and a copied product

In CODE, `@: add5 makeAdder(5)` explicitly calls the factory and stores its returned method;
`add5(1)` then calls through that reference. In DATA, `add5: makeAdder 5` is an ordinary Structure declaration and does
not run makeAdder. A returned method's free names use the general [binding order](#binding-places);
explicit node paths retain lexical meaning.

The following complete factory example uses copy for its one source and a written group for one returned product.
Blank lines close the three root declarations; none occurs within a continuing declaration.

~~~lmx
Product:
    int: payload 0
    return: int
    read:
        return: payload
    create:
        return: Product
        small:
            Product\payload := 10
            return: (copy(Product))
        large:
            Product\payload := 20
            return: (copy(Product))

add1:
    @: product Product
    return: int
    execute:
        return: product\read() + 1

Demo:
    return: int
    run:
        import: Product add1
        int: first execute(create\small())
        int: second execute(create\large())
        return: first + second
~~~

If the call `Demo\run()` is written in the same source right after `Demo`, a blank line separates it from the declaration. In executable context, `Demo\run()` is expected to return 32. A product retained after small reads 10; one retained
after large reads 20. These are acceptance expectations, not reported runtime results. The group collects the
copied field stream as one returned Structure under return's ordinary contract. The copy map preserves methods,
their lexical data, and shared internal references. The original Product graph still holds the written receivers;
explicit `Product\payload` writes have their normal graph-write contract. The stream recipient does not become node.
The prototype's `payload` is deliberately initialized persistent state, and finishes at 20 after the two factory calls. This is a write to an existing ready graph payload; it does not publish an originally uninitialized formal or a CODE-local frame value.

<a id="dynamic-fallback"></a>
## Dynamic and lexical sources

This numerical observation assumes an external receiving `dynamic` declaration and a lexical source record `x = 10`. An available caller place containing 25 supplies the dynamic read; explicit `node\x` still reads the source graph’s 10. A later independent call with a caller place containing 40 reads 40. A direct dynamic write to that selected caller place additionally requires source `dynamic` and ordinary write admission. With no permitted dynamic source, lexical lookup uses the applicable active DATA owner’s current place; only in the absence of such an owner does the source fallback supply its own working value from 10. The caller overlay, retained DATA frame and explicit graph path are distinct parts of the [common binding order](#binding-places).

<a id="message-conversion-context"></a>
## Message conversion context

The scheme `a → int` in Message A and `a → String` in Message B is not
LMX syntax. One method requiring `a` receives meaning from the current
Message; B does not inherit A's conversions merely through delivery.
A primitive `Foot → Meter` conversion does not establish `satisfies`
for two arbitrary Structures. A call may need distinct routes for its
`int → double` argument and `double → int` result, both available in that
Message's context.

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

### Groups are structural, application packaging is separate

The grouper reads the clean graph. In Expression, a graph reference atom to a Structure supplies one Array value when its target fails the operand template check. Translation rejects ambiguous interpretations before effects. Other reached Structures follow the name/actual-parent rule. References preserve the target's parent and context. Whole VALUE/TYPE/DATA positions retain their own contracts. [Classification rules](LMX_semantics.en.md#expression-structure-parent-guard).

`1 + ((2))` is 3 and `(1) + (2 * 3)` is 7: an Expression group contains one complete expression. Material `(1 2 3 4)` and nested `((1 2))` do not become implicit arithmetic. The same rule works on the tree of any source form, not only parentheses. A Structure received as a whole value stays one value; a graph received as CODE/Expression follows the same occurrence-role and name/actual-parent rules; `(copy(Model))` collects a field stream even when it emits zero or one field.

The grouper builds priority dependencies and current-level sequences. For a left-hand group of places, the grouper gathers the references in one unnamed Structure. Application adaptation passes one `left` actual and the right arguments as an Array of references in `right`. Thus `(a b c) := (a c b)` supplies one left PLACE bundle and three right values; `(a b c) := (f g h) (f g h) (f g h)` supplies three right Structure values. The general form `arg0 operand arg1 arg2 arg3` includes ordinary binary expressions, without automatic folding or shifting a missing left argument. Receiving contracts preserve DATA, NAME, TYPE, PLACE and RAW. [Full rule](LMX_semantics.en.md#expression-structural-grouping).

<a id="expression-priority"></a>
## Priorities, value dependencies, and assignment effects

**Shared implementation requirement, 2026-11-27.** The target has one main LMX parser containing the square subparser, which calls that same main parser for every expression and `{...}` region and resumes at its returned position. After parsing, every Expression consumer calls one shared implementation of semantic grouping. Duplicate parsers, independent binding algorithms and their tables are removed; independent scale adapters do not satisfy this requirement. Backend emission and actual preparation consume the common grouping result. [Architecture contract](EXPRESSION_ALGORITHM.md#single-parser-and-grouper).

The common expression mechanism uses C-like relative priorities, with right-associative assignment at the lowest level. Standard power has `sys\priority("**") = 131`, the least integer strictly above multiplication level `110` and the prefix-sign argument threshold `130`: `max(110, 130) + 1`. Its derived RHS minimum is `131`, which includes an equal-level power; increasing a level alone would not establish right associativity. The [full derivation](EXPRESSION_ALGORITHM.md#power-priority) uses the existing common binding policy, without adding a public field to the operand template.

| Expression | Grouping | Result for admitted integers |
| --- | --- | ---: |
| `a ** b ** c` | `a ** (b ** c)` | Depends on values |
| `2 ** 3 ** 2` | `2 ** (3 ** 2)` | `512` |
| `2 * 3 ** 2` | `2 * (3 ** 2)` | `18` |
| `2 ** 3 * 4` | `(2 ** 3) * 4` | `32` |
| `-2 ** 2` | `-(2 ** 2)` | `-4` |
| `2 ** -2` | `2 ** (-2)` | Selected numeric contract |

The existing asymmetric unary relationship is preserved. Depth and Array selection do not alter grouping: `.(depth)**` and `[**]` use the same power policy, whereas `**=` retains the low assignment priority. These are normative outcomes, not evidence of production support. Priority and value dependency are different questions: a receiver first obtains any needed result, even from an operation of lower priority, while that operation keeps its entire RHS.

~~~text
f(1 + v := 2 + 3)       → v = 5; one argument 6
f(10 * v := 2 + 3)      → v = 5; one argument 50
f(1 + (v := 2) + 3)     → v = 2; one argument 6
f(v := 2 + 3; 6)        → two arguments: named v = 5, then positional 6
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
## A user operand is an ordinary method

Operand discovery has no `sys\operand` registration or separate operand-name registry. Normal resolution finds a method whose
DATA matches the explicit structural header:

~~~lmx
operand_template:
    @: left
    int: depth
    []@: right
    const: int: PASS_ARGS_AS_IS
    const: int: PRIORITY
~~~

All five named fields are required. The actual method must have ready constant integer `PASS_ARGS_AS_IS` equal to
0 or 1 and a ready integer `PRIORITY` on the common scale before operator grouping. Missing properties acquire
no defaults. The mode and priority are independent; a special numeric priority does not encode raw mode.

The general template does not prescribe a result type. An expression consumer still requires an ordinary
compatible method result; a procedure cannot supply a value merely by matching this header.
A numeric specialization can require int targets and an int result:

~~~lmx
int_operand_template:
    @int: left
    int: depth
    []@int: right
    const: int: PASS_ARGS_AS_IS
    const: int: PRIORITY
    return: int
~~~

An ordinary satisfies check tests the written template; it does not add missing fields or install defaults.
Explicit composition can build a descriptor first, for example a DATA structure with `merge(Base Additional)`,
but that is a separate field-stream operation. Any method body explicitly included in a model is part of that
model's requirement; extra implementation fields absent from the model are not.

A signature remains a distinct positional contract. For example,
`TripleSignature :: (@: first; int: level; []@: rest; return: int)`
can match inputs named lhs/level/rhs by position. It does not establish operand discovery, for which the names left,
depth, right, `PASS_ARGS_AS_IS`, and `PRIORITY` are significant. Through such a signature-constrained reference, public labels map to positions;
hidden binding still uses the real candidate's names and DATA.

<a id="operand-values"></a>
### Prepared-value mode: PASS_ARGS_AS_IS 0

An operator application preserves one left reference or its absence, the optional middle actual depth, and an Array of right references. The following table shows the two sides; no modifier is supplied in these examples, so depth remains absent.
Containers remain one actual before the selected method applies its Array/role contract:

| Expression | left | right |
|---|---|---|
| `(1 foo 2 3 4)` | Reference to 1 | Three references: 2, 3, 4 |
| `(foo 1 2 3 4)` | Not supplied by this spelling | Four references: 1, 2, 3, 4 |
| `(foo A)`, with A an Array | Not supplied | One reference to A |
| `(A foo B C)`, with container values | One reference to A | References to B and C |

A missing left actual uses the ordinary optional/default/required/binding contract. It is not filled by moving the
first right value to the left. An explicitly supplied empty right Array and an omitted actual remain different.
Ordinary call W/E stays in its own scope; this packaging does not generally expand Arrays or strings.

The complete prepared-value example is:

~~~lmx
operands:
    @int: left
    int: depth
    []@int: right
    const: int: PASS_ARGS_AS_IS 0
    const: int: PRIORITY sys\priority("+")
    return: int
    add:
        return: \left + \right[0]

Example:
    int: n
    return: int
    calculate:
        import: operands
        return: (n add 3) add n
    demo:
        return: calculate(2) + calculate(5)
~~~

| Call | Expression | Expected result |
|---|---|---:|
| `Example\calculate(2)` | (2 + 3) + 2 | 7 |
| `Example\calculate(5)` | (5 + 3) + 5 | 13 |
| `Example\demo()` | 7 + 13 | 20 |

The outer add receives a reference to the prepared result of the inner add. Reading left again does not rerun the
inner expression. This example consumes one right value; a reusable binary method validates its right length
under the existing contract, while a variadic implementation must process every element itself.

The body returns an ordinary int, both for operator application and explicit call. A return of reference type
would instead return a reference with no hidden extra dereference. The logical result is not universally @.

<a id="operand-raw"></a>
### Original-occurrence mode: PASS_ARGS_AS_IS 1

Raw mode uses the same grouping rules but supplies original occurrences without evaluating them. They may be
names, literals, calls, assignments, or groups. General raw code therefore uses unconstrained references, not
`@int: left` as a promise that an unevaluated Structure will eventually become int.

~~~lmx
raw_operands:
    @: left
    int: depth
    []@: right
    const: int: PASS_ARGS_AS_IS 1
    const: int: PRIORITY sys\priority("+")
    return: int
    add:
        int: a sys\eval(left)
        int: b sys\eval(right[0])
        return: a + b

RawExample:
    int: n
    return: int
    calculate:
        import: raw_operands
        return: (n add 3) add n
    demo:
        return: calculate(2) + calculate(5)
~~~

`RawExample\calculate(2)`, `RawExample\calculate(5)`, and `RawExample\demo()` have expected results 7, 13, and 20.
The outer add receives original group (n add 3) on the left and original n on the right.
Its `sys\eval(left)` executes the group, including the inner raw add; its second eval obtains the right n.

`sys\eval(fragment)` enters the same value-evaluation mechanism. Each explicit invocation is a new evaluation;
two evals of an effectful occurrence produce two executions, each obeying once-per-evaluation rules. An occurrence
that the method never evaluates has no effects. A plain reference or dereference does not execute it.

The occurrence retains its original active context, including the relevant DATA for embedded assignment, binding,
and receiving dynamic permission. Passing it to a helper preserves this origin; the helper's own same-named n cannot capture the
argument's n. Transport does not supply a new caller namespace or invent a receiving dynamic declaration. Retaining a reference does not extend or restore an expired activation. A persistent computation
must use the ordinary callable/DATA and explicit copy/merge contracts. No second parser, VM, or permanent graph
cache is introduced.

<a id="operand-references"></a>
### References, storage, and explicit addresses

A method name supplied as a value denotes a reference; `add()` is an explicit call and `a add b` is operator use. A named Structure reached by CODE/Expression traversal follows the [actual-parent guard](LMX_semantics.en.md#expression-structure-parent-guard).
Taking `@add` produces a numeric address. Prefix `\` follows a reference and never means `sys\eval`.

~~~lmx
@: ptr SomeStructure
int: address 1 + @SomeStructure
~~~

The first line uses the ordinary reference contract; the second explicitly performs address arithmetic.
An ordinary storage reference points to the value, whose TypeRef lies immediately before it under the
[L2 record contract](L2_spec_en.md#value-record). A reference to a container points to its descriptor, the value of the container's record with the TypeRef before it.
A packed `Array<int>` is not an Array of references. Native temporaries that need a storage reference use the
common typed-value representation; a raw machine address is not passed off as a tagged record.
Neither mandatory copies of all values nor a new per-value wrapper type follows. The prefix cell is one TypeRef wide:
from a genuine initialized record-value address p, read once at
`byteAddress(p) - sizeof(TypeRef)` to obtain the system description address.
This explanatory ABI formula is not a new LMX receiver. The width follows the
reference ABI, not a fixed four bytes or universal sizeof(size_t). Uninit has no
payload to address; dense elements and arbitrary native locals have no such
individual prefix. [TypeRef layout](LMX_semantics.en.md#type-reference-layout).

<a id="operand-name-priority"></a>
### Name strings and priorities

`sys\name(foo)` returns the ordinary LMX char Array "foo", even if foo is undeclared, a variable holding 42, or a
method with an effectful body. It consumes the written identifier, not its value or target. Exact identifiers use
their normal unescaped content; an empty exact identifier yields an empty Array. A string stays one argument in
`f(sys\name(foo))` or `f(a := sys\name(foo))`. No trailing NUL is part of the LMX string.

`sys\priority("+")` and `sys\priority(sys\name(foo))` resolve the named accessible operand and read its ready `PRIORITY`.
They do not invoke its body or register its name. Equal string contents give equal lookup behavior without
requiring canonical-string address identity. The "+" query selects the addition priority, not a contextually
guessed unary priority. Missing or ambiguous operands cause ordinary resolution errors, rather than a fictitious
priority. The named signature is `PrioritySignature :: ([]char: name; return: int)`, distinct from the ordinary
PrioritiesTemplate explained [above](#fn-signature).

The [operand observations](LMX_semantics.en.md#operand-observations) give the full acceptance matrix for these
templates, argument modes, effects, priorities, strings, and signatures.

<!-- receiver-integration-2026-11-22 -->
<a id="general-receiver-guide"></a>
## General receivers: values, records and callable factories

One operation has receiver and operand spellings under its canonical name.
For example `unique(xs)` / `xs unique` use optional shared default equality,
`some(x) bind half bind half` hides typed-record packing in the adaptive
constructor, and `type(x)` / `x type` query the same actual physical type.
`` `->`(A; B) `` / `A -> B` describe an A-to-B signature; result is always last.

Group the complete signature expression when that makes the declaration clearer:

```lmx
f :: (int -> int int)
```

The direct spellings produce the same description. Expression is CODE,
and `::` remains a signature-declaration receiver with its own NAME and
description contracts. Its priority `sys\priority(":=")`, below
`sys\priority("+")` of `->`, groups the whole constructor. This is not field expansion inside a group.
The [context rule](LMX_semantics.en.md#receiver-context-invariance) also preserves
the contracts of `const`, `dynamic`, `return` and system queries. Explicit DATA
formal declarations keep their unexecuted initializers. Ready signatures keep
their positional profile, not a new interpretation of service fields.

The following independent examples are normative targets; runtime is **NOT_RUN**.

| Form | Target description or retained argument shape |
| --- | --- |
| `fFlat :: int -> int int` | Two int inputs, int result |
| `f3 :: (int -> int int int)` | Three int inputs, int result |
| `fNested :: int -> (int -> int)` | One int input, one callable result |
| `` f0 :: `->`(int) `` | No inputs, int result |
| `fModel :: int -> Model` | One int input, the whole valid named Model as result |
| `int -> (int int)` | One right group; its TYPE admission is separate, and it is not the flat two-occurrence right side |
| `int -> ()` | One present empty right Structure; it is not the nullary form |

Full TYPE models and computed signature descriptors remain whole under their contract. A left group alone proves no TYPE-list opening; `(int int) -> ((char char))` is not a basis for erasing an inner model. DATA template initializers remain unexecuted. See [signature grouping](LMX_semantics.en.md#signature-grouping) and the [common structural grouper](LMX_semantics.en.md#expression-structural-grouping). No constructor-specific grouping profile or automatic currying is introduced; parser, translator and runtime execution are **NOT_RUN**.

The source-form role chooses a declared representation of one family, after
which ordinary overload selection applies. Maybe, Result and Array do not become
interchangeable merely because they share Structure storage. Whole-value capture
does not expand a nested Array and does not erase a reference result.
The [complete monadic example](MONADIC_OPERATIONS.md#7-полный-пользовательский-пример)
retains all declared failures.

The [receiver chapter](LMX_semantics.en.md#functional-receivers) and
[public API](patterns/LMX_Fn_Receivers/API.md) describe the core implementations.
The [common inventory](CORE_FUNCTIONS.md) lists every direct public function.
The kernel exposes these names through its ordinary constant namespace;
application code needs no `import: fun`. The method still receives its actual
parent's DATA. Word names follow lowerCamelCase; symbolic names such as `->`
use their exact identifiers in receiver calls.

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
composition, for example `throws: copy(Steps\throws)` with an explicit source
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
`+`(a; b)

items[next()]++
`var++`(items[next()])
```

Each pair shows alternative spellings. The second pair determines the indexed
place once and returns its previous value after incrementing it. `++var` returns
the new value. `var` is the sole argument slot in the operation name; exact
`` `++counter` `` remains an unrelated whole identifier. The existing `@`
receiver remains unquoted in its ordinary use.

```lmx
[]int: values [1 2 3]
@: selected compress(source := values; mask := values > 1)
@: joined concat(parts := (values; values))
@: found index(items := values; accepts := Positive\run)
```

Here Positive\run is an ordinary predicate declared by the example's caller. Found is Maybe, not an index sentinel. Values has dense int storage; selection retains that storage profile. `[]: pending` is uninitialized, while `[]int: []` is a ready empty value. `[]@int` and `@[]int` differ. Use `@node\x`, not the compact declaration `@(node\x)`, for the address of a graph field. [Full examples and contracts](CORE_SEQUENCES_REGEX.en.md).

```lmx
wholeMatch(utf8Text("AB-09"); (then (within("A"; "Z") times 2) "-" (asciiDigit times 2)))
```

The Pattern is assembled by ordinary operands. The text is literal, the view explicitly chooses UTF-8 scalar positions, and wholeMatch tests the whole input. Builder evaluation is distinct from matching; no regex-string parser is implied.

The common depth transport accepts a signed integer and preserves absence. A custom method may interpret it as another setting and need no Map. Zero-as-maximum, nonnegative depth and the d<=Array-rank check belong to the selected standard Array traversal profile; they are not universal syntax or transport restrictions.

[Traversal depth](OPERATOR_DEPTH.en.md) is the optional middle input left/depth/right. Plain Map and explicit depth=0 select maximum depth. Positive N traverses N outer logical axes and invokes the selected base handler without automatic remapping. rank remains the number of Array axes. Absent depth is retained for whole-profile selection. `:=` is pointwise assignment; `.:` broadcasts into a slice. [Full contract](TENSOR_EXPRESSIONS.md), [bracket subparser](BRACKET_SUBPARSER.en.md).

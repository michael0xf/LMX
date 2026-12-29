# Lingvamyxa (LMX): semantics through examples

LMX uses one notation for data and programs. To understand a form's effect, identify who reads it: one method expects a finished value, another a place name, and another a structure to execute later. These distinctions are explored through examples here. The [semantics](LMX_semantics.en.md) and [grammar](LMX_grammar.en.md) give the complete rules.

<a id="graph-records-and-execution"></a>
## Notation and its execution

The parser establishes boundaries of structures and groups. The graph builder turns primitive spellings into value records. The resulting **clean graph** contains both data and executable forms.

Finished primitive declarations retain a compact type-and-value representation. An uninitialized primitive has an absence description but no value bytes. Absence therefore does not become numeric zero. Direct accesses through `\` and `[]` follow ordinary structure and array rules. See [representation and execution](LMX_semantics.en.md#pure-graph-and-execution).

## Links, pointers and arrays

A **pointer of type `lmx`** is a typed pointer to the Array representing an LMX Structure. In `entries :lmx myArray`, `entries` points to that same Array without copying its storage. The form `link :lmx @Model` checks the target type and refers to the existing Model. When a link, the mention of a Structure by its name, participates in an expression or is passed as an argument, its target retains its own group; a variable of type `lmx` is read like any pointer variable: its value is the address it holds.

`@ptr`, where `ptr :lmx @Struct`, obtains the variable’s place address, just as `@p` does for any pointer variable. `@Struct` addresses a directly named Structure. Postfix `@` dereferences: `@ptr@` gives the value of ptr. A typed Array pointer supports the target’s operations; a pointer role receives the pointer’s value and TYPE. `[]lmx`, `[]@` and `[]int` store pointers to Structures, void pointers and ints respectively. [A link and a variable](LMX_semantics.en.md#lmx-link).

Operations through a pointer use its target, while assignment to the pointer itself changes its stored address. The right side is evaluated once and checked against the pointer requirement using `satisfies` and the conversion table. For example, with `p :@int`, `p := 16384` proposes address 16384; it does not write integer 16384 at that address. Null address 0 follows ordinary admission.

To write a scalar target, select its dereferenced place. Array assignment copies elements from source storage into existing destination storage; for example, `entries :[]@` receives its own copy of the elements. A field declared `entries :lmx myArray` keeps a link to the same Array. A failed address check does not redirect assignment to target contents. [Full pointer contract](LMX_semantics.en.md#pointer-assignment).

Structures, sequences and callable values can be combined with common methods. These are developed further under [types, sequences, patterns and adapters](CORE_SEQUENCES_REGEX.en.md).

<a id="data-receiver-execution"></a>
## Preparation does not execute the program

The builder knows every built-in operator and uses the common grouper. Thus `2 + 2` yields `4` in a declaration, a call argument or a method body. A finished primitive always enters the graph as a `{type value}` record.

```lmx
Sample:
    step :int (2 + 2)
    run:
        show(step + (2 + 2))
```

Assume `show` takes one `int`. `Sample\step` already holds `{int 4}`. Inside `run` the second four is ready too. The call to `show` and addition involving the variable `step` await execution. In `step := 2 + 2` the builder would prepare the right operand and the write to `step` would occur when execution reached the assignment.

In `Numbers: 7 0x7` the numbers are equal but their names differ. The common name table associates `7` with the first slot and `0x7` with the second. This makes a number accessible by position and by name. In `Numbers: 7 7` an occurrence index distinguishes the two. The declared field `step` keeps its own name. [Graph leaves](LMX_semantics.en.md#primitive-graph-values).

During a call, its local values and bindings form a **namespace**. Computations and result acceptance use these places. Explicit operations change the source graph; a new activation does not create a hidden copy of it. An explicit `copy` or `merge` result remains an ordinary program value.

A program consists of its graph and a binary image of compiled methods. Root entry R0 is a compiled C method with a local pointer to its graph, including when the interpreter is used. Source nesting and order determine `parent` relationships, element count `length` and `storage` contents.

Call preparation finds input declarations under DATA, CODE and modifier contracts. It does not traverse arbitrary nested branches. When a consumer explicitly requests fields from `import`, `copy` or `merge`, the common execution mechanism handles that request; source parsing does not invent it.

~~~lmx
mark()
y :int makeValue()
~~~

Preparation does not move `makeValue()` before `mark()`. The declaration executes when reached in CODE, or obtains
its value when the DATA contract demands it. A supplied actual suppresses the selected receiving place's
initializer. A declaration supplied as an argument is a DATA Structure: ordinary argument mapping supplies that
Structure without calling it, as explained [below](#declaration-arguments).
See [call frames](LMX_semantics.en.md#call-frame-20261115).

<a id="source-level-completion"></a>
## Reading indentation and return

The parser places each written form by its indentation and the common structural boundaries. A dedent to any established level completes the intervening blocks in both DATA and CODE. An explicit closing word or fence is optional, even after several nested levels. In a method body, if, else and a following return at the same indentation are siblings; the return executes after either branch.

A return in DATA describes the result contract. A return inside CODE performs the return from that callable:

```lmx
SquareData:
    x :int
    return: int
    square:
        return: x * x
```

The outer `return: int` describes the result, and the inner `return: x * x` produces it. Each occurrence has the role of its own written context. A headed form in CODE calls its target, so a return following that call at the same body level acts in the enclosing callable.

`end` is an ordinary source occurrence; its optional closing meaning is handled semantically. A fence of 3–80 dashes remains an explicit boundary. Blank lines, paired delimiters and protected text retain their own structural rules. See the [complete positive example](LMX_semantics.en.md#completion-semantics) and [parser boundary](LMX_grammar.en.md#parser-semantic-boundary).

<a id="blank-line-blocks"></a>
## Blank lines are full block boundaries

A blank physical line outside shielded content completes the current syntax block to the current document root,
under the common structural-boundary rules. Its indentation is irrelevant. It creates no field, anonymous Structure, executable instruction, or return.

~~~lmx
First:
    Child:
        value :int 1

Second:
    value :int 2
~~~

First and Second are siblings. Within either continuing block, use consecutive nonblank lines; an indented line
after a blank cannot resume the closed body. A line containing a comment or level dots is not blank. Blank lines
inside a permitted literal or raw comment remain its contents. An unmatched internal paired delimiter causes an
error at the boundary; a blank line cannot supply its missing closer. Inside Mix, a blank line closes only the local document block; the surrounding Mix delimiter retains its role. End of file also completes the last ordinary block. These rules let emitted text be read back with its structure preserved. [Structural boundaries](LMX_grammar.en.md#levels).

<a id="admission-stages"></a>
## Admission and build checks

The flat formal `a :[]int` admits a `[2][3]int` matrix, and `length(a)` is 6. See [the direction of type admission](LMX_semantics.en.md#admission) and [the converse example](ARRAY_STORAGE.en.md#array-admission).

| Stage or execution path | What happens |
|---|---|
| Compiling a call with a statically known candidate | Applicable interface requirements are checked without executing the candidate body, initializers, or `test`. |
| Build/test phase, interpreted on the graph being accepted, after the clean graph and L1/C and before machine compilation | Checks reached through the ordinary build/test method contracts execute; their checkers may call candidates. This is not recursive discovery of every nested DATA test. |
| Reached interpreted call | The interpreter invokes standard `satisfies` for admission, including the checks required at that receiving site. The result is cached and reused within its applicability. |
| Prepared native call | Native L3 reuses applicable admission results and checks the operands of the operation it reaches, within the [limit of automatic checks](LMX_semantics.en.md#automatic-check-limit). Native L2 runs `satisfies` after compilation only when explicitly called. |
| Explicit `satisfies` | The written operation executes in both native and interpreted code. |
| First required check returns `0` | That admission stops immediately; its remaining checks do not execute. |

`satisfies` checks used fields at every nesting level explicitly accessed by Consumer and primitive compatibility under the actor's conversion table. If `test` is specified, it executes `test` — the analytical part of typing. The `satisfies` result, including executed `test` checks, is cached; results established during compilation are already in the cache. The interpreter and native L3 check reached operations within the [limit of automatic checks](LMX_semantics.en.md#automatic-check-limit). [Native L2](LMX_semantics.en.md#native-l2-addresses) runs without runtime checks. For `const: a :int 5` the translator can substitute `5` directly. Reading `a` then requires no graph access.

`sys.check`, `sys.checkL3`, and `sys.translate` do not execute application code or tests; `sys.compile` includes an explicit build/test phase without launching the graph's application entry. See [interface checking and test](LMX_semantics.en.md#admission).

The common kernel maintains a separate table of completed directed TYPE-pair checks. Stable full
requirements reuse their completed result under the applicable type/conversion context, including
between calls. This does not preserve a concrete field/namespace map or replace the checks
that an operation makes of its own operands. An in-progress recursive pair is not a completed positive result.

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
## Single declarations and variable groups

```lmx
x :int 5
int: a := 1, b := 2
```

The first record declares one place x. The second keeps two variables in an int type group. In the graph, x is a direct named field, while int is a dense `[2]int` whose a and b names come from the common `address → name` table. During execution, the group names are visible to the frame under the ordinary rules.

```lmx
Counter:
    current :int 0
    limit :int 12
```

Published fields use single declarations: `Counter\current` and `Counter\limit` are reached directly. Other existing groups of two or more variables stay grouped. In `int: a b c := 1`, only c has default 1; a and b use the ordinary filling sources. An actual argument suppresses its default. An unfilled required place is an error.

```lmx
Model:
    value :int 5
Holder:
    Model: value
    model :@Model @Model
```

`Model: value` inside Holder declares an ordinary Structure containing the written content, not a variable of type Model. Variable model is a typed pointer. Primitive and computed types have declaration operators; an ordinary user Structure does not acquire such an operator merely by existing. CODE admits the same single form `local :int 5`.

### One algorithm and implementation selection

```lmx
Identity:
    T :lmx
    arg :T
    return: T
    identity:
        return: arg
```

An ordinary generic call substitutes its type-description argument under the common rules. One algorithm obtains the type of arg and its result from T. An independent `T2 :lmx` remains possible; no unspecified `any` type is needed. Several inputs retain the grouped form.

```lmx
Arithmetic:
    T :lmx
    T:
        a
        b
        c
    return: T
    calculate:
        return: a * b + c
```

A computed type retains its source expression, and its concrete description is created afresh in the current frame's local type descriptor. Group storage `[3]T` is created after its type and values are available. Type reference T is not a call of the type it describes.

```lmx
light:
    case:
        int:
            return: int
            white:
                return: 255
        double:
            return: double
            white:
                return: 1.0
```

`light\(choose(type(pixel)))\white()` selects the white level. `case` makes the direct int and double heads branch Structures. It does not apply further down. `choose` selects the first matching case branch: by primitive base type or by `satisfies` for a Structure. It returns the transition pointer, and its name resolves in the current frame.

`switch(name)` selects by branch name. `dispatch(methods, code, args)` selects and invokes the applicable code method from repeated cases, returning the call result. That result does not stand in for a path pointer.

<a id="ordered-type-path-example"></a>
### Successive steps and array arguments

`type`, `choose`, `switch` and related operations accept one value or an array of values. Separate computed path slots remain separate steps, while `callable((a b c))` passes one group as one argument. Grouping preserves this boundary distinction rather than inferring it from formal arity.

### Returning the address of a local result

```lmx
Half:
    right :@int
    return: @int
    half:
        return: @(right@ / 2)
```

The quotient is evaluated once. Storage for the returned local result is preserved automatically. See [return semantics](LMX_semantics.en.md#returned-local-storage).

<a id="sized-array-declarations"></a>
### Explicit axis sizes and an optional declaration name

The element type may be omitted. `[](3)` describes a void Array with three unspecified axes, while `[]([2 3])` describes extents 2 and 3. Adding a base, as in `[](3)int`, supplies the element type. The group after `[]` always gives a rank or extents; it does not become an element model when no base follows.

One element of an untyped Array occupies one C byte, `sizeof(unsigned char)`. Such an Array can therefore store arbitrary flat data byte by byte. It differs from the pointer Array `[]@`.

The declaration `[](3): volume` creates a dynamic instance with three axes. Missing extents are not guessed; length and allocation follow the ordinary Array rules. [Complete forms](TYPE_DECLARATION_FORMS.md#omitted-array-element-type).

These independent declarations produce the same ordered payload, with distinct written type requirements:

```lmx
var :[][3]int [1 2 3    4 5 6]
var :[][]int [1 2 3;    4 5 6]
var :[][]int [[1 2 3]  [4 5 6]]
var :[][3]int [1 2 3
              4 5 6]
```

These examples produce the same ordered flat payload, but their complete
left requirements are different: `[][3]int` retains width 3 and derives the
other extent as `6 / 3`, whereas `[][]int` leaves both sizes unspecified. Explicit row boundaries validate rectangular input and flatten it; they do not
become persistent shape metadata or specialize TYPE. To retain shape `[2,3]`
write `[2][3]int`. `[][]int` and `[](2)int` are the same normalized type, while
`[2][3]int` and `[3][2]int` are different types even at the same total length.

An ordinary newline within the bounded initializer is whitespace: it adds no
row or declaration boundary. Omitting the name yields an anonymous initialized
value of the same written requirement. An omitted initializer still creates the
instance descriptor: incomplete sizes select dynamic storage; fully specified
axis lengths allocate fixed storage immediately. Primitive elements need not
thereby receive initialized values.

A flat initializer supplies elements but does not always determine every extent. For example, `[][]int: [1 2 3 4 5 6]` stores six numbers without choosing between shapes `[2,3]` and `[3,2]`. Flat operations are immediately available. A missing extent becomes an error only for an operation that needs it.

When exactly one axis is unknown, its extent follows by exact division of the length by the positive product of the other extents. Thus `[][3]int: [1 2 3 4 5]` is invalid. Contradictory rows, violations of specified extents, and negative or noninteger extents are also rejected; padding and truncation do not repair the shape.

A zero extent cannot determine another unknown axis. `[0][]int: []` and `[][0]int: []` are valid but incomplete, whereas `[2][0]int: []` is fully specified. The [shape inference rules](ARRAY_STORAGE.en.md#shape-inference) connect these cases to the requirements of individual operations.

```lmx
[][N]int: [1 2 3 4 5 6]
[2][5]int: [[1 2 3 4 5] [1 2 3 4 5]]
[2][5]Struct: [[a b c d e] [e d c b a]]
[2]Struct: [a b]
var :[2]Struct [a b]
var :[]Struct [a b]
```

Struct denotes the element requirement; a through e are admitted existing
values. `[2]Struct` means “Array of Struct of length 2”; its anonymous initializer
creates that value, while the NAME form initializes var. `[]Struct` retains an
unspecified length. `var :[2]Struct` may describe a formal without its own default. It is filled under the ordinary argument rules; once materialized, the fixed Array has two elements and no capacity.

The extent N can be an ordinary expression: `[][width + 1]int` or `[rows()][cols()]int`. The common parser reads the entire bracket content. For example, `[][sizes[axis]]int` obtains its extent by indexing, and `[][length(row)]int` by a call. These inner operations do not themselves add Array axes.

When the type requirement is consumed, each extent expression is evaluated once in written order. Its result must be a nonnegative integer. An absent, negative or noninteger extent is an error. The initializer must match the specified extents; missing axes and shape mismatches follow the rules above.

The similar-looking assignment has a different consuming role:

```lmx
Struct[2] := [a b]
```

This writes to the third element of an existing indexed value. The binary
`:=` requires spaces on both sides and never declares a sized type. Here Struct is consumed as
an indexed value; in the earlier declarations it is consumed as a full TYPE
requirement. Role selection precedes evaluation, without trial index execution.

`[N]T` contributes one axis of size N; `[](N)T` contributes N unspecified
axes; `@(N)T` contributes N pointer levels. Rank and pointer-depth counts remain
positive, while an extent may be zero. A fully constant requirement has a shared
immutable system TYPE description. Equal constant requirements reuse its TypeRef.
A computed requirement preserves its original structural expression and lexical
bindings; evaluation in each Frame creates a fresh local description. Matching
computed and constant requirements does not require the same descriptor address.
Initializer lengths/rows, variable names and reserve are not part of type identity.

Known extents come from that description; a single missing
extent can be derived from current length only when unique. There is no hidden
per-instance shape entry, and the original initializer is not runtime metadata. A fixed Array has no capacity. A dynamic Array may omit its separate reserve
entry when capacity equals length; otherwise only that optional entry is needed. Reserve never changes TYPE.

Generic admission does not
retag a value or discard its full original requirement. Size-changing operations
respect written bounds. Checks of current access geometry or bounds do not
permit narrowing admission when the actual type does not establish the
receiving size requirement. See [canonical types](ARRAY_STORAGE.en.md#array-profiles) and
[representation](ARRAY_STORAGE.en.md#side-metadata).

A declaration establishes a new place. Same-named declarations at one level are allowed and remain distinct; when the considered set contains more than one such declaration, an explicit `(i)` is required to select it in a path, Frame, call or named actual. A repeated declaration does not become an assignment; use `:=` to write the selected place. Reexecuting one source form keeps its ordinary behavior. Nested levels retain shadowing. After evaluation, identical Structures and literals also remain separate occurrences. A form with the place in an outer head, such as `x: int: 5`, does not declare int x: in DATA it declares an ordinary Structure x, and in CODE it calls x. [Declarations](LMX_semantics.en.md#receiver-args-only).

A declaration `x :int` without a value stores only the absence description `uninit:int` in the graph; it has no value bytes. An executing call can create and fill its own local x cell while leaving the original record without a value.

This explains the difference between two stores. Local `x := 5` fills the call's place, whereas `S\x := 5` addresses the source graph, which has no room for that value, and is rejected. If the field already held a value, as in `x :int -1`, `S\x := 0` is allowed under the ordinary assignment rules.

The distinction also applies to pointers that admit absence. An Array obtains its instance descriptor when its place is filled. A supplied argument skips the default; a missing required value is an argument error, not an implicitly constructed Array. An absent value differs from zero. [Complete storage contract](LMX_semantics.en.md#uninit-zero-payload).

<a id="header-receivers"></a>
## Header and service tables

Lmx's flat header contains parent/length/storage. Here `S` is an array value or an existing reference to a Structure. `parent(S)`, `length(S)`, and `sys.storage(S)`
load these fields directly. `sys.native(S)` returns the native descriptor of variants from the table
`{Structure address → descriptor}`,
or 0; for a dynamic Array `sys.capacity(S)` returns length when no reserve entry exists, or reads that entry.

Fixed Arrays have no capacity and this query is inapplicable. All five no-argument forms
select the data of the current call; code requires an explicit argument. Reading neither compiles nor invokes native. `sys.changeParent(@Struct, @Parent)` changes the `parent` field. The `moveField` method moves an already named Structure in the lexical tree, preserving its name; no new name-table entry is needed ([norm](LMX_semantics.en.md#system-change-parent)).

A system method obtains a name from a known address. The reverse direction requires a search: names may repeat, and the graph catalogue prepared during compilation records their occurrences in the database. The store `struct[5] := @newField` only changes the selected element; use `sys.changeParent` for a parent-only change or `moveField` for the complete move. [Names and field moves](LMX_semantics.en.md#field-name-keys).

These resolved methods retain their contracts in DATA and CODE; merely storing or inspecting a source form does not execute it ([context invariance](LMX_semantics.en.md#receiver-context-invariance)).
For example, the path `D\length` (`D` is the data Structure) selects a user field while `length()` reads the length
of the call's data. The parameters of `call` are named `args` and `code`; the lexical context is selected by service root `\`.

An `lmx` value points to the Array representing its Structure. The form `entries :lmx myArray` keeps the address of that same Array and preserves its element types. Array assignment copies elements from source storage into existing destination storage; it does not copy the Array header or rebind a pointer. A typed pointer to Array supplies its target in an Array context, while a pointer context keeps the pointer value and its TYPE. A raw `[]@` element remains an address; reading it as a pointer of type `lmx` requires the ordinary address and target-type checks. Ordinary `[]T` stores T directly. An ordinary Array's canonical TypeRef follows its complete declared requirement, including rank and explicit extents. `[]int` with length two and three has the same type; `[][]int` equals `[](2)int`, while `[2][3]int` differs from `[3][2]int`.

Resizing is explicit: `sys.resize(S,n)` changes dynamic length within the original type and axis constraints, while `sys.reserve(S,n)` changes only spare storage. Fully specified axis extents, including zero, create a fixed Array without capacity. Any unspecified extent selects dynamic storage.

A dynamic Array's reserve is proportional to the written axes; the language prescribes no numerical multiplier. When capacity equals length, a separate reserve entry may be omitted and its query returns length. A dynamic resize may move the storage while retaining the descriptor and TypeRef.

Ordinary assignment obtains the right-hand side first and copies its elements. A destination of a fixed length takes an Array of exactly that length. A destination without a fixed length takes any Array and gets its length ([rule of lengths](ARRAY_STORAGE.en.md#array-lengths)). The destination's descriptor, parent and type remain unchanged.

`type(arr)` returns an `lmx` reference to the shared descriptor of the Array’s declared type.
Reserving storage, admitted resizing and copying elements preserve the reference.
For `arr :[]int` and `p :@[]int @arr`, the query `type(p)` gives `@[]int` and `type@(p)` reaches the Array
and gives `[]int`. Assigning `p := 0` preserves the pointer type. Now `type@(p)` gives `nil`.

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

For an ordinary Array/Structure value S, `sys.descriptor(S)` returns an ordinary Structure of three actual parent/length/storage field addresses:
Lmx **, size_t *, void **. Omitting the argument selects the data of the current call, including inside control bodies.
This value-overload result covers the primary header only; it exposes neither native call data,
shared type/shape metadata nor an optional reserve entry. Reading it does not
allocate a secondary descriptor. A direct length write must still preserve fixed-size invariants or dynamic capacity and the written type constraints.

With d = `sys.descriptor(S)`, `(d\length)@ := n` directly changes S's length; `d\length := p` changes
the pointer in d itself. The first example does not allocate storage; `sys.resize` performs a consistent
resize. There is no header copy, proxy, write-back, or special assignment.

Ordinary typed dereferences and paths permit reference/function-pointer writes; restricting changes
to a bare Structure name does not restrict a path. Pointer depth is an arbitrary finite value, and the number of axes of an array is [bounded by `size_t`](ARRAY_STORAGE.en.md#array-limits); address lifetime remains ordinary. [Exact form](L2_spec_en.md#get-descriptor).


<a id="get-type-descriptor"></a>
### The shared system descriptor of a type

`type(var)` returns an `lmx` reference to the declared type of the place. For an Array, primitive or pointer this is a shared descriptor. A Structure is its own type. Admission through `satisfies` preserves the place’s type. `type@(ptr)` follows the whole chain to its terminal type and returns `nil` for a null address anywhere along it. Thus `type(@double)` gives `@double` while `type@(@double)` gives `double`.

| Argument | Result of the existing `sys.descriptor` method |
| --- | --- |
| Canonical system TYPE Structure selected by TypeRef | The same canonical immutable Structure. This more specific contract has priority over ordinary Structure handling. |
| Ordinary Array/Structure value S | The existing Structure of three actual primary-field addresses. |
| Omitted argument | The existing current-DATA value contract. |

This priority follows the canonical system TYPE contract, not a user field name,
apparent field layout or capitalization. An arbitrary integer is not accepted as
a TypeRef. A user Structure that resembles a type description is not silently
promoted to this branch.

```lmx
obj :[]int [1 2 3]
savedType :lmx type(obj)
@:
    valueFields := sys.descriptor(obj)
    typeInfo := sys.descriptor(savedType)
    currentTypeInfo := sys.descriptor(type(obj))
    primitiveTypeInfo := sys.descriptor(int)
```

Here `obj` is a typed array value. `savedType` already refers to its type
description; `typeInfo` retains that identity. The description exposes primitive
or element storage, rank and the axis constraints written in the normalized
TYPE and compatibility relationships.
Unspecified axes stay unspecified. Neither inspecting a type nor observing
initializer rows manufactures per-object shape metadata.

`sys.capacity(obj)` reads a dynamic Array's optional reserve entry or returns its length if that entry is absent. Fixed Arrays have no capacity. Every Array has its primary descriptor in value. Every mentioned Array TYPE has a shared canonical description, including the target TYPE behind `@[]int`; pointer-only declarations and TYPE inspection do not create an Array instance or execute an initializer.

A fresh lookup after graph replacement reads the new record. Rebinding `p`
changes the target of `type@(p)`. The variable retains its declared `type(p)`.
System TYPE Structures themselves have a finite
bootstrapped meta-description: `type(savedType)` uses ordinary graph links,
including permitted cycles, without an infinite tower of allocations. See
[the complete TYPE-descriptor contract](ARRAY_STORAGE.en.md#type-descriptor).

<a id="system-indexof"></a>
## A field's index

`sys.indexof(field parent)` returns the physical index of the unique occurrence of `field` among
the immediate elements of Structure `parent`. An absent field or multiple occurrences of the same
reference produce an error under the ordinary failure rules.

`sys.indexof(field index parent)` selects occurrence `index` of that same reference, counted from zero,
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

For a used call interface, contracts with inputs `(int: x y := 5)` and `(x :int)` both permit `f(1)`, but the written
call `f(1, y := 25)` requires the former. The written call sets the requirements. If the receiving expression specifies `test`, it executes after interface checking.
See [admission](LMX_semantics.en.md#admission) and [named signatures](#fn-signature).

<a id="method-pointer"></a>
## A method name and a pointer to it

Call a known method by name, for example `closed()`. When the choice changes, one pointer is enough. Suppose both `closed` and `opened` take no arguments.

```lmx
state :@ @closed
state()
state := @opened
state()
```

The first `state()` calls `closed` and the second calls `opened`. Target selection precedes argument binding. Writing `state(state)` would pass one argument. A call through a pointer keeps the method’s original parent.

Here `state` is a CODE local. Assignment changes it in the current frame. If the parent structure publishes a single field `state :@ @closed` or `state :lmx @closed`, its explicit graph path is `\state`. A type-group head belongs on the path only for a grouped declaration. A graph write leaves the value already received by a frame variable of the same name unchanged.

For an ordinary pointer, `@state` addresses the pointer’s own place. For a link, the mention of a Structure by its name, `@` addresses the Structure. Taking an address does not extend its lifetime.

In this example `state := @opened` updates the existing variable. Another distinct declaration `state :@` at the same CODE level establishes another place; when multiple matches remain, use an explicit `(i)` because `state` without a number is ambiguous. A bare `closed` is a link subject to expression grouping. The form `@closed` passes the whole method.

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

A call first prepares C's ordered DATA places. Common grouping then determines the arguments that will fill them. Each expression and each link to data retains its own region, including when the value is computed.

Expression evaluation removes singleton wrappers: `(((1)))` yields `1`, and `(((1 2 3)))` yields `(1 2 3)`. Empty and multi-field groups remain single arguments. These simplifications belong to argument processing; the source graph retains every written Structure.

The selected method determines whether it needs a value, a writable place or an unevaluated expression. If its contract requires an argument to be evaluated, that evaluation happens once. An unevaluated expression retains its declared role, and an unneeded initializer is not run. Formals and CODE locals belong to each invocation. A free name can access the lexical owner’s place.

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
D:
    return: int
    Inner:
        return: 7
    Call:
        return: Inner()
```

Here Inner is a direct child of D. Its DATA contains `return: int`, so `D\Call()` receives 7. Placing Inner under `const:` makes const its immediate parent; short-name visibility does not change that parent.

In the version with const, consuming a result inside Call has these outcomes, assuming D resolves to the original Structure:

| Expression inside Call | Outcome |
| --- | --- |
| `Inner()` | The visible name finds Inner, but result admission fails: its parent const has no result description. |
| `D\Inner()` | Field selection fails: D has no direct Inner field. |
| `D\const\Inner()` | The path finds the same Inner; result admission fails for the same missing result description. |
| A pointer call to that Inner, or `call(@(D\const\Inner))` | The target still has const as its parent; consuming a result fails. |

The same outcomes apply to a result consumed in R0. In `call(args code)` the arguments fill inputs declared in `parent(code)`.

A Structure declaration already binds its name permanently in the frame. When an explicit `D\const\Inner` path accesses the graph, frame modifiers do not apply. Each step selects a physical field, and writes obey the selected slot's ordinary type and storage rules. [DATA declarations and physical paths](LMX_semantics.en.md#data-root-declaration-execution).

<a id="graph-field-occurrences"></a>
### Repeated graph occurrences and call validation

```lmx
S :@ (
    field :int 10
    7
    field :int 20
    7
)
i :size_t 1
selected :int S\(i)field
```

`S` has two immediate fields named `field`, separated by a literal `7`. `S\(0)field` gives 10; `S\(i)field` gives 20 at `i = 1`. The occurrence number in `S\(nextIndex())field` is obtained once. Literals have names in the same address-to-name table and do not change the count of fields named field.

```lmx
D :@ (
    return: int
    v :int 1
    v :int 2
    Run(return: v)
)
result :int D\Run()
```

Two formals with the same label also remain distinct inputs. If `f` has two inputs named `a`, positional call `f(10, 20)` and named call `f((0)a := 10, (1)a := 20)` supply the same places. `f(a := 10)` is ambiguous, while `f((0)a := 10, (0)a := 20)` supplies one place twice. In the author’s control environment after `i :float`, `a :int`, `b :int`, `a :int`, CODE `i :int 5` is valid and establishes a second place; `(0)i` is float, `(1)i` is int, `b := (1)i` yields 5, and `b := i` is ambiguous. Neither the expected TYPE of `b` nor the RHS TYPE selects an occurrence. Different physical parents alone do not establish different lexical levels.


The number in `(number)name` is zero-based among immediate same-named fields of one owner. Differently typed fields and same-named group heads remain in the count; expected type and callability do not filter them. `(exp)name` retains its complete source head and contains exp plus name or the Structure name(args). No `(n0)name` replaces the source head. An occurrence-number expression yields a nonnegative integer; a standalone computed path slot instead returns a pointer.

<a id="path-step-dereference"></a>
### Dereferencing and computed path steps

Dereferencing uses an adjacent postfix `@`: `p@`, `p@@`. Prefix `@` takes a variable’s place address; `@Struct` takes the directly named Structure’s address. Address taking binds more tightly than dereferencing, which binds more tightly than `\`. Thus `@ptr@` returns ptr’s value and `@int_value@` returns int_value’s value.

An entire path is one LMX Structure headed `\`. Ready slots hold pointers; a structural slot is evaluated in the current frame and must return a pointer for the next transition. `S\(choose(type(x)))\field` selects a branch of S: choose resolves in the current frame, and the current path target is passed implicitly. A number alone does not replace a pointer. `(S\field)@` dereferences the complete path result; `(S\method(args))@` calls first, then reads the result.

A leading `\` selects lexical scope: `\field` addresses an available graph field. It does not dereference a pointer. Path separators adjoin their steps; unary operators adjoin their operands, while two-sided operators are spaced. An already selected step searches its selected owner; a missing member does not trigger lookup of an outer homonym. Actual boundaries follow the source: `f(a, p@)` contains two arguments.

<a id="root-entry"></a>
R0 is a procedural entry without DATA and without user arguments. It receives no artificial D = C binding,
empty service Structure, or special field data. Its executable declarations and ordinary accessible references
remain available; runtime launch parameters are not user actuals.
See [R0](LMX_semantics.en.md#root-entry).

A launched program is not an actor: its text is a Message to the interpreter, which runs it once from the beginning, without DATA or user actuals. CODE locals and calls use the common execution mechanism. A parent stub with values to deliver may send an ordinary Message to the actor that runs it. There is no alternate host-selected Main or library-body entry. A published test invocation such as `Example\run()` is an ordinary later call by already running root code or a reached message handler; DATA fragments and dependencies are not replacement entries.

See [root startup and observations](LMX_semantics.en.md#source-entry-profiles). If `child` holds a reference to an immediate child of the root, `parent(child)` returns a reference to the root. Without such a reference the norm defines no universal source-level R0 self-name; zero-argument DATA queries and service root `\` do not supply one ([root reference boundary](LMX_semantics.en.md#root-reference-boundary)).

<a id="removed-builtins"></a> The special meaning of data, separate call-DATA, fncall, sub and executable fn are withdrawn. `Name :: DATA` describes a named signature. A leading `\` selects lexical scope, for example `\field`; old `up.` and `node\` are not used. Service families are written `sys.*` and `math.*`, a concrete method as `sys.name`, and later path steps use `\`. The names “data”, “up” and “node” alone introduce no service receiver. An explicit `D\x` path selects D’s field. [Names and paths](LMX_semantics.en.md#fields).

<a id="fn-signature"></a>
### Named signatures and ordinary templates

`Name :: DATA` is an ordinary expression-operand application. Its left occurrence is the declaration identifier, consumed without reading an existing value; its DATA-template form has one complete right DATA Structure. The declaration inspects that template's fields to describe the signature, without unwrapping the operand argument vector or executing nested forms. A ready signature is consumed through its established profile, and a producer follows ordinary CODE Expression semantics under the [method contract](LMX_semantics.en.md#signature-description-consumption); obtaining a descriptor does not execute a template's initializers.

`Name :: A B` has two right arguments; `Name :: (A B)` has one whole right Structure. The signature contract consumes one DATA description through the common immediate-field reader; [structural grouping](LMX_semantics.en.md#expression-structural-grouping) does not recursively flatten it. `::` opens no extra Frame and creates no automatic `end: Name` target. It introduces a constant signature name and creates no executable body or native entry. `return` describes the result and is not an input; omitting it describes a procedure. The term signature match below retains its positional compatibility meaning, not a public method named `fn`.

~~~lmx
SumSignature :: (int: a b; return: int)

SumContext:
    int: lhs rhs
    return: int
    sum:
        return: lhs + rhs

sumPtr :@SumSignature @(SumContext\sum)
~~~

The typed head `@SumSignature` supplies the requirement; its two fields are the reference name
and actual candidate. In `p :@ @Model`, `@` declares `p` as a void pointer to the value `Model` itself.
The typed head checks the already selected implementation; it does not search for a different target by signature.

The candidate's DATA is still SumContext. Signature matching compares two int input positions and an int result, so lhs/rhs
may differ from the signature's a/b. A call through the typed reference goes by position; the names of the signature take no part in it, and lhs/rhs are not names for calls through sumPtr:

~~~lmx
sumPtr(2 3)
SumContext\sum(rhs := 3, lhs := 2)
~~~

Both return 5. `sumPtr(b := 3, a := 2)` is refused: through a signature there is no name to match. In the direct call each RHS
is evaluated once in written order, so a call that supplies an effectful `rhs` first keeps that effect order. Naming at the current formal position
keeps the positional counter enabled; naming out of position disables it, after which all actuals must be named.

For mixed types, order matters:

~~~lmx
SelectSignature :: (count :int; text :[]char; return: int)
~~~

A candidate with inputs int then `Array<char>` can match even with different names. A candidate with `Array<char>`
then int fails signature match even if its names match count/text and a direct named call could supply them in reverse.
Optional inputs, including `context: x :T` with a declared `T :lmx` in DATA, occupy signature positions. Hidden native arguments, names external to actual DATA/CODE, and code locals do
not add formal positions. The computed type stays associated with its source declaration; it is not replaced by `@`. Candidate defaults, required, throws, and hidden binding use the candidate's real declarations and names;
defaults written in a signature template are neither compared as values nor copied into the candidate.

The contrast with an ordinary minimal model is explicit:

~~~lmx
PrioritiesTemplate:
    name :[]char
    return: int

PrioritySignature :: @PrioritiesTemplate

PriorityProvider:
    query :[]char
    return: int
    lookup:
        return: sys.priority(query)

priorityCall :@PrioritySignature @(PriorityProvider\lookup)
~~~

PrioritySignature accepts lookup by its one `Array<char>` input and int result. In executable context, `priorityCall("+")` passes `"+"` to the candidate's query; `priorityCall(name := "+")` is refused. Ordinary `satisfies` with PrioritiesTemplate matches used fields by name. If the receiving expression uses `name`, PriorityProvider's `query` does not meet that requirement even though lookup's signature matches. When Consumer explicitly calls lookup, the requirements of that call are checked at every accessed nesting level. The template does not replace the selected method's parent.

A structural result is described normally inside return, for example:

~~~lmx
PairData:
    count :int
    return:
        int: x y

PairSignature :: @PairData
~~~

In `PairSignature :: @PairData`, the left occurrence is the declaration identifier and the single right occurrence is the whole DATA template. `@PairData` passes the address. A declaration group and primitive types in a signature expression are written directly, as in `f :: int -> (int int)`. The DATA reader extracts frame-variable requirements without executing initializers; there is no alternative whole/expanded candidate search.
[Full contract](LMX_semantics.en.md#fn-signature).

<a id="return-in-data"></a>
The result is described by the field `return` in data: `return: int` or a nested block. This declaration assigns
nothing and is not a shared mutable cell of recursive activations. In code `return` is the return method: `return`
without a value is preserved, `return: value` passes the result to where it is described, and reaching the end of the
code does not create a `return`. Both `call` and an ordinary Structure call may return a value; the former ban "a
Structure launch has no result" is lifted together with `fncall`.

One `catch` may contain shared DATA and several named handler CODE children. Each admits an ordinary call with arguments and a result under the common function-call rules. Failure delivery selects one handler and preserves its delivery scope and continuation after the entire `catch`;
an explicit ordinary call returns to its call site. [named signature](LMX_semantics.en.md#fn-signature), [`return` in data](LMX_semantics.en.md#return-in-data),
[`catch`](LMX_semantics.en.md#catch-common-model).

<a id="whole-arguments"></a>
### One actual sequence and preserved groups

A call supplies no actuals or one ordered Array of actual occurrences. The common grouper first establishes Expression boundaries, then processes each expression within its own boundary. A link to data S retains S as a group; a computed result likewise retains its occurrence. The resulting actuals are mapped to the known DATA places. TYPE, DATA, WHOLE and source contracts preserve the whole value they require. Use `@Struct` to pass the Structure address.

`f(a b)` has two written arguments; `f((a b))` has one group. `f()` has no arguments, whereas `f(())` supplies an empty group. Singleton wrappers simplify: `f((1), (2))` supplies the numbers 1 and 2. Empty and multi-field groups remain intact; alternative readings are not tried to select the target.

Named passing, such as `f(arg := @S)`, selects a receiving place and obtains the right-hand side once under the [assignment contract](LMX_semantics.en.md#pointer-assignment). Here `@S` passes one pointer. An ordinary pointer retains its type; a link retains its group boundary. Numeric addresses and Array copying through a pointer follow the same contract.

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

1. Resolve the explicitly named/referenced target by ordinary visibility. Same-named Structures remain distinct and must be selected explicitly by index, for example `S\(1)func()`. Argument types do not choose between them.
2. Read the DATA declarations in order. Create own inputs for this invocation under [the frame rule](LMX_semantics.en.md#retained-data-frame). Ordinary Structure definitions do not take input positions.
3. Process the one actual sequence with the common expression/link mechanism, without evaluating unneeded occurrences or repeating effects. Checks possible before effects remain before them; processing resumes after a computed lmx becomes available.
4. Fill the already determined places by index. A named actual selecting the current position also advances the positional counter. Naming a different position disables further positional supply; it never restarts. Unknown names, repeated supply of a place and excess actuals are errors.
5. Apply the [filling rules](#binding-autofill) for omitted inputs. Check admission and `required` in DATA. Explicit zero counts as supplied. Failure does not trigger a different target or argument interpretation.
6. Execute CODE with its own parameters, locals and result. Nested calls repeat these steps. A free lexical name without an own declaration retains access to the outer owner’s place.

A call through a signature-constrained pointer is by position and checks the ordered type requirements. Names and defaults do not select a target. Native variants of an already resolved call follow existing execution dispatch; they are not alternative language overloads.

<a id="selection-examples"></a>
#### Required call observations

| Source/condition | Required behavior |
| --- | --- |
| Two same-named Structures with compatible inputs | Explicit `(i)` selector in the call, e.g. `S\(1)func()`; no selection by arity or input types |
| Two formals named `a` | `f(10, 20)` is equivalent to `f((0)a := 10, (1)a := 20)`; `f(a := 10)` is ambiguous; supplying `(0)a` twice is an error |
| `f(S)` where S is data | Group S within its own boundary and supply one actual under the selected place contract |
| `f(@S)` | One whole structural pointer |
| `f((a b))` | One multi-field group; its fields do not become outer actuals |
| `f(makeLmx())` | Producer runs once; process its lmx result before continuing |
| `f(a := 1, b := 2)` in a,b order | Named supply also advances positional order |
| `f(b := 2, 1)` for a,b inputs | Positional supply after an out-of-position name is rejected |
| Two written same-level places named x | Keep both; bare `x` is ambiguous and explicit `(i)` selects one |
| Same source declaration runs again in a loop | Normal repeated execution of that declaration |
| A sibling is called with the same header | Explicit supply or autofill gives the sibling an own formal. The caller retains its own input after return. |

<a id="binding-places"></a>
<a id="dynamic-binding"></a>
<a id="context-binding"></a>
### Type and name lookup

The `context` modifier permits a value to come from the caller's accessible namespace. A variable always has a declared type. The type can be written directly, supplied through `T :lmx` or computed from a sample.

| Form | Source of the type of `x` | Lookup by name in the caller permitted |
|---|---|---|
| `x :int` | `int` | No |
| `context: x :int` | `int` | Yes |
| `x :T` | The previously declared `T :lmx` | No |
| `context: x :T` | The same `T` | Yes |
| `context: type(sample): x` | The declaration of `sample` | Yes |

This lookup requires a typed declaration. A bare name without a type head after `context` is invalid. For two inputs of the same type, write `context: int: x y`. These are two separate arguments in DATA or two locals of this invocation in CODE. Signatures, reflection and `partial` retain the input positions and computed requirements. [Full contract](LMX_semantics.en.md#context-binding).

**An omitted argument can be supplied by binding.** A current lexical DATA place needs no `context` modifier; a source in another caller namespace requires receiving `context`. A caller variable of a type admitting absence, declared without an initializer, can acquire its value in the frame and provide it through binding or an explicit actual. Its source graph stays uninitialized and cannot receive a write to that absent payload. This restates the ordinary call rule; selection, admission, existing own values and `required` remain in force. [Full clarification](LMX_semantics.en.md#binding-omitted-actual) and [actual LMX examples/check](examples/dynamic_binding/008_frame_value_binding.lm3).

<a id="binding-autofill"></a>
**Own input or local.** An explicit actual takes precedence. An omitted input takes its current value or description from the active lexical instance of that declaration into a separate place. A source declaration without an initializer also permits this. Next come own data or an initializer, permitted `context` filling from a different namespace and ordinary uninitialized state. A deferred initializer counts as a source before execution.

<a id="required-explicit-actual"></a>
### Explicit supply for a required input

`required` checks explicit supply in this invocation. In DATA the check precedes CODE. In CODE `required: x` checks the same fact only when execution reaches it. Defaults, autofill and assignment do not count. With `x = 5` in the active frame, `change()` and `change(5)` may receive the same value. Only the second passes `required: x`.

An own CODE local receives no input actual: its initializer cannot satisfy `required`. This is not a value-readiness check. Ordinary unmarked inputs keep their optional/default/binding contract; ordinary type admission detects invalid consumption of `uninit:T`. An uninitialized source-graph field and an initialized lexical place in an active frame are distinct. [Full rule and observations](LMX_semantics.en.md#required-receiver).

<a id="binding-caller-place"></a>
**External place.** If a visible `context: x :int` declaration is in a lexical ancestor above the call's DATA and that invocation's DATA and CODE have no declaration of `x`, lookup can select the caller's place directly. Then `@x` addresses that place. Writing through this binding requires `context` on the source and ordinary lexical write permission. A declaration in the current CODE creates a local of this invocation.

<a id="binding-fallback"></a>
**Retained value.** An external name marked with `context` without a selected immediate caller place follows the available caller chain, then lexical lookup. Lexical lookup preserves the existing place of an applicable active outer DATA owner ([DATA frames](#retained-data-frame)). Only source fallback without such an active owner produces an own working value rather than an alias. For reference values the reference is retained, not a deep copy of the referent. Unmarked receiving names do not search the caller chain.

<a id="binding-chain"></a>
**A → B → C.** A `context` modifier on the declaration visible to C permits lookup along the caller chain. B can omit a name it does not need. If B holds a copy, the accessible place belongs to B. If B already addresses A, C can obtain the same place with its access rights. A local of C retains its ordinary write rules.

If a write is refused, the receiver does not select a more distant source. Explicit paths and explicitly passed references retain ordinary access rules. For example, `S\x := v` changes a graph field and preserves its type, while a write to an own frame local changes only that variable. A physical write `S[n] := v` follows the Array contract.

<a id="private-binding"></a>
<a id="private-examples"></a>
When removing an obsolete `private` wrapper, update field paths. For `context: x :int` inside `S` the path is `S\context\x`.

Source lookup does not merge namespaces or modify the lexical graph. Explicit paths retain their targets, and actual parent links are unchanged. Interpreter and native use the same declaration, source and place rules; native bridge locals do not become an extra language caller.

<a id="shadowing-levels"></a>
<a id="same-level-repetition"></a>
### Declaration levels and repeated execution

Same-named declarations at one level are allowed and remain distinct declarations; a second one does not become an assignment. If the considered set contains more than one declaration with that name, an explicit `(i)` is required to select it in a path, Frame, call or named actual. A bare name is ambiguous, including on the right-hand side of an assignment. In DATA, `a :int 1` and `a :int 2` are two declarations; `(1)a := 9` writes the selected place. [Formal and named-actual examples](#selection-examples) show positional and named supply without type-based selection.

An own declaration in a nested lexical level creates its own place and shadows the visible outer declaration. Sequential visibility remains: before that declaration is reached, lookup uses already visible bindings. After leaving that nested level the outer place is visible again. A future declaration is not hoisted into an earlier use.

Executing one source declaration again in a loop, executing a retained declaration form again, or invoking the same method again does not create a new source declaration. Initializer timing follows its ordinary contract. Separate calls get their own places.

Same-named ordinary Structure definitions remain legal and retain distinct indexed occurrences. They are not frame variables. Access/call selects the intended occurrence explicitly, such as `S\(1)func()`; neither a last declaration nor argument-type selection resolves the name.

<a id="inline-declaration-control"></a>
In the [control example](LMX_semantics.en.md#inline-declaration-control), the new local `missing` has no actual, initializer, or available lexical/contextual source. `seen :int missing` rejects the distinct `uninit:int` type; initializer 9 permits consumption while outer x stays 5. This is a negative control for absent sources. An empty source-graph record does not itself cancel binding to an initialized active lexical DATA place; the [frame-value example](examples/dynamic_binding/008_frame_value_binding.lm3) provides the positive omitted-actual control.

<a id="retained-data-frame"></a>
### Shared declarations and invocation-owned inputs

The actual `parent(C)`, including `0`, determines the DATA declarations and argument order. Each invocation owns its formals, CODE locals, control and result, including recursion and calls through references. An explicit actual fills the new formal. For an omitted input the active lexical instance of the same declaration supplies its current value or description, even if the source declaration had no initializer. Otherwise apply the declaration's own data or default, permitted contextual filling and normal uninitialized-state rules. A free lexical name with no declaration in the callee's DATA or CODE denotes its active outer owner's place. A write there is visible immediately. Ordinary frame writes leave the graph unchanged.

With a shared declaration `x :int 1`, let `run` set `x := 5`. A direct sibling `set()` gets its own initial 5 and `set(7)` gets 7. Writing `x := 10` in either call leaves 5 in `run`. In `nested\change` with no own `x` the same write changes the place in `run` to 10. The graph retains 1 throughout. Only explicit supply in the current invocation counts for `required`.

Array construction follows the declaration rules. Passing a pointer preserves its target. Writes to the target are visible through all references to it. Assigning another address to an own formal leaves the caller’s pointer unchanged.

Active outer DATA owners remain available through calls at any depth, including across branches of their descendants. An own nested declaration shadows a more distant owner. Inactive intermediate DATA is not initialized merely to search for a name.

This relationship lasts while the original frame lives. A CODE reference does not retain a completed frame, so a separate later call does not reuse it. Free names in nested CODE may access already reached places in an active lexical frame. This is ordinary lexical binding and needs no `context`; it does not automatically extend the lifetime of a completed frame.

Explicitly supplied values, references, addresses and bodies with their source context follow their own contracts. The [DATA frame rules](LMX_semantics.en.md#retained-data-frame) and [paired example](examples/data_frames/README.md#own-and-retained-outer) show which places are retained and which are created anew.

<a id="call-frame-20261115"></a>
### The call frame

A normal call binds its own DATA inputs and CODE locals under [the frame rule](#retained-data-frame). Input descriptions come from the actual parent of the selected
code Structure; actuals and code locals are accepted by the common mechanism. Root declaration discovery uses the ordinary DATA/CODE and modifier rules and adds no fields to the source graph.

Required `import`, `copy`, and `merge` contributions are consumed through their ordinary CODE-argument algorithm in the namespace; this explicit source processing is not arbitrary traversal or eager execution of all DATA contents. An ordinary actual fills
the corresponding logical place and suppresses its initializer. A declaration-form actual follows the same
receiving-place rule: the supplied value is the preserved DATA Structure, whose internal name is not a receiving
argument name. Supplying it does not call it or execute its initializer, as described [below](#declaration-arguments).

There is no eager initializer pass. An unused computed DATA input does not run. When its selected namespace place
is first needed, the common mechanism evaluates the stored initializer and retains the value in that activation's
place. Later reads use that place's current value rather than invoking the initializer again; reexecution of that same original
declaration can obtain and assign a new value under its existing contract.

A second distinct declaration at one level establishes another place; when the considered set contains multiple matches, bare-name access is ambiguous and requires explicit `(i)`. A nested declaration continues to shadow outer names. A resulting reference does not automatically call its referent. For `fptr :@ getFuncPtr()`, the explicit call `fptr("hello world")` first obtains the pointer as
needed and then calls the selected function. A direct source path only inspects the written source record;
it neither obtains a transformed namespace result nor runs a method. A computed declaration `field :int f()` is
stored at `D\field`.

DATA variables, const and Structure/callable declarations are visible on their own level from their declaration onward, and from the levels below whole. A reached CODE local is visible in its scope and to a lexically nested call while its frame is active; a nested call’s own declaration shadows it. A bare name is sought backward, and through the level above in any direction. A new branch local does not escape
the branch. A bare name does not resolve to a later declaration of its own level; a written forward reference
or cycle is built only by direct hops from an accessible base over fields/slots, e.g.

`S\(n)x`; the ordinary graph builder collects those fields.

At entry the runtime binds arguments and starts CODE. Binding determines a head's role. Reexecuting one source `x :int bump()` performs its required computation. Same-named declarations at one level are allowed; when the considered set has more than one, explicit `(i)` selection is required. A path to a repeated field is written `S\(index)field`, where `index` returns `size_t`.

When `x` is unique or explicitly selected, `x` and `@x` select the place established by binding: an own place for an ordinary actual, autofill, or preserved
fallback without an active lexical owner, the retained place of an active outer DATA owner, or the caller's real place for transparent contextual binding. Own selected values/descriptions remain independent
of later source-field replacement without deep-copying referenced objects.

A write to an own local has no copy-out;
an admitted write through transparent binding changes the caller's place immediately, with source `context` and ordinary lexical write conditions. Explicit `D\x := value` stores
the value into the `{type value}` record of the addressed field under the normal type and write restrictions. For a
field without a value and for the Structure of a computed declaration such a write is impossible.

For a computed namespace input `x :int next()`, `@x` obtains its value and the local cell's address. By contrast,
`@(D\field)` with source `field :int getValue()` addresses the original named record `field`, not the result of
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

For inputs `a` then `b`, `g(b :int producer())` supplies the declaration Structure to `a`, even though a receiving
`b` exists. It does not run `producer()` or switch to named supply. To select `b`, write
`g(b := item :int producer())`; the receiving variable is `b`, and the declaration still declares `item` when
executed. Renaming `item` does not change the receiving variable. If the selected variable cannot admit this
Structure, ordinary admission refuses it; there is no retry based on the declaration's internal name and no
automatic substitution of the initializer's result. A receiving `int` variable is not turned into a Structure
method merely by a coinciding name.

The following complete example was supplied by the author to clarify the rule; the order of the definitions is rearranged (first `cycles`, then `numbers`), so the bare name `cycles` in `numbers\demo` resolves by declaration order:

~~~lmx
cycles:
    @: iteration body
    iterate:
        while: 1
            iteration()
            catch:
                Stop:
                    break
            ---
            body()

numbers:
    position :int 0
    return: int
    next:
        throws: Stop
        if: \position >= 3
            throw: Stop()
        \position += 1
        return: \position
    demo:
        \position := 0
        total :int 0
        cycles\iterate: item :int numbers\next()
            item *= 2
            total += item
        return: total
~~~

The call to `cycles\iterate` supplies two Structures positionally. The first, `item :int numbers\next()`, goes to
`iteration`; the following indented body goes to `body`. No lookup of `item` in `cycles` selects this mapping.
The iterator is fully defined here: `\position` is its persistent graph field, while `total` is a live local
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
    iteration := (item :int numbers\next()),
    body := (item *= 2; total += item))
~~~

The outer names are `iteration` and `body`; `item` stays inside its declaration. The normal named/positional
counter is unchanged: naming the current position keeps it active, whereas naming another position requires
later actuals to be named. A present empty body `()` is one Structure, not a skip. Through a signature-constrained
reference a named actual is refused: there are positions alone;
the declaration's internal name does not participate. [Full rule](LMX_semantics.en.md#declaration-arguments).

<a id="binding-executors"></a>
Mandatory copying of executable code at entry is withdrawn, including the former copy of only
the corresponding C function's code. Selected local values/descriptions remain independent, and there is no
environment copy. The four combinations native → native, native → interpreter, interpreter → native, and
interpreter → interpreter give one observable behavior: autofill is lowered as a parameter `T`, the transparent
caller place as the hidden address of the cell, and the fallback gives an own place; a native local place has no
arena header `[type][value]`.

Methods and ordinary Structures share compilation; distinct actual supplies produce
distinct C signatures. Known native calls known native directly in C. Graph writes do not clear native: updating it
requires explicit compilation and an endturn boundary. Before that boundary, the point at which an updated
machine-code implementation becomes active is unspecified.

A direct read of the graph observes an explicit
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

`sys.compile([@S])` passes one entrypoint address to the receiver's single Array formal, builds/checks the clean graph, translates to L1/C, runs the required build/test phase in interpretation mode on the graph
being accepted, and only after the tests pass compiles/links machine code, registers a successful result, and returns diagnostics. That test phase may
execute checkers and their candidate calls; it does not launch S's application entry or scan all nested DATA for
tests. `sys.check`, `sys.checkL3`, and `sys.translate` execute neither application code nor `test`.
Graph writes neither clear native nor trigger hidden change tracking.
If A directly calls B, updating that call requires compilation of the unit containing the relevant caller/callee
code, rather than assuming that recompiling B alone changes A's direct call.

The graph, the frame and the machine implementation are three separate things. An edit is written straight into the clean graph and an explicit read takes the current graph; the local values and bindings of the current frame are not changed by a graph write through any automatic mechanism (no refresh, no cache coherence, no namespace synchronization, no mandatory copy of the tree, no forced snapshot for a test); a new machine implementation is installed at `endturn` after a successful explicit compilation.

The tests are interpreted by the general rules; when a test needs isolation the programmer copies explicitly, and a failed test leaves machine compilation undone without undoing the effects of the code already executed. See the [acceptance boundary](kernel-implementation.en.md#acceptance-boundary).

`sys.endturn()` exits through registered finally blocks to the normal turn boundary. Catch does not intercept it;
control does not return to its call site, and it does not itself terminate a Thread/Message.
Before the boundary, the time at which executable graph edits become effective is unspecified.
Successful explicit compilation followed by the boundary guarantees the update at the next entry.
Endturn alone compiles nothing and publishes no locals.
[Compilation contract](LMX_semantics.en.md#explicit-compilation).

`sys.toLmx(@Thread)` saves the selected Thread and serializable contents of its arena tables, including native/call
tables. After a same-platform restart, module/entry identifiers allow ready binaries to be reused without
retranslation. Tables are not silently added to arbitrary S; the actor that runs a launched text is one particular Thread, not the only persistent
root.

<a id="field-streams"></a>
## Copying slots and retaining their targets

Copy receives one whole source through `@Source`. It copies the addresses held in source storage into distinct receiving slots. It does not duplicate the records at those addresses or change their parents. Import selects original root constant declarations. Merge has the separate deep-copy contract described below, preserving relationships through a map instead of retaining ordinary mutable target addresses.

```lmx
Source:
    x :int 5
    y :int 8

destination :@ (copy(@Source))

@[]@:
    sourceSlots := @Source
    destinationSlots := destination
```

Both `@[]@` variables point to existing slots. Corresponding slots initially hold the same addresses. Writing `destinationSlots[0] := sourceSlots[1]` replaces the address in destination slot 0. Code compiled before this store keeps going to that slot until an explicit compilation at `endturn`: there `destination\x := 9` changes the record `Source\y`. The value at `Source\x` stays 5.

The name belongs to the record: a lookup by name in the graph now finds `y` in both slots.

<a id="stream-grouping"></a>
### Groups and sources

The source graph preserves group boundaries for argument passing. `f((a b))` has one group, while `f(a b)` has two occurrences. A data link retains one grouped occurrence, and so does a computed result. When evaluating an Expression, the runtime removes single-element wrappers: `(((1)))` → `1`, `(((1 2 3)))` → `(1 2 3)`. Runtime unwrapping preserves the graph obtained after folding finished values. A multi-field group remains one outer argument. Use `@Source` when passing an existing Structure where a pointer is expected. A raw `[]@` address is not by itself a pointer of type `lmx`; reading it as one requires the ordinary address and target-type checks.

<a id="import-selection"></a>
### Names and import

Imported declarations retain original targets and parents. Ordinary Structure definitions remain constant and may be same-named, with explicit occurrence indexing. CODE applies the same rule to declarations it executes from import or a received sequence. After folding, identical Structures and literals keep separate occurrences. This is separate from replacing a model slot within one merge.

<a id="copy-relations"></a>
### Sharing is not independent state

A copied method pointer still uses its original actual parent/DATA. Changing the receiving container does not reparent that method. `sys.changeParent` is explicit and affects the one existing target seen through all aliases. Copy does not clone the owner's graph, capture activation locals or extend their lifetime.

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
    payload :int 0
    return: int
    read:
        return: payload

Factory:
    return: Product
    small:
        return: (merge(@Product (payload :int 10)))
    large:
        return: (merge(@Product (payload :int 20)))

Demo:
    return: int
    run:
        @Product:
            first := Factory\small()
            second := Factory\large()
        Product\payload := 99
        return: first\read() + second\read()
```

`Demo\run()` is expected to return **30**. The two merge operations have separate
maps and copy Product's mutable payload and method owner independently. The
first product reads 10, the second 20; the later explicit source write to 99
does not change either copy. A shallow `copy(@Product)`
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
<a id="context-fallback"></a>
## Context and lexical sources

This numerical observation assumes an external receiving `context` declaration and a lexical source record `Source: context: x :int 10`. An available caller place containing 25 supplies the contextual read; explicit `Source\context\x` still reads the source graph’s 10. A later independent call with a caller place containing 40 reads 40. A direct contextual write to that selected caller place additionally requires source `context` and ordinary write admission. With no permitted contextual source, lexical lookup uses the applicable active DATA owner’s current place; only in the absence of such an owner does the source fallback supply its own working value from 10. The caller overlay, retained DATA frame and explicit graph path are distinct parts of the [common binding order](#binding-places).

<a id="message-conversion-context"></a>
## Actor conversion table

The translator and interpreter in separate L3 Threads use [process-wide type tables](LMX_semantics.en.md#process-type-context). For example, `[]int` has one canonical address within a process even when two Arrays differ in length and address. A user Structure serves as its own type. Compatibility of two Structures depends on the fields the consumer uses.

The executing actor's table defines permitted conversions. A child actor inherits it from its parent. Delivering a letter to an existing actor preserves that actor's table.

Passing an `int` argument to a `double` input and returning a `double` result to an `int` destination require two conversions. Check each in the direction of transfer. The return conversion also has to respect the range and precision of the result.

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

The grouper selects source occurrences without executing them and establishes Expression boundaries. An infix use binds one occurrence per side, a prefix use one on the right and a suffix use one on the left. The `required` declarations constrain the permitted forms. A data link S retains its group: with `S: 2 + 3`, `10 * S` corresponds to `10 * (2 + 3)` and yields 50. In `1 + 2 + S1 S2 + 4`, the space between S1 and S2 separates two Expressions: `1 + 2 + S1` and `S2 + 4`. Here S1 and S2 are data, not operators.

Their evaluated results form an LMX group with two elements: with `S1: 3` and `S2: 5`, the result is `(6 9)`. Each result occupies one position, including a result that is itself an Array. When evaluating an Expression, the runtime removes single-element wrappers: `(((1)))` → `1`, `(((1 2 3)))` → `(1 2 3)`. Runtime unwrapping preserves the graph obtained after folding finished values. Empty and multi-field groups remain single occurrences. Every group is an LMX Structure and Array; parentheses delimit its contents. Grouping does not change source nodes.

Available sides follow the type. Only explicit depth supplies a final `depth := val`.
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

Square brackets are read by the common LMX parser. They may contain an ordinary structure, an expression or `{...}`. During compilation and interpretation, a square group's meaning follows its position and contents, starting with operation checking ([bracket contract](BRACKET_SUBPARSER.en.md)).

Every Expression consumer uses the same semantic grouping. Its result determines both argument preparation and code generation, so the same text does not acquire different boundaries at different use sites. Implementation details appear in the [architectural contract](EXPRESSION_ALGORITHM.md#single-parser-and-grouper).

Operations shared with C retain their relative precedence and associativity. C assignment `=` is written `:=` in LMX; C comparison `==` is written `=`. Additional operations occupy their own positions in the common precedence scale.

Assignment and exponentiation associate from right to left. Exponentiation has precedence 131, above multiplication and the unary-sign argument threshold. The precedence number places the operation in the scale; the binding rule orders a chain of equal-precedence operations. The [power precedence derivation](EXPRESSION_ALGORITHM.md#power-priority) explains both parts of the algorithm.

| Expression | Grouping | Result for admitted integers |
| --- | --- | ---: |
| `a ** b ** c` | `a ** (b ** c)` | Depends on values |
| `2 ** 3 ** 2` | `2 ** (3 ** 2)` | `512` |
| `2 * 3 ** 2` | `2 * (3 ** 2)` | `18` |
| `2 ** 3 * 4` | `(2 ** 3) * 4` | `32` |
| `-2 ** 2` | `-(2 ** 2)` | `-4` |
| `2 ** -2` | `2 ** (-2)` | Selected numeric contract |

The existing asymmetric unary relationship is preserved. Depth and Array selection do not alter grouping: `.(depth)**` and `[**]` use the same power policy, whereas `**=` retains the low assignment priority. Priority and value dependency are different questions: a method first obtains any needed result, even from an operation of lower priority, while that operation keeps its entire RHS.

~~~text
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
## Registered forms of one operator

A user operation is registered in `sys.operators`. Registration describes a unary or two-sided form, including the attachment side for a unary form. The translator uses the registered descriptions. An `operatorPriority` field in DATA no longer makes a method an operator. User operations occupy the highest expression-precedence group; address, dereference, call and path attachment retain their structural rules.

A storage record in `sys.operators` contains `operation :@`, the ordinary method’s address, and `template :lmx`, a reference to its form Structure. Template fields `left :int` and `right :int` describe the sides: 0/1 is prefix, 1/0 suffix, and 1/1 two-sided; 0/0 is not an operator. One method may have several registrations. Automatic type and depth arguments are not operand sides. The translator obtains registration addresses before execution; native L2 does not look them up by string names.

```lmx
operators:
    T :lmx
    T: left right
    return: T
    acceleration:
        if: left = nil
            required: right
            return: right / 2
        else:
            return: left * 2
```

This is one ordinary body with the common argument and result rules. Ordinary calls and explicitly registered operator forms may use it. Registration associates operand sides with inputs; argument names are unrestricted. Operator notation alone requires no duplicate body or signature.

The grouper selects occurrences without executing them. The common type is determined from available operands by the ordinary rules, including contextual literal conversion. Its descriptor is automatically substituted into the corresponding generic-method input for ordinary call notation as well. An explicit depth is passed as the ordinary final `depth := val` argument; its expression is evaluated once in the original frame.

In an admitted registered form, an omitted side receives `nil` and remains unsupplied for `required`; an old value does not replace the missing side. A written numeric `0` is a supplied value. `required` retains its call-time check and its executable CODE check. No separate `isArgument` is introduced.

Unary notation adjoins its operand, while two-sided notation has spaces. For example, with the corresponding exact names registered for the body above, `` `acceleration`8 `` yields 4, `` 8`acceleration` `` yields 16, and `` 8 `acceleration` 3 `` yields 16. These are uses after registration, not a new spelling for the registration API.

<a id="operand-values"></a>
<a id="operand-raw"></a>
### Select occurrences; consume them when required

The grouper does not run the selected arguments. Each operation consumes its occurrence as a VALUE, PLACE, DATA or retained expression according to its contract. For `(a b c) op (d e f)`, the resolved operation receives two whole groups and decides what to do with their elements. Short-circuiting can leave a selected branch unexecuted; a retained expression is executed only when its contract demands it, using the common evaluator.

```lmx
int: normal := 2 + 3 * 4, sequential := linear(2 + 3 * 4)
```

Normal gives 14, linear gives 20. `linear` processes left to right without priorities at that level, with the same group boundaries and consuming contracts. It does not change operator arity or execute skipped branches.

<a id="operand-references"></a>
### Links, groups and computed results

```lmx
Parts:
    first :int 2
    second :int 3

Producer:
    return: lmx
    make:
        return: @Parts
```

In an ordinary actual sequence, bare Parts is a link to data: it retains its own two-field group. The declared lmx result of `Producer\make()` likewise retains that group after make is called once. The receiving contract determines field consumption; the field count does not become the outer argument count. Pass a whole pointer as `@Parts`. Typed Arrays retain their requirements, and pointers support target operations with a separate assignment contract.

Known material may be analyzed statically; a computed lmx continues the same mechanism after acquisition. No preliminary sweep runs producers or defaults only to settle every future role. Source graph links and lexical parents stay unchanged.

<a id="operand-name-priority"></a>
### Depth, names and priorities

`.(depth)op` supplies `depth := val` last. Absence retains the selected operation's policy; standard Array depth 0 means maximum and positive depth selects outer axes. `sys.name` reads a name under its NAME contract, while `sys.priority` reads the ready priority of an available operation. These queries do not execute the method. See [full semantics](LMX_semantics.en.md#operand-receiver) and [reference checks](EXPRESSION_GROUPING.md).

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

The `::` operator creates a named call description from one DATA template. It extracts input and result requirements under the [named-signature rules](LMX_semantics.en.md#fn-signature). For example, `x :int f()` contributes an int input without executing f; a nested ordinary Structure adds no inputs.

Names and defaults are not part of signature type identity. When using `->`, several right-hand types are enclosed in one explicit group; an empty group does not mean a call with no arguments. The [signature grouping explanation](LMX_semantics.en.md#signature-grouping) collects examples of these distinctions.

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

`trampoline` also returns a reference to the final value’s typed record. For an integer, `result :@ trampoline(first)` followed by `answer :int result@` shows the two steps. The compact `answer :int trampoline(first)@` first obtains the call result, then dereferences it. A leading `\` is not used for this operation: it selects lexical scope.

Declared failures are handled by a covering `catch` or forwarded through the
caller's own `throws`. Repeated finite lists can use ordinary field-stream
composition, for example `throws: copy(@(Steps\throws))` with an explicit source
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
names may differ, but count, order, complete requirements and the result must
fit. The existing named-signature relationship with `call` is deliberately unchanged;
all other uses accept either signature description. See [the equivalence rule](LMX_semantics.en.md#fn-forms-equivalent).

The supplied methods use the kernel interfaces listed in their descriptions. Examples show how to pass data and use the result.

<a id="unified-20261122"></a>
## Concise notation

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
values :[]int [1 2 3]
@:
    selected := compress(source := values, mask := values > 1)
    joined := concat(parts := (values, values))
    found := index(items := values, accepts := @(Positive\run))
```

Here Positive\run is an ordinary predicate declared by the example's caller. Found is Maybe, not an index sentinel. Values has dense int storage; selection retains that storage profile. `pending :[]` declares a formal without its own default; its value follows the common argument-filling rules. A concrete void Array has implied element size `sizeof(unsigned char)`; `empty :[]int []` gives an existing empty int Array. Absent names use `uninit:@[]char`; a ready name is a pointer to an existing character Array. `[]@int` and `@[]int` differ. Use `@(\x)` for the address of a graph field: the parentheses include the entire path in the operand of `@`. [Full examples and contracts](CORE_SEQUENCES_REGEX.en.md).

```lmx
wholeMatch(utf8Text("AB-09"), (then (within("A" "Z") times 2) "-" (asciiDigit times 2)))
```

The Pattern is assembled by ordinary operands. The text is literal, the view explicitly chooses UTF-8 scalar positions, and wholeMatch tests the whole input. Builder evaluation is distinct from matching; no regex-string parser is implied.

The common depth transport accepts a signed integer and preserves absence. A custom method may interpret it as another setting and need no Map. Zero-as-maximum, nonnegative depth and the d<=Array-rank check belong to the selected standard Array traversal profile; they are not universal syntax or transport restrictions.

[Traversal depth](OPERATOR_DEPTH.en.md) is the optional final named argument `depth := val`. Plain Map and explicit depth=0 select maximum depth. Positive N traverses N outer logical axes and invokes the selected base handler without automatic remapping. rank remains the number of Array axes. Absent depth is retained for whole-profile selection. `:=` is pointwise assignment; `.:` is slice assignment with broadcasting: RHS axes align on the right to the fixed destination shape and have matching extents or extent 1. [Full contract](TENSOR_EXPRESSIONS.md), [bracket contract](BRACKET_SUBPARSER.en.md).

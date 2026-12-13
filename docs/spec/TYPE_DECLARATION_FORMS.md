# Prefix types, declarations and square initializers

The complete requirement heads a Structure. It determines the type of each new atom in that Structure, including user-defined types. Existing names retain their ordinary bindings. P0 preserves the Structure, including its head and nesting. A named initializer uses `:=`. An anonymous Array accepts a square initializer directly.

```lmx
int:
    x
    a := 1
    b := a
```

```lmx
Struct:
    a := other
    b := a
```

Here `a` and `b` have type `int` in the first example and `Struct` in the second. The RHS must be admitted to that type. An uninitialized field still belongs to its Structure. A user-defined type need not recursively construct a value for each such field. Within a call the walker visits type Structures and modifiers to expose their declared variables. The graph path includes both, as in `D\const\int\x`. Repeated heads are separate occurrences, as in `Pair\[1]int\second`.

All Array and pointer type constructors are prefixes, including in a standalone
TYPE expression with no colon or declared name. Here `type` stands for a type
description or a name in the indicated role.

- `[5]type` is the Array type with extent 5 and element type `type`.
- `type[5]` selects physical index 5 of an existing value.
- `struct\[5]type` selects occurrence 5 of the field named `type` in `struct`.

`type[n]: args` uses `type[n]` as an indexed call head. The ordinary index
selects the callable from `type`, and `args` follow its ordinary call contract.
`[n]type: args` uses a sized Array type as a declaration head. An indexed
assignment, `type[n] := value`, writes the existing selected place.

`@type` has the same spelling in both roles. In TYPE it denotes the address
type for `type`, including in a declaration head. In VALUE it takes the address
of the existing `type`. The consumer
and the written boundary select the role before execution. `@: name` retains
its universal-reference contract.

A primitive, pointer or Array uses a shared descriptor for its complete type. Every mention of `@[]int` or `@[N]int` establishes the target Array type as well as the pointer type. A pointer declaration alone creates no target Array. A Structure is its own type. Admission by structural `satisfies` preserves the declared requirement of the receiving variable. A constructor takes its complete type from the normalized head. Initializer length, row boundaries and reserve never specialize it. See [type identity](ARRAY_STORAGE.en.md#array-profiles).

This chapter explains how declarations distinguish type requirements, names, and initializers. It supplements the [grammar](LMX_grammar.en.md#paths), [place declarations](LMX_semantics.en.md#receiver-args-only), [worked guide](LMX_semantics_guide.en.md#receiver-arities), and [complete type contract](CORE_SEQUENCES_REGEX.en.md#types).

<a id="dynamic-computed-type"></a>
## Receiving dynamic and computed-type declarations

`dynamic: int: x` permits contextual binding with an explicit type. `dynamic: x` combines that permission with type computation from a supplied or selected source. A separate computed declaration such as `type(sample): arg` or `T: arg` with `lmx: T` has no implicit dynamic permission. Reading or filling from an ordinary caller source needs no source modifier. A direct dynamic write to the selected place additionally requires source `dynamic` and the usual lexical write permission.

```lmx
Arithmetic:
    lmx: T
    T:
        a
        b
        c
    return: T
    calculate:
        return: a * b + c
```

```lmx
LikeSample:
    double: sample
    type(sample): arg
    return: type(sample)
    identity:
        return: arg
```

The first algorithm uses the same `T` for three variables and its result. Another type parameter can be declared as `lmx: T2`. The second algorithm uses the sample's declared type directly. In contrast, the parameter in `[](n)T` or `@(n)T` determines a constructor count. See [branch selection](LMX_semantics.en.md#choose-type-branch) for choosing among several algorithms.

Both forms follow ordinary placement rules. In the actual DATA/parent of a callable they contribute formal argument positions; in reached CODE they declare own local places. A visible declaration at a more distant lexical ancestor may instead be external to the current DATA/CODE and permit a caller-place binding. Explicit versus computed type does not decide ownership. Own values filled from a caller remain own values.

The real type of `dynamic: x` is computed by ordinary declaration/admission from the admitted actual or selected source, using its source context. Signatures, reflection and partial retain its position and declaration rather than silently dropping it or substituting `@`. Computed values of explicitly typed variables and general type expressions are unaffected. Actual/default priority and the ordinary selection rule remain in force; a dynamic source cannot rescue a rejected required candidate.

```lmx
ComputedInput:
    dynamic: x
    return: int
    read:
        return: x + 1
```

`ComputedInput\read(7)` supplies one explicit int actual and returns 8. The formal x has computed int type; the caller supplies no binding modifier. An omitted actual can be filled only under the receiving dynamic contract. The example is a normative draft and has not been run against a runtime implementing this new receiver. See [the common binding contract](LMX_semantics.en.md#dynamic-binding) and [standalone examples](examples/dynamic_binding/README.md).

<a id="1-eight-author-approved-forms"></a>
## 1. Eight author-approved forms

Each row is a separate example. `Model` names the existing full structural
requirement and, where used in an initializer, the existing Structure satisfying
that requirement. Repeated names in different rows are not consecutive
redeclarations in one program.

| ID | Exact source | Required interpretation |
| --- | --- | --- |
| T01 | `@Model: p` | A named, uninitialized reference with the complete Model requirement. |
| T02 | `@int: left` | A named, uninitialized reference to int. |
| T03 | `[]Model: arr` | A named dynamic Array with an instance descriptor; elements satisfy Model. |
| T04 | `[]int: values` | A named empty dynamic int Array with its instance descriptor already present. |
| T05 | `[]Model: arr := [@Model @Model]` | One named array initialized with two references to the existing Model value. |
| T06 | `[]Model: [@Model @Model]` | One anonymous array with the same two element values; no variable is invented. |
| T07 | `[]int: values := [1 2 3]` | One named int array initialized with three elements. |
| T08 | `[]int: [1 2 3]` | One anonymous int array initialized with three elements. |

The table rows are independent fragments. For example, the initialized named
and anonymous forms can be written in one program without redeclaring arr:

```lmx
@Model: p
@int: left
[]Model: arr := [@Model @Model]
[]Model: [@Model @Model]
[]int: values := [1 2 3]
[]int: [1 2 3]
```

There is no separate declaration tail meaning “allocate N elements”. An explicit size belongs to the complete head, as in `[N]int: cells`. If all axis lengths are specified, including zero, the declaration immediately creates a fixed descriptor and storage for that shape; its size is immutable and it has no capacity. If any length is unspecified, it creates a dynamic instance with reserve/capacity proportional to the explicitly specified axes, without a prescribed numerical multiplier. `[]int: cells` already creates an empty dynamic Array; an explicit `[]` initializer is also valid. Dynamic resizing is a separate `sys\resize(cells n)` operation, subject to the complete requirement. Neither declaration nor resize invents numeric-zero element values. [Sized prefixes](#sized-postfix) describe the constraints.

For a new name, `name := initializer` initializes the place with the head’s requirement. A known name follows its existing contract. The square group after the colon in an anonymous declaration supplies its initializer directly.

For a type admitting absence, such as a typed pointer, an omitted initializer may leave zero payload bytes; it does not manufacture null. An admitted literal `0` pointer initializer constructs null under that initializer contract. Array declaration always constructs its instance descriptor in value: `uninit:Array` does not exist. Fixed storage may contain primitive element values that are not yet initialized. TYPE inspection neither executes a written initializer nor constructs an instance. DATA/CODE placement, const/immutable places and admission keep their ordinary rules. A call rejects two distinct variable declarations of the same name at one level in its DATA or CODE; reexecution of one source declaration is not another declaration. Same-named Structures may coexist and are selected by occurrence index.

The square constructor admits each element against the complete left requirement
and retains its actual value, reference identity and supported storage profile.
The two explicit `@Model` occurrences preserve the same Structure identity;
they neither expand its fields nor construct two new Model objects. Initializer expressions execute once in their ordinary order;
ready source records are not executed as code. Admission of an existing Array
does not retag its actual elements or invent a new storage layout.

<a id="initializer-literals"></a>
### Numeric literals in a typed initializer

A written numeric literal is not a ready variable of a separately imposed
int type. Its source descriptor records the spelling, such as typeDecimal
or typeHex; the receiving place supplies its declared numeric type. In a
typed Array initializer, the complete left requirement supplies that place's
element requirement directly:

```lmx
[2][2]double: a := [2 0; 0 4]
```

These representable literals initialize double elements. No intermediate
int Array or implicit conversion of a ready int Array is required. A ready
source value, in contrast, keeps its actual type and follows ordinary
admission/conversion rules. This is the existing distinction between a
number's source descriptor and the declared type of its receiving place,
not a new promotion rule.
[Value records](kernel-implementation.en.md#value-record) ·
[Typed square initializers](LMX_grammar.en.md#array-rank-and-values).

## 2. Composed types retain their order

The leftmost prefix is outermost. Pointer depth and Array rank are limited by
available resources. Consecutive empty or sized Array prefixes describe
logical axes of one flat Array; they do not construct a tree of row objects. Type construction creates an interned type description, not
the arrays or pointees described by it.

| Requirement | Named declaration | Composition |
| --- | --- | --- |
| `@int` | `@int: p` | Reference to int. |
| `@@int` | `@@int: pp` | Reference to an int reference. |
| `@@@int` | `@@@int: ppp` | Reference depth three; deeper finite compositions follow the same rule. |
| `[]@int` | `[]@int: pointers` | Array of int references. |
| `@[]int` | `@[]int: arrayPtr` | Reference to an int array. |
| `[][]int` | `[][]int: plane` | Rank-two flat Array of int; one contiguous element store. |
| `[][][]int` | `[][][]int: arr` | Rank-three flat Array of int; all three axis sizes remain unspecified in this requirement. |
| `[][3]int` | `[][3]int: plane` | Rank-two flat int Array; unconstrained first extent and second extent 3. |
| `[2][5]int` | `[2][5]int: plane` | Rank-two flat int Array constrained to shape `[2,5]`. |
| `[2]Model` | `[2]Model: models` | Length-two Array with the complete Model element requirement. |
| `[]@[]int` | `[]@[]int: links` | Ordinary Array of references satisfying the int-array requirement; no extra container kind. |
| `[]@@int` | `[]@@int: chains` | Array of references of depth two. |
| `@[]@int` | `@[]@int: pointerArrayPtr` | Reference to an array of int references. |
| `[]@` | `[]@: refs` | Array of raw void-pointer values. |
| `lmx` | `lmx: link` | Distinct lmx-link to the Array representing an existing LMX Structure; same address value as `@link`, different TYPE/translation. |
| `[]lmx` | `[]lmx: links` | Array storing such lmx-link values directly. |
| `@[]Model` | `@[]Model: modelsPtr` | Reference to an array with the complete Model element requirement. |

A prefix applies to the entire base type. `[]@Lib\Model` is an Array of references to `Lib\Model`, and `@[]Lib\Model` is a reference to an Array of that type. Qualified bases retain their path as written. A round group attached to a
prefix is never a description of the base: after `[]` it is the rank or the
array of axis sizes, after `@` the depth (section 6). An Array of `Model` is
written `[]Model` (the author's clarification of 2026-12-01). Different derived
requirements are not merged merely because their machine sizes match.

An address initializer is a value expression after the declaration name:

```lmx
int: value := 7
@int: p1 := @value
@@int: p2 := @p1
@@@int: p3 := @p2
```

The prefix address operation `@value` and the prefix type constructor `@int`
therefore have different roles. Declaring a deeper reference without an initializer
does not allocate the intermediate chain shown in this initialized example.

<a id="omitted-array-element-type"></a>
### Omitting the Array element type

In TYPE, an Array prefix with no following element type is a complete **void
Array** requirement: it does not constrain the element type. Written axes and
sizes still apply. `[](3)` is `[][][]`, with three unspecified axes;
`[]([2 3])` is `[2][3]`, with exact extents 2 and 3. Adding an explicit base
gives `[](3)int` or `[]([2 3])int`. The group after `[]` supplies the rank or
the extent vector in both cases; it never supplies a base model.

```lmx
[](3): anyVolume
[](3)int: intVolume
```

Both declarations create dynamic instance descriptors without guessing unspecified axis lengths. The concrete int form is an empty dynamic int Array; the generic void form does not invent an element layout, machine size or zero values. A void Array requirement is not `[]@` and does not force reference storage on an admitted dense Array. Its TYPE description is real even when mentioned only behind a pointer. This rule changes neither compact `[](name)` declarations in NAME role nor the empty Array value `[]` in VALUE role.

## 3. Universal references are still ordinary value declarations

```lmx
@: model := @Model
@: resource := @Resource
```

Both declarations create void-pointer places. Explicit `@Model` and `@Resource`
supply pointers to the existing Structures without expanding their fields.
For another example, let `myModel` denote a Structure satisfying `Model`. In `@: ptr := @myModel`,
`ptr` is a void pointer to that Structure. In `@Model: ptr := @myModel`, the place name and target
are the same, and the `@Model` head requires the target to satisfy `Model`. Omitting the value
as in `@Model: ptr` leaves a typed pointer place uninitialized. The same argument order applies in
`@: Model := p`: `Model` names the void-pointer place and `p` supplies its value. Preserve these roles when migrating declarations.

Trailing type constructors and the former type-after-name or type-before-name
tails require migration. In current source, indexed heads retain their ordinary
call meaning.

### An ordinary pointer to one written anonymous group

`@: held := (group)` declares an ordinary pointer to the anonymous Structure supplied by that one group. The empty form `@: held := ()` also has a real target; it is neither an absent Array nor a null pointer. This is the established declaration receiver contract. The anonymous group is itself an LMX Array/Structure. Bare or computed lmx values inside it keep their own expression boundaries, and the declaration consumes the initializer under its established contract. A sole initializer does not permit arbitrary removal of group boundaries.

For later pointer rebinding, an explicit stage is available:

```lmx
@: replacement := (copy(@Source))
destinationPointer := replacement
```

Here Source is an existing Structure and destinationPointer is a compatible writable ordinary pointer place. The declaration consumes its one group; the later assignment receives an ordinary pointer RHS. It does not reinterpret a naked lmx-link as a pointer or introduce `@(copy(...))` syntax. This is the group contract recorded in [S5 decision 1](../../design/pointer-forms/S5-SWITCH-CRITERION.md), with the empty-group leaf confirmed in [path review §12](../../design/path-step/REVIEW-DESIGN-PATH-STEP.md).

## 4. Acceptance across documentation and code

| Check | Required observation |
| --- | --- |
| Positive forms T01–T08 | Every exact source above is retained in the readable acceptance material and accepted through the ordinary declaration mechanism. |
| Head and name | Resolve an existing binding first. A new atom takes its type from its enclosing Structure. |
| Anonymous square initialization | T06 and T08 yield one Array value and declare no invented name; named and anonymous initializers have the same element admission. |
| Array construction versus pointer absence | T03/T04 have instance descriptors immediately; explicit empty initialization is also valid. T01/T02 may retain absent pointer values without constructing pointees. |
| Model identity | Both positions of `[@Model @Model]` preserve the original reference identity without deep copy or reparenting. |
| Composition | Pointer/array prefix order, complete model requirements and arbitrary supported finite depth survive normalization, copy, serialization, interpreter and native lowering. |
| Value initializers | Genuine `@: model := @Model` and `@: resource := @Resource` remain valid universal-reference initializers. |
| Source carriers | Check standalone `.lmx`/`.lm3` files, Markdown LMX fences, JSON code fields and source-generating strings; generated mirrors agree with canonical inputs. |
| Declaration, call and write | `[N]T: value`, `T[N]: args` and `T[N] := value` select declaration, call and write before effects. |

Square brackets also retain their other ordinary roles. An attached type
prefix `[]T` or `[N]T` constructs an unsized or sized axis requirement in TYPE;
`a[i]` indexes a value in VALUE/PLACE; a square initializer
supplies elements. Standalone `[items]` in VALUE position constructs an ordinary
anonymous Array using its constructor's element-storage contract. Square
syntax is interpreted under that constructor's element-type contract. It is
one VALUE even when empty or singleton; its presence does not add arbitrary
outer arguments or remove the dimensions of a typed Array. A single `arr[k]` is flat access
at every rank; a complete adjacent coordinate chain uses the same flat storage.
Backslash indexes use ordinary Structure paths: when i selects struct2 and j
selects field, `struct\struct2\field` equals `struct[i]\[j]`, and
`struct\struct2\field[k]` equals `struct[i]\[j]\[k]`. There is no special
nested-container operation.


<a id="array-rank"></a>
## 5. Rank, written sizes, and flat storage

`[][][]int: arr` declares a rank-three requirement on one flat int Array.
Without an initializer it is an empty dynamic Array with a real descriptor. Its three unknown extents
remain unknown unless they can be derived from the actual complete type and
length. To retain shape `[2,2,2]` in the type itself, use `[2][2][2]int`.
When the required dimensions are available, `arr[5]` and `arr[1][0][1]`
address the same place without manufacturing row or layer objects. Flat access
remains available when complete coordinates cannot be resolved.

Every Array object has its primary Lmx instance descriptor in value, with parent/length/storage. `lmx` is a distinct link type to the Array representing a Structure. A bare link used as a value preserves its target Array as a group in the current expression; `@link` yields the ordinary target pointer with the same address value, without an extra indirection.

Ordinary pointer RHS and numeric address candidates use existing pointer admission through the conversion table and satisfies; Array RHS through an Array pointer copies into target storage. Address 0 passes ordinary admission, with no special assignment branch.

Array value assignment copies into existing target storage and changes none of descriptor, parent, TypeRef, length or storage pointer. Exact shape and snapshot-before-writes still apply.

The complete axis requirements select fixed storage with no capacity or dynamic storage with capacity. Only a dynamic instance may omit its optional reserve entry at capacity=length, when `sys\capacity` returns length; fixed capacity/reserve queries are inapplicable. No hidden shape prefix or Lmx field is introduced.

A View's system-parent access context remains separate from the primary instance descriptor, shared TYPE and optional dynamic reserve.

The type of a constructor result is determined only by its normalized complete left requirement. Its canonical immutable system Structure is interned when that TYPE is mentioned and directly addressed by TypeRef. Initializer dimensions, names and dynamic reserve do not specialize it. Admission checks compatibility; it does not itself copy or retag a source. Assignment into an existing Array separately copies admitted elements after exact-shape validation. To retain an existing Array's identity and actual TYPE, pass a pointer to it. [Type identity and compatibility](ARRAY_STORAGE.en.md#array-profiles) retain directed admission.

`[arr2]` gives one ordinary anonymous Array element referring to arr2, without
copying its elements, flattening the singleton, or broadcasting it. A ready
reference in an ordinary Structure follows the same graph and path rules as
any other field. Composition such as `[]@[]int` introduces no array-of-arrays kind.

### Anonymous initializer Structures and ordinary DATA fields

The following forms validate the same rectangular initializer and construct
identical flat payload under the same [][]int requirement. They do not retain
initializer-derived extents as part of that type or elsewhere:

```lmx
[][]int: [a b c; a b d; a b c]
[][]int: [[a b c] [a b d] [a b c]]
```

The temporary row shape here is `[3,3]`; the written spaces separate row regions.
The numeric forms `[1 2; 3 4; 5 6]` and `[[1 2] [3 4] [5 6]]` similarly
validate `[3,2]` and flatten to values 1 through 6. Their [][]int TypeRef still
contains two unspecified extents. To retain exact dimensions, write them in the
left requirement. Unknown shape does not prevent ordinary flat storage.

Explicit rows must be rectangular and satisfy any written sizes. Both
`[a b c; a b c d; a b c d e]` and `[[a b c] [a b c d] [a b c d e]]`
fail with lengths 3/4/5; `[[a b c] [a b d] [a b c d]]` fails with lengths
3/3/4. These are translator/interpreter diagnostics, not new LMX throw types.

Ordinary DATA declarations below are nevertheless valid and equivalent:

```lmx
Struct: [a b c] [a b d] [a b c d]
Struct: (a b c) (a b d) (a b c d)
```

They contain three ordinary anonymous Structure values of independent lengths;
no typed rank-constructor asks them to share a rectangular shape. The receiving
role and clean graph control consumption, without bracket-origin flags. A VALUE
constructor `[arr2]` still yields one whole child rather than flattening it.

A current-level semicolon splits typed initializer rows through common P0;
inner calls, literals, and nested regions retain their own separators. The
receiver validates and fills flat storage without retaining a second graph or
recovering old row boundaries later. [Complete rules](ARRAY_STORAGE.en.md#shape-inference)
distinguish construction validation from a later operation that needs shape.


<a id="dynamic-postfix"></a>
## 6. Dynamic prefix counts: `[](N)T` and `@(N)T`

In `[](N)T` the number specifies how many array prefixes to apply. In `@(N)T` it counts pointer prefixes. Read the count once to form the resulting type.

`[](N)T` has the same complete requirement as applying N consecutive `[]`
prefixes before T. `@(N)T` applies N consecutive `@` prefixes before T. They do not
replace the repeated spellings: `[](3)int` equals `[][][]int`, and `@(3)int`
equals `@@@int`. Each form preserves the entire left requirement.

| Written | The same requirement |
| --- | --- |
| `@(2)T` | `@@T` |
| `[](2)T` | `[][]T` |
| `[]([2 3])T` | `[2][3]T` |
| `[]([2 3])Model` | `[2][3]Model` |

The group holds an ordinary expression. An integer result is the number of
axes after `[]` and the depth after `@`; an Array of integers after `[]` gives
the exact axis sizes. The result is stored in the canonical type description.
The group is never a description of the base.

The general spelling is `[](axes)` with an optional element base such as
Model: the axes are given by a number (axes without sizes) or by an array
(axes with sizes). Without that base the Array requirement is void. A more general type admits a
less general one at assignment, and the types do not change; the reverse is
not admitted.

```lmx
[](1)int: [1 2 3 4]
@(2)int: ptr_to_ptr
[](1 + 2)int: volume
@(1 + 2)int: ptr3
```

The first line constructs an Array with rank 1 and length 4. The count 1 is
neither length nor capacity. The second declares an uninitialized place with
a pointer-depth-2 requirement and allocates no chain of pointed-to objects.
The last two show ordinary expressions, not a digits-only count syntax. An
Array declaration without an initializer still creates its descriptor. A rank count alone selects dynamic storage, without guessing extents or initializing primitive elements.

N is an ordinary integer expression. The common TYPE consumer obtains it
exactly once, when that complete requirement is consumed, using its original
context. P0 preserves the complete head and count-expression region without
computing it. Reusing the resulting interned requirement does not reevaluate
its source expression. The value must be a positive finite integer supported
by available resources. Zero, negative, or noninteger counts are not admitted;
this addition defines no rank-zero or type-erasure meaning and no new exception
family. The usual type-requirement diagnostic and resource contracts apply.

When a counter is an expression, the written form keeps the expression in the graph: at the creation of the TYPE the builder makes one Structure with a system name — the written sequence of prefixes with every expression counter replaced by `n` numbered from zero in the written order, the base under its real name, literals kept, no expression text in the name (the author, 12 December 2026; [the note](../../design/stage-3-translator/TYPE-TEMPLATE-STRUCTURE.md)). The Structure's fields hold the counter expressions in the written order; the approach covers every similar case: an expression counter after either prefix, `[` or `@`, with any base — `@(n)struct` makes the Structure `@(n0)struct` with the field `n`, while `@struct` without an expression derives from the type; the template name is duplicated in the canonical type description, and different descriptions of one type unify to the internal (the shortest) variant. A form whose counters are all literals needs none of this — it is computed from the type in `{type value}` and makes no such Structure. This is the norm of 12 December 2026; the draft does not build this Structure yet.

A counter computed at run time — an expression with a variable, a call or a custom operator — makes the type general, and a general computed type has a descriptor of its own. `@(N)type` is the analog of `[N]type`, not of `[]type`: it is a type computed when the program runs. Two computed types are one type exactly when their templates are equal — the constant parts equal as numbers and the computed places matching. At run time a computed type becomes concrete: `[n]int` with `n = 4` is in fact `[4]int`, and the concrete descriptor need not store the general one. A general type admits a concrete one; a concrete type admits a general one only when the parameters match. The graph builder knows the operators built into the kernel — all of them, without exception, including those written with letters; an expression whose every operand is known to the builder and whose every operator is built in is final and computable at the build stage, in a type counter and in a declaration value alike: `int: i := 2 * 3` becomes `int: i := 6`, and the final primitive `{int 6}` enters the graph; numbers are untyped constants, and special TYPEs were created for them. A custom operator is a method of the program: the builder knows that it is an operation — its operatorPriority comes from the DATA of its target — but not its computation, so an expression with a custom operator is not computed at the build stage even when all its operands are numbers, and a value with a variable is not computed either; both stay in the graph as expressions and are computed when the program runs. A constant word whose record is its value, a number under const, is not a variable: its value is known to the builder. Only an axis size can be undefined, as in `[]type`; the nesting of pointers is never undefined. A value with a variable, a call or a custom operator the builder does not compute: it stays a Structure with a head executed in a frame — arrays whose sizes come from a variable, a call or a custom operator activate only in a frame, and in the graph they are structures (the author, 12 December 2026, and the consequences of the lead; [the note, section 2a](../../design/stage-3-translator/TYPE-TEMPLATE-STRUCTURE.md#type-template-general-and-concrete)).

<a id="extent-vector-prefix"></a>
### Array of axis sizes

In `[](sizes)T`, the attached expression may yield a nonempty
one-dimensional Array of finite nonnegative integers. Each element gives one
exact axis size in outer-to-inner order. For example, given an element type `T`:

```lmx
[]int: sizes := [2 2 3 3]
[](sizes)T: customTypeArray
```

The declaration has the complete type `[2][2][3][3]T` and immediately creates fixed storage for 36 T elements, without capacity; their primitive values need not yet be initialized. Mentioning the same TYPE alone does not create this instance. The sizes may be written
in place: `[]([2 3])Model` is `[2][3]Model`. The two spellings
produce the same canonical TypeRef, including when consumed as standalone
TYPEs. The TYPE consumer obtains the Array once and snapshots its sizes before
admitting any initializer elements. Each zero is an exact extent. An empty
vector, a negative or noninteger extent, or an unsupported size is diagnosed
under the ordinary TYPE contract. The resulting description retains the sizes
by value and stays valid if the input Array later changes. An integer operand
still gives a count of unspecified axes. The rule applies to Array prefixes.

The outer constructors are written first. Successive count and size
expressions are consumed once in written order:

```lmx
[](R)@(P)int: pointers
@(P)[](R)int: arrayPtr
```

The first has R Array axes with a depth-P pointer element requirement. The
second has P pointer levels to an Array with R axes. P and R are ordinary
positive integer expressions; each written occurrence is obtained once in
its consumption order. The first declaration creates a dynamic Array instance, whose pointer elements may be uninitialized; the second creates no Array instance. Both complete TYPE descriptions and the second pointer's Array target description are materialized on mention. The two requirements remain distinct.

The attached count region belongs to the prefix TYPE requirement. It is not an Array index, an initializer, a size tail, or the arguments of a subsequent call to a constructed type value. The common P0 and receiving-role machinery retain these boundaries; a separate parser or textual expansion into N source prefix nodes is not introduced.

In a completed declaration Frame, `@(name)` and `[](name)` use the ordinary NAME contract. In TYPE the attached group is always a count and never a description of the base. When an explicit base T is written, it follows the attached count: `@(N)T` or `[](N)T`.

An Array TYPE may end without an element type: `[](3)` is a complete void Array requirement with three unspecified axes, as described [above](#omitted-array-element-type).

In an Array prefix chain the last counted address prefix can also end the TYPE with an implicit address base. `[](2)@(3)` is the same requirement as `[][]@@@`: two unspecified axes with depth-three address elements. `[]@` and `[5]@` have depth-one address elements and one axis, unspecified and fixed at five respectively. These are complete TYPEs on their own.

With `: NAME` the same TYPEs declare places, for example `[]@: voidarray`, `[5]@: voidarray` and `[](2)@(3): arr`. An omitted initializer still creates an Array descriptor: `[5]@` has fixed storage for five pointer elements (whose values may be uninitialized); the unsized forms are dynamic. These boundaries are determined before N is evaluated.

Written Array rank/axis constraints belong to its canonical TypeRef description.
Unspecified axes remain unspecified except for values derivable from TYPE and
length for ordinary owned storage. An explicit View has its separately validated
access context in system parent. Fully specified lengths select fixed storage without capacity; otherwise storage is dynamic. Only dynamic capacity=length can omit a reserve entry. Pointer counts add no Lmx field or user-graph field. See
[grammar](LMX_grammar.en.md#dynamic-type-postfix) and
[storage](ARRAY_STORAGE.en.md#dynamic-postfix).


<a id="sized-postfix"></a>
## 7. Explicit and dynamic axis sizes: `[N]T`, `[][N]T`, and `[A][B]T`

A number inside a bracket pair gives the length of that axis. Empty brackets leave the length open. Read the pairs from left to right to recover the shape.

Each adjacent square type prefix contributes one axis, in outer-to-inner
order. `[]` leaves its extent unconstrained; `[E]` fixes it to the obtained
nonnegative integer result of E. The same one flat Array and primary Lmx
descriptor are used. Its TypeRef retains only the normalized left requirement;
fixed storage has no capacity; only dynamic reserve greater than length requires the optional capacity entry.
There is no array-of-arrays category, hidden
row allocation, or new field in Lmx or the fixed TYPE-record layout.

These four separate named declarations give the same flat values, but their
different left requirements do not all denote the same type or retained shape:

```lmx
[][3]int: var := [1 2 3    4 5 6]
```

```lmx
[][]int: var := [1 2 3;    4 5 6]
```

```lmx
[][]int: var := [[1 2 3]  [4 5 6]]
```

```lmx
[][3]int: var := [1 2 3
              4 5 6]
```

Each also has the corresponding anonymous form with `var` omitted. The fixed
last extent 3 and six flat elements determine the first extent 2. An ordinary
line break inside the bounded initializer is whitespace, not a shape marker;
the current-level semicolon and explicit row regions retain their established
structural meaning. A flat initializer does not require invented row nodes.
The first and fourth have type [][3]int, with shape `[2,3]` derivable from
length. The second and third have type [][]int with two unspecified sizes.
Their row boundaries validate construction but are not preserved in TYPE or
instance metadata. In particular, `[][]int` and `[](2)int` remain the same type.

The following author-provided forms are admitted under the same rule:

```lmx
int: N := 3
[][N]int: [1 2 3    4 5 6]
[][N + 1]int: [1 2 3 4 5 6 7 8]
[2][5]int: [[1 2 3 4 5] [1 2 3 4 5]]
[2][5]Struct: [[a b c d e] [e d c b a]]
[2]Struct: [a b]
[2]Struct: var := [a b]
[]Struct: var := [a b]
```

Here Struct denotes an existing complete model and a through e denote values
admitted by that model. `[2]Struct` is the abstract requirement “Array of Struct
elements of length 2”; the complete form `[2]Struct: [a b]` initializes an
anonymous value under that requirement. `[2]Struct: var := [a b]` instead declares
the named place var. `[]Struct: var := [a b]` has the same initialized length but
does not state a length constraint. These are alternative examples; repeated
var names do not mean that a program must declare each example together.

### Complete parsing and one evaluation

Every nonempty `[E]` region is parsed by common P0 with the full ordinary
expression grammar. It is not a digits-only extension or a special parser.
Arithmetic, groups, paths, calls, and conditional expressions retain their
normal contracts. For example, with N equal to 3:

```lmx
[][N + 0]int: [1 2 3 4 5 6]
[2][N]int: [[1 2 3] [4 5 6]]
```

Calls and nested indexing remain ordinary expressions too:

```lmx
[]int: row := [1 2 3]
[]int: sizes := [2 3]
int: axis := 1
[][length(row)]int: [1 2 3 4 5 6]
[][sizes[axis]]int: [1 2 3 4 5 6]
```

Only the outer `[E]` adds a type axis. The contents E are consumed as an
ordinary expression; the nested `sizes[axis]` indexes an existing VALUE and
does not add another type axis. TYPE is not propagated indiscriminately into
all nested square regions.

The TYPE consumer obtains every written extent expression once, in written
order and in its original context, before admitting that declaration's
initializer. Full ordinary expression parsing does not imply that P0 executes
the expression. Its obtained integer is retained as part of the normal complete
requirement. Reusing the requirement does not reevaluate E or track later writes
to its variables. Negative, noninteger, unavailable, or unsupported sizes are
diagnosed through the ordinary translator/interpreter contracts, without a new
catchable exception family. Size products and offsets are checked without
wraparound into an apparently valid size.

An extent may be zero; a rank or pointer-depth count must still be positive:

| Type form | Meaning |
| --- | --- |
| `[3]int` | One axis of length 3. |
| `[][3]int` | Two axes; the second has length 3. |
| `[](3)int` | Three axes with unconstrained extents. |
| `[](1)[3]int` | Two axes, equivalent to `[][3]int`. |
| `[0]int` | One axis of length zero; declaration creates a fixed empty instance immediately, without an initializer or capacity. |
| `@(3)int` | Three pointer levels, with no axis added. |

The existing left-to-right composition order continues to apply across pointers:
`@[2]int` is a reference to a length-two int Array, whereas `[2]@int` is a
length-two Array of int references. Declaring `@[2]int: p` without an initializer leaves an absent pointer and creates the pointer and target TYPE descriptions, without a target instance. Declaring `[2]@int: refs` immediately creates fixed Array storage for two pointer elements, whose values may still be uninitialized. Neither declaration manufactures a chain of pointees.

### Admission, shape inference, and the indexing distinction

Constructing `[]T` gives one open axis and dynamic storage. Its TYPE requirement can admit a more specific compatible flat Array, including a matrix, but type admission alone is not an assignment or alias. With `@[]int: p := @matrix` for a `[2][3]int` matrix, p retains the existing target identity and TypeRef and `length(p)` is 6. Assigning the matrix value into an existing Array instead copies elements after the destination's exact-shape checks; its descriptor and type remain its own. A flat `[]int` of length 6 does not establish a `[2][3]int` shape merely through length. [Directed Array admission](ARRAY_STORAGE.en.md#array-admission).

Explicit size constraints belong to the complete derived requirement. They
refine its unsized counterpart: a conforming `[2]T` satisfies `[]T`, while
an actual `[]T` does not satisfy `[2]T` merely because its current length is
two. Required sizes must follow from the actual type; an otherwise ambiguous
admission is rejected. Runtime length, derived access geometry and bounds
checks do not authorize narrowing the source type. Type-pair caching retains
stable type relations; operations still check mutable state where required.
Length/capacity changes do not create a new type, and resize must respect
the existing fixed constraints.

Dynamic reserve and admitted dynamic resize retain the same **actual TypeRef** and primary descriptor; resize may change its storage pointer. Fixed size cannot change and fixed Arrays have no reserve/capacity. Ordinary Array assignment copies elements into existing storage and changes neither TypeRef nor any descriptor field. A pointer formal can retain an existing actual Array as an alias; an Array formal has its own construction/copying contract. The [complete identity and compatibility rules](ARRAY_STORAGE.en.md#array-profiles) include equal []int types for lengths two and three, and distinct [2][3]int and [3][2]int types despite equal total lengths.

A rank-one initializer opens its anonymous Structures into one flat element stream. At higher ranks, sibling Structures must describe a compatible shape. For a flat portion at any depth, the element count must satisfy the product of the remaining written extents. The initializer's discovered extents do not enter the retained type.

A single unspecified size can be derived from TYPE and length by exact division by a positive known product. Several unknown sizes, or an unknown multiplied by zero, remain unspecified. Flat `[][]int: [1 2 3 4 5 6]`, `[0][]int: []`, and `[][0]int: []` are therefore valid storage declarations; they do not guess a complete shape.

Missing dimensions are an error only when a later consumer needs them. Contradictory written sizes, nonrectangular rows, or impossible length/product are still errors. No factorization, implicit reshape of a ready value, or inference from indentation is performed. The [complete algorithm and positive/negative examples](ARRAY_STORAGE.en.md#shape-inference) also cover empty Arrays and zero extents.

`[2]Struct: [a b]` and `Struct[2]:= [a b]` are different constructions. The
first example has a declaration colon and the sized TYPE head described above.
In the second, `:=` is one assignment operand, just as in `Struct[2] := [a b]`:
the existing VALUE named Struct is indexed at 2 and that place receives one
ready Array `[a b]`. The actual value must admit that index and assignment.
No Array declaration or size constraint is inferred from `:=`.

This distinction does not make every indexed head before `:` a type. An ordinary
indexed receiver/callable VALUE keeps its existing call contract. The common
head-resolution and receiving-role mechanisms determine TYPE versus VALUE;
capitalization, trial execution, and a spelling-specific rewrite do not.

Canonical storage and inference rules: [English](ARRAY_STORAGE.en.md#sized-postfix)
and [Russian](ARRAY_STORAGE.ru.md#sized-postfix).


<a id="type-descriptor"></a>
## 8. TypeRef and the canonical system Structure

Every type, including primitive int, is represented by TypeRef: an ordinary
direct address/reference to its canonical immutable system description Structure.
Type constructors `[]T`, `[N]T`, `@T`, and signature producers return TypeRef;
`type` return TypeRef, and `types` yields references to descriptions.
They do not return int counters, table indices, or encoded tags. Dynamic type
construction interns equal normalized requirements instead of forcing a fresh
identity on every evaluation.

```lmx
[]int: arr := [1 2 3]
lmx: arrayType := type(arr)
@: description := sys\descriptor(arrayType)
```

arrayType and description refer to the same canonical system Structure.
`sys\descriptor(type(obj))` therefore returns the description itself through
the more specific canonical system-TYPE contract. Since the description is
already a Structure, this contract takes precedence over the ordinary object
branch for that canonical object; no user field pattern or name grants that
status. Integer-code lookup and treating an arbitrary int as an address are
not compatibility aliases.

For an ordinary Array/Structure value, `sys\descriptor(obj)` still returns the
three live primary-field addresses; its zero-argument form still selects current
DATA. The TypeRef overload allocates no new box, instance shape record, or
per-query copy. A saved TypeRef remains the same immutable type description;
dynamic reserve/resize do not switch it. Pointer rebinding selects another target, while Array value assignment preserves the destination descriptor and TypeRef.

The Structure exposes the complete normalized type, written rank/size
constraints, element/storage contract, direct compatibility relations, and
the rules for deriving available sizes. A capacity query is applicable only to a dynamic instance and reads its reserve association or, if absent, its length. Fixed Arrays have no capacity.
It contains no per-instance initializer shape or reserve. Description objects
have a finite bootstrapped meta-description; ordinary graph cycles support
`type(arrayType)` without infinite allocation.

The `{type value}` prefix now stores TypeRef immediately before a genuine
initialized payload. Its offset is `sizeof(TypeRef)` in bytes, not a fixed
four bytes or universally `sizeof(size_t)`. Dense elements and arbitrary native
locals do not each gain a tagged-record prefix. Uninit has no payload for types admitting absence, including pointers; an Array always has its instance descriptor in value. The
[record ABI](L2_spec_en.md#value-record) defines alignment and address lifetime;
cross-context restoration interns descriptions and relocates references rather
than persisting raw pointer values.

Full descriptor contract: [English](ARRAY_STORAGE.en.md#type-descriptor) and
[Russian](ARRAY_STORAGE.ru.md#type-descriptor).


## 9. Operation depth and instance context

Array rank in a type constructor is the positive number of logical axes; `.(d)op` supplies **depth of one external traversal**. Positive d visits d outer axes and leaves K−d axes in each cell. It must not exceed the rank K of an iterated Array. Explicit zero means maximum depth, reaching scalar elements. Absent depth remains absent and selects the receiver's default; whole `[op]` without a modifier receives whole objects. These choices do not change TypeRef. [Depth contract](OPERATOR_DEPTH.en.md).

Once cells are selected, the wrapper invokes the base handler without another automatic Map that would erase depth. Unsupported remaining Array cells are diagnosed. Explicit ordinary operations in a user's body are unaffected. Scalars and explicitly held arguments contribute no synthetic axes.

Ordinary Array operators are pointwise, including `*` and `:=`. `[*]` selects a matrix/tensor product; `.:` assigns a slice with RHS broadcasting. The element contract remains concrete: `[]int` stores ints, `[]@` raw pointers, and `[]lmx` validated Structure-link values. Text remains an Array of its character type. Unsupported element operations are application diagnostics.

A nonoperator lmx returned to an Expression retains the boundary of its target Array, including after computation. Every anonymous group is also an LMX Array/Structure. The selected consumer obtains its value or reads its elements under its own contract; adjacent expressions are not joined.

Ordinary pointer RHS and numeric address candidates follow existing pointer admission; an Array RHS through a pointer-to-Array copies into its target storage. `@link` explicitly supplies the ordinary pointer with the same target address. Passing a named Structure explicitly whole uses `@Struct`. [Pointer assignment](LMX_semantics.en.md#pointer-assignment).

The Array's primary instance descriptor is in its value. A View's separately required access context is available through its **system parent**. Ordinary construction and deep merge build a derived access context; copy transfers prepared field addresses with shared original targets. Their respective contracts preserve required source/owner relationships, logical region, lifetime and rights. A same-named user field is not a hidden header accessor. Context does not refine an owner's canonical type from initializer rows. Persistent Views initially retain their source and reject invalidating backing/shape/length changes; temporary depth-selected cells cannot escape without retained context or materialization. [Storage and parent contract](ARRAY_STORAGE.en.md#parent-context).

This distinction preserves all prefix type forms and the TypeRef ABI above. New `[op ...]` grammar is documented in [the bracket contract](BRACKET_SUBPARSER.en.md); complete algebra, result, View and execution contracts are in [the tensor specification](TENSOR_EXPRESSIONS.md).

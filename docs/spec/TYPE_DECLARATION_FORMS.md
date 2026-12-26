# Prefix types, declarations and square initializers

A single declaration uses `name :TYPE value`. The colon touches the complete type. The graph contains a directly named `{type value}` record, so `S: a :int 5` exposes `S\a`. The type may be supplied by a descriptor variable: `a :T b`.

```lmx
i :int 5
ptr :@Model @myModel
int: a := 1, b := 2
```

A grouped primitive declaration is a dense named array: `int: a := 1, b := 2` is `[2]int` with contiguous values, and names in the arena's `address → name` table. Paths retain the group, for example `S\int\a`. `T: a := 1, b := 2` follows the same rule after resolving `T`.

Ordinary user Structures do not declare variables of their own type. Use `lmx` and typed pointers for structural values. Direct children of `case` are branch Structures even when their heads are primitive type names. Repeated declarations are allowed; once a same-level name repeats, use `(number)name` for an unambiguous occurrence.

Single and grouped declarations work in CODE. Actuals suppress defaults. An unfilled required place is an error. Use single declarations for published storage and one-variable groups. Keep other existing groups of two or more.

All Array and pointer type constructors are prefixes, including in a standalone
TYPE expression with no colon or declared name. Here `type` stands for a type
description or a name in the indicated role.

- `[5]type` is the Array type with extent 5 and element type `type`.
- `type[5]` selects physical index 5 of an existing value.
- `struct\(5)type` selects occurrence 5 of the field named `type` in `struct`.

`type[n]: args` uses `type[n]` as an indexed call head. The ordinary index
selects the callable from `type`, and `args` follow its ordinary call contract.
`args :[n]type` uses a sized Array type as a declaration head. An indexed
assignment, `type[n] := value`, writes the existing selected place.

`@type` has the same spelling in both roles. In TYPE it denotes the address
type for `type`, including in a declaration head. In VALUE it takes the address
of the existing `type`. The consumer
and the written boundary select the role before execution. `name :@` retains
its universal-reference contract.

See [type identity](#declaration-type-identity), the [grammar](LMX_grammar.en.md#paths), and [declarations of places](LMX_semantics.en.md#receiver-args-only).

<a id="declaration-type-identity"></a>
## Type identity in declarations

Primitives, pointers and Arrays use complete type descriptions. `@[]int` and `@[N]int` include the target Array type. A pointer declaration alone does not create that Array. A Structure is its own type, and structural `satisfies` preserves the receiving requirement. Permanent common types share descriptions of their complete normalized requirements. Each evaluation of a computed type creates its description in the current frame's local type descriptor. Initializer length, row boundaries and reserve keep the declared requirement. See [Array type identity](ARRAY_STORAGE.en.md#array-profiles), the [complete type contract](CORE_SEQUENCES_REGEX.en.md#types), and [computed TYPE and occurrence templates](#computed-type-templates).

<a id="dynamic-computed-type"></a>
<a id="context-computed-type"></a>
## Computed types and context binding

`context` permits a declaration to look for a value in the caller's namespace. Every such declaration has a type. Use `context: x :int` for a fixed requirement, `context: x :T` with a preceding `T :lmx` for a type parameter, or `context: x :type(sample)` to use another variable's declared type. The forms `dynamic: x` and `context: x` are invalid. An ordinary `x :T` or `x :type(sample)` does not grant context access.

Reading from the caller to fill an input requires no modifier at the source. A [direct write](LMX_semantics.en.md#context-write-permission) to the selected external place also requires `context` on the source and ordinary lexical write permission. A parameter or local filled with a value of its own keeps its own place.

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

```lmx
LikeSample:
    sample :double
    arg :type(sample)
    return: type(sample)
    identity:
        return: arg
```

The first algorithm uses the same `T` for three variables and its result. Another type parameter can be declared as `T2 :lmx`. The second algorithm uses the sample's declared type directly. The expressions in `[](n)T` and `@(n)T` determine constructor counts. See [branch selection](LMX_semantics.en.md#choose-type-branch) for choosing among several algorithms.

The DATA parent of a method declares its formal inputs. A declaration in reached CODE creates a local place. A visible declaration further up the lexical chain can provide access to an external place. These rules apply equally to fixed and computed types. The method below has two inputs. Signatures, reflection, `partial` and adapters preserve the dependency of the second input on the first.

```lmx
ComputedInput:
    T :lmx
    context: x :T
    return: T
    read:
        return: x + 1
```

Given `x :int 12` in the caller, `ComputedInput\read(type(x) 7)` returns 8. Omitting the second argument in `ComputedInput\read(type(x))` lets the method take 12 from the caller and return 13. If the method declared `required: x`, the second call would fail because a value supplied by context does not count as an explicit argument. See [context binding](LMX_semantics.en.md#context-binding) and the [full examples](examples/dynamic_binding/README.md).

<a id="1-eight-author-approved-forms"></a>
## 1. Eight author-approved forms

Each row is a separate example. `Model` names the existing full structural
requirement and, where used in an initializer, the existing Structure satisfying
that requirement. Repeated names in different rows are not consecutive
redeclarations in one program.

| ID | Exact source | Required interpretation |
| --- | --- | --- |
| T01 | `p :@Model` | A named, uninitialized reference with the complete Model requirement. |
| T02 | `left :@int` | A named, uninitialized reference to int. |
| T03 | `arr :[]Model` | A named Array place filled by the ordinary argument rules; admitted elements must satisfy Model. It has no own initializer. |
| T04 | `values :[]int` | A named dynamic int Array place without its own initializer. Ordinary filling supplies its value; explicit `[]` is required to supply an empty value when no other source is available. |
| T05 | `arr :[]Model [@Model @Model]` | One named array initialized with two references to the existing Model value. |
| T06 | `[]Model: [@Model @Model]` | One anonymous array with the same two element values; no variable is invented. |
| T07 | `values :[]int [1 2 3]` | One named int array initialized with three elements. |
| T08 | `[]int: [1 2 3]` | One anonymous int array initialized with three elements. |

The table rows are independent fragments. For example, the initialized named
and anonymous forms can be written in one program without redeclaring arr:

```lmx
p :@Model
left :@int
arr :[]Model [@Model @Model]
[]Model: [@Model @Model]
values :[]int [1 2 3]
[]int: [1 2 3]
```

There is no separate declaration tail meaning “allocate N elements”. An explicit size belongs to the complete head, as in `cells :[N]int`. When an Array value is constructed and all axis lengths are specified, including zero, it receives a fixed descriptor and storage for that shape; its size is immutable and it has no capacity. If any length is unspecified, constructing the value creates a dynamic instance with reserve/capacity proportional to the explicitly specified axes, without a prescribed numerical multiplier. `cells :[]int` is filled by ordinary argument/default rules. An explicit `[]` supplies a present empty dynamic Array; an unfilled required place is an error. Dynamic resizing is a separate `sys.resize(cells n)` operation, subject to the complete requirement. Neither declaration nor resize invents numeric-zero element values. [Sized prefixes](#sized-postfix) describe the constraints.

For a new name, `name := initializer` initializes the place with the head’s requirement. A known name follows its existing contract. The square group after the colon in an anonymous declaration supplies its initializer directly.

For a type admitting absence, such as a typed pointer, an omitted initializer may leave zero payload bytes; it does not manufacture null. An admitted literal `0` pointer initializer constructs null under that initializer contract. Constructing an actual Array value creates its instance descriptor in value. A supplied argument skips the default, and an unfilled required place does not manufacture an empty Array. Fixed storage may contain primitive element values that are not yet initialized. TYPE inspection neither executes a written initializer nor constructs an instance. DATA/CODE placement, const/immutable places and admission keep their ordinary rules. Distinct same-level variable and Structure declarations remain separate. When the considered set contains multiple matches, bare-name selection is ambiguous and explicit `(i)` is required; reexecuting one source declaration does not create another declaration. See [same-level repetition](LMX_semantics.en.md#same-level-repetition).

The square constructor admits each element against the complete left requirement
and retains its actual value, reference identity and supported storage profile.
The two explicit `@Model` occurrences preserve the same Structure identity;
they neither expand its fields nor construct two new Model objects. Initializer expressions execute once in their ordinary order;
ready source records are not executed as code. Admission of an existing Array
does not retag its actual elements or invent a new storage layout.

<a id="initializer-literals"></a>
### Numeric literals in a typed initializer

An unresolved numeric operand remains a typed spelling in the clean graph, including any suffix; it is not preconverted to a machine `double`. A free numeral keeps its full spelling as its name, so `7` and `0x7` remain distinct. The arena's `address → name` table associates completed value addresses with names, not parent storage slots. When a receiving place is known, its TYPE directly determines how the source spelling fills its value: `x :ldouble 0.1` is read at `ldouble` precision, without an intermediate `double` or second rounding. The suffixes in `0.1f` and `0.1L` remain present and select `float` or `ldouble` when obtaining a value. A ready numeric value keeps its actual TYPE and follows ordinary admission and explicit-conversion rules. Known built-in expressions still fold: standalone `2 + 2` is a value named `4`; in `x :int (2 + 2)` the initialized place `x` keeps its name. The same [folding rule](LMX_semantics.en.md#primitive-graph-values) applies to arguments, assignments and nested expressions.

In a typed Array initializer, the complete left requirement supplies the element type.

```lmx
a :[2][2]double [2 0; 0 4]
```

Each written numeric spelling is read directly into these receiving
elements under their declared double TYPE; no intermediate int Array is
constructed. A ready source value instead keeps its actual TYPE and follows
ordinary admission and explicit-conversion rules. This distinction between
source spelling and the declared receiving TYPE does not introduce a new
promotion rule.
[Value records](kernel-implementation.en.md#value-record) ·
[Typed square initializers](LMX_grammar.en.md#array-rank-and-values).

## 2. Composed types retain their order

The leftmost prefix is outermost. Pointer depth is limited by
available resources, and Array rank by [`size_t`](ARRAY_STORAGE.en.md#array-limits). Consecutive empty or sized Array prefixes describe
logical axes of one flat Array; they do not construct a tree of row objects. Constructing a permanent type uses its shared description; resolving a computed type creates a frame-local description. Neither action by itself allocates the arrays or pointees described.

| Requirement | Named declaration | Composition |
| --- | --- | --- |
| `@int` | `p :@int` | Reference to int. |
| `@@int` | `pp :@@int` | Reference to an int reference. |
| `@@@int` | `ppp :@@@int` | Reference depth three; deeper finite compositions follow the same rule. |
| `[]@int` | `pointers :[]@int` | Array of int references. |
| `@[]int` | `arrayPtr :@[]int` | Reference to an int array. |
| `[][]int` | `plane :[][]int` | Rank-two flat Array of int; one contiguous element store. |
| `[][][]int` | `arr :[][][]int` | Rank-three flat Array of int; all three axis sizes remain unspecified in this requirement. |
| `[][3]int` | `plane :[][3]int` | Rank-two flat int Array; unconstrained first extent and second extent 3. |
| `[2][5]int` | `plane :[2][5]int` | Rank-two flat int Array constrained to shape `[2,5]`. |
| `[2]Model` | `models :[2]Model` | Length-two Array with the complete Model element requirement. |
| `[]@[]int` | `links :[]@[]int` | Ordinary Array of references satisfying the int-array requirement; no extra container kind. |
| `[]@@int` | `chains :[]@@int` | Array of references of depth two. |
| `@[]@int` | `pointerArrayPtr :@[]@int` | Reference to an array of int references. |
| `[]@` | `refs :[]@` | Array of raw void-pointer values. |
| `lmx` | `ptr :lmx` | Typed pointer to any LMX Structure, here to the Array representing it; `@ptr` instead addresses the variable. |
| `[]lmx` | `links :[]lmx` | Array storing such pointers directly. |
| `@[]Model` | `modelsPtr :@[]Model` | Reference to an array with the complete Model element requirement. |

A prefix applies to the entire base type. `[]@Lib\Model` is an Array of references to `Lib\Model`, and `@[]Lib\Model` is a reference to an Array of that type. Qualified bases retain their path as written. A round group attached to a
prefix is never a description of the base: after `[]` it is the rank or the
array of axis sizes, after `@` the depth (section 6). An Array of `Model` is
written `[]Model` (the author's clarification of 2026-12-01). Different derived
requirements are not merged merely because their machine sizes match.

An address initializer is a value expression after the declaration name:

```lmx
value :int 7
p1 :@int @value
p2 :@@int @p1
p3 :@@@int @p2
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
anyVolume :[](3)
intVolume :[](3)int
```

Both declarations have no own initializer and receive their values through ordinary argument filling. Without an actual, an available permitted source or an initializer, required filling fails; neither declaration invents an empty Array. A materialized value has its instance descriptor without guessing unspecified axis lengths. The generic void requirement does not invent an element layout, machine size or zero values. It is not `[]@` and does not force reference storage on an admitted dense Array. Its TYPE description exists even when mentioned only behind a pointer. This rule changes neither compact `[](name)` declarations in NAME role nor the empty Array value `[]` in VALUE role.

## 3. Universal references are still ordinary value declarations

```lmx
@: model := @Model, resource := @Resource
```

Both declarations create void-pointer places. Explicit `@Model` and `@Resource`
supply pointers to the existing Structures without expanding their fields.
For another example, let `myModel` denote a Structure satisfying `Model`. In `ptr :@ @myModel`,
`ptr` is a void pointer to that Structure. In `ptr :@Model @myModel`, the place name and target
are the same, and the `@Model` head requires the target to satisfy `Model`. Omitting the value
as in `ptr :@Model` leaves a typed pointer place uninitialized. The same argument order applies in
`Model :@ p`: `Model` names the void-pointer place and `p` supplies its value. Preserve these roles when migrating declarations.

Trailing type constructors and the former type-after-name or type-before-name
tails require migration. In current source, indexed heads retain their ordinary
call meaning.

### An ordinary pointer to one written anonymous group

`held :@ (group)` declares an ordinary pointer to the anonymous Structure supplied by that one group. The empty form `held :@ ()` also has a real target; it is neither an absent Array nor a null pointer. This is the established declaration receiver contract. The anonymous group is itself an LMX Array/Structure. Bare links inside it keep their own expression boundaries, and so do computed lmx values, and the declaration consumes the initializer under its established contract. A sole initializer does not permit arbitrary removal of group boundaries.

For later pointer rebinding, an explicit stage is available:

```lmx
replacement :@ (copy(@Source))
destinationPointer := replacement
```

Here Source is an existing Structure and destinationPointer is a compatible writable ordinary pointer place. The declaration consumes its one group; the later assignment receives an ordinary pointer RHS. It does not reinterpret a naked link as a pointer or introduce `@(copy(...))` syntax. This is the group contract recorded in [S5 decision 1](../../design/pointer-forms/S5-SWITCH-CRITERION.md), with the empty-group leaf confirmed in [path review §12](../../design/path-step/REVIEW-DESIGN-PATH-STEP.md).

## 4. Acceptance across documentation and code

| Check | Required observation |
| --- | --- |
| Positive forms T01–T08 | Every exact source above is retained in the readable acceptance material and accepted through the ordinary declaration mechanism. |
| Head and name | A declaration operator introduces the place: `name :TYPE value` creates a directly named record; a primitive or computed `TYPE:` group declares its dense elements. An ordinary user Structure does not type unknown atoms or declare variables merely by containing them. |
| Anonymous square initialization | T06 and T08 yield one Array value and declare no invented name; named and anonymous initializers have the same element admission. |
| Array construction versus pointer absence | T03/T04 use ordinary filling; only a supplied or constructed Array value has an instance descriptor. Explicit `[]` supplies an empty value, while a missing required source fails. T01/T02 may retain absent pointer values without constructing pointees. |
| Model identity | Both positions of `[@Model @Model]` preserve the original reference identity without deep copy or reparenting. |
| Composition | Pointer/array prefix order, complete model requirements and arbitrary supported finite depth survive normalization, copy, serialization, interpreter and native lowering. |
| Value initializers | Genuine `model :@ @Model` and `resource :@ @Resource` remain valid universal-reference initializers. |
| Source carriers | Check standalone `.lmx`/`.lm3` files, Markdown LMX fences, JSON code fields and source-generating strings; generated mirrors agree with canonical inputs. |
| Declaration, call and write | `value :[N]T`, `T[N]: args` and `T[N] := value` select declaration, call and write before effects. |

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

`arr :[][][]int` declares a rank-three requirement on one flat int Array.
Without an initializer it is an empty dynamic Array with a real descriptor. Its three unknown extents
remain unknown unless they can be derived from the actual complete type and
length. To retain shape `[2,2,2]` in the type itself, use `[2][2][2]int`.
When the required dimensions are available, `arr[5]` and `arr[1][0][1]`
address the same place without manufacturing row or layer objects. Flat access
remains available when complete coordinates cannot be resolved.

Every Array object has its primary Lmx instance descriptor in value, with parent/length/storage. `lmx` is a typed pointer to any Structure, that is to the Array representing it. A bare link used as a value preserves its target Array as a group in the current expression; `@ptr` takes the address of a variable of this type; `(@ptr)@` restores its value.

Ordinary pointer RHS and numeric address candidates use existing pointer admission through the conversion table and satisfies; Array RHS through an Array pointer copies into target storage. Address 0 passes ordinary admission, with no special assignment branch.

Array value assignment copies into target storage and changes none of descriptor, parent or TypeRef. The [rule of lengths](ARRAY_STORAGE.en.md#array-lengths) and snapshot-before-writes apply.

The complete axis requirements select fixed storage with no capacity or dynamic storage with capacity. Only a dynamic instance may omit its optional reserve entry at capacity=length, when `sys.capacity` returns length; fixed capacity/reserve queries are inapplicable. No hidden shape prefix or Lmx field is introduced.

A View's system-parent access context remains separate from the primary instance descriptor, shared TYPE and optional dynamic reserve.

The type of a constructor result is determined only by its normalized complete left requirement. A permanent requirement uses a shared immutable description. A computed one is resolved anew in the current frame's local type descriptor; TypeRef addresses that description. Initializer dimensions, names and dynamic reserve do not specialize it. Admission checks compatibility; it does not itself copy or retag a source. Assignment into an existing Array separately copies admitted elements by the [rule of lengths](ARRAY_STORAGE.en.md#array-lengths). To retain an existing Array's identity and actual TYPE, pass a pointer to it. [Type identity and compatibility](ARRAY_STORAGE.en.md#array-profiles) retain directed admission.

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
the exact axis sizes. The result is stored in the resolved type description; runtime-computed descriptions belong to the current frame.
The group is never a description of the base.

The general spelling is `[](axes)` with an optional element base such as
Model: the axes are given by a number (axes without sizes) or by an array
(axes with sizes). Without that base the Array requirement is void. A more general type admits a
less general one at assignment, and the types do not change; the reverse is
not admitted.

```lmx
[](1)int: [1 2 3 4]
ptr_to_ptr :@(2)int
volume :[](1 + 2)int
ptr3 :@(1 + 2)int
```

The first line constructs an Array with rank 1 and length 4. The count 1 is
neither length nor capacity. The second declares an uninitialized place with
a pointer-depth-2 requirement and allocates no chain of pointed-to objects.
The last two show ordinary expressions, not a digits-only count syntax. An
An Array input without a written initializer follows ordinary argument filling. A rank count alone constrains dynamic storage without guessing extents or manufacturing missing argument values.

N is an ordinary integer expression. The common TYPE consumer obtains it
exactly once, when that complete requirement is consumed, using its original
context. P0 preserves the complete written head and count-expression region. A computed description is created afresh in the local descriptor of each executing frame; reusing that particular resolved value during the call does not repeat its expression. The value must be a positive finite integer supported
by available resources. Zero, negative, or noninteger counts are not admitted;
this addition defines no rank-zero or type-erasure meaning and no new exception
family. The usual type-requirement diagnostic and resource contracts apply.

The builder folds known primitive expressions in type constructors just as it does in every other part of the graph. The head `@(1 + 2)int` has a known count of 3. A constant whose primitive value is already available can take part in folding. A variable, a call or a user operator requires execution in a frame.

For a count that still needs evaluation, the builder retains the original structural type expression. `@(n)Model` keeps that complete head and the graph of `n`; there are no numbered name substitutions. The frame evaluates its own lexical bindings and creates a concrete description in its local type descriptor. This descriptor is an ordinary Structure subject to `satisfies`, and it is not automatically interned in the shared process-wide table. Axis sizes may be unspecified in `[]T`; pointer depth must be determined when used.

<a id="extent-vector-prefix"></a>
### Array of axis sizes

In `[](sizes)T`, the attached expression may yield a nonempty
one-dimensional Array of finite nonnegative integers. Each element gives one
exact axis size in outer-to-inner order. For example, given an element type `T`:

```lmx
sizes :[]int [2 2 3 3]
customTypeArray :[](sizes)T
```

The resolved requirement is `[2][2][3][3]T`. Constructing its Array value requires fixed storage for 36 T elements without capacity; an argument supplied instead is admitted under that same requirement. Mentioning the same TYPE alone does not create this instance. The sizes may be written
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
pointers :[](R)@(P)int
arrayPtr :@(P)[](R)int
```

The first has R Array axes with a depth-P pointer element requirement. The
second has P pointer levels to an Array with R axes. P and R are ordinary
positive integer expressions; each written occurrence is obtained once in
its consumption order. The first form requires an Array value; the second a pointer and no target allocation. Both are filled by common argument/default rules. Computed complete type descriptions, including the pointer target, are resolved in the current frame's local descriptor. The two requirements remain distinct.

The attached count region belongs to the prefix TYPE requirement. It is not an Array index, an initializer, a size tail, or the arguments of a subsequent call to a constructed type value. The common P0 and receiving-role machinery retain these boundaries; a separate parser or textual expansion into N source prefix nodes is not introduced.

In a completed declaration Frame, `@(name)` and `[](name)` use the ordinary NAME contract. In TYPE the attached group is always a count and never a description of the base. When an explicit base T is written, it follows the attached count: `@(N)T` or `[](N)T`.

An Array TYPE may end without an element type: `[](3)` is a complete void Array requirement with three unspecified axes, as described [above](#omitted-array-element-type).

In an Array prefix chain the last counted address prefix can also end the TYPE with an implicit address base. `[](2)@(3)` is the same requirement as `[][]@@@`: two unspecified axes with depth-three address elements. `[]@` and `[5]@` have depth-one address elements and one axis, unspecified and fixed at five respectively. These are complete TYPEs on their own.

With `NAME :TYPE` the same TYPEs declare places, for example `voidarray :[]@`, `voidarray :[5]@` and `arr :[](2)@(3)`. These places are filled by the ordinary argument/default rules. Constructing a `[5]@` value uses fixed storage for five pointer elements; unsized forms use dynamic storage. These boundaries are determined before N is evaluated.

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
N :int 3
[][N]int: [1 2 3    4 5 6]
[][N + 1]int: [1 2 3 4 5 6 7 8]
[2][5]int: [[1 2 3 4 5] [1 2 3 4 5]]
[2][5]Struct: [[a b c d e] [e d c b a]]
[2]Struct: [a b]
var :[2]Struct [a b]
var :[]Struct [a b]
```

Here Struct denotes an existing complete model and a through e denote values
admitted by that model. `[2]Struct` is the abstract requirement “Array of Struct
elements of length 2”; the complete form `[2]Struct: [a b]` initializes an
anonymous value under that requirement. `var :[2]Struct [a b]` instead declares
the named place var. `var :[]Struct [a b]` has the same initialized length but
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
[]int: row := [1 2 3], sizes := [2 3]
axis :int 1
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
| `[0]int` | One axis of length zero; an explicitly constructed value is a fixed empty Array without capacity. |
| `@(3)int` | Three pointer levels, with no axis added. |

The existing left-to-right composition order continues to apply across pointers:
`@[2]int` is a reference to a length-two int Array, whereas `[2]@int` is a
length-two Array of int references. The formal `p :@[2]int` describes a pointer place and its target TYPE; it does not construct the target Array. Filling the place follows the ordinary argument/default rules, including the error when a required value has no source. An explicit `nil` supplies an absent pointer without allocating a target. A value constructed for `refs :[2]@int` uses fixed Array storage for two pointer elements; that formal place follows the same filling rules. Neither declaration manufactures a chain of pointees.

### Admission, shape inference, and the indexing distinction

Constructing `[]T` gives one open axis and dynamic storage. Its TYPE requirement can admit a more specific compatible flat Array, including a matrix, but type admission alone is not an assignment or alias. With `p :@[]int @matrix` for a `[2][3]int` matrix, p retains the existing target identity and TypeRef and `length(p)` is 6. Assigning the matrix value into an existing Array instead copies elements by the [rule of lengths](ARRAY_STORAGE.en.md#array-lengths); its descriptor and type remain its own. A flat `[]int` of length 6 has no shape of its own, but its six elements fill a `[2][3]int` destination. [Directed Array admission](ARRAY_STORAGE.en.md#array-admission).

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

A TypeRef is a direct address. For permanent primitive, pointer and Array requirements the translator or interpreter prepares [descriptors shared across the process](LMX_semantics.en.md#process-type-context). The L3 threads use the same tables and conversion rules. Equal complete requirements for these families share one description. An ordinary Structure is its own type. Structural admission compares contents with `satisfies`. It does not allocate a separate canonical descriptor for each Structure.

`type(x)` returns the declared type of a variable. `type@(p)` follows the pointer chain to the final type, yielding `nil` if it encounters a null pointer.

```lmx
arr :[]int [1 2 3]
arrayType :lmx type(arr)
description :@ sys.descriptor(arrayType)
```

arrayType and description refer to the same canonical system Structure.
`sys.descriptor(type(obj))` therefore returns the description itself through
the more specific canonical system-TYPE contract. Since the description is
already a Structure, this contract takes precedence over the ordinary object
branch for that canonical object; no user field pattern or name grants that
status. Integer-code lookup and treating an arbitrary int as an address are
not compatibility aliases.

For an ordinary Array/Structure value, `sys.descriptor(obj)` still returns the
three live primary-field addresses; its zero-argument form still selects current
DATA. The TypeRef overload allocates no new box, instance shape record, or
per-query copy. A saved permanent TypeRef remains the same immutable type description;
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

Ordinary pointer RHS and numeric address candidates follow existing pointer admission; an Array RHS through a pointer-to-Array copies into its target storage. `@ptr` supplies the address of the variable; `(@ptr)@` recovers its value. Passing a named Structure explicitly whole uses `@Struct`. [Pointer assignment](LMX_semantics.en.md#pointer-assignment).

The Array's primary instance descriptor is in its value. A View's separately required access context is available through its **system parent**. Ordinary construction and deep merge build a derived access context; copy transfers prepared field addresses with shared original targets. Their respective contracts preserve required source/owner relationships, logical region, lifetime and rights. A same-named user field is not a hidden header accessor. Context does not refine an owner's canonical type from initializer rows. Persistent Views initially retain their source and reject invalidating backing/shape/length changes; temporary depth-selected cells cannot escape without retained context or materialization. [Storage and parent contract](ARRAY_STORAGE.en.md#parent-context).

This distinction preserves all prefix type forms and the TypeRef ABI above. New `[op ...]` grammar is documented in [the bracket contract](BRACKET_SUBPARSER.en.md); complete algebra, result, View and execution contracts are in [the tensor specification](TENSOR_EXPRESSIONS.md).

<a id="computed-type-templates"></a>
## 10. Retained computed types and occurrence selection

A computed TYPE retains its complete source spelling and structured expressions: `[n]@(m)T` contains `n` and `m`, with no numbered template-name rewrite. The graph builder folds closed built-in computations where possible. Other computations run in their frame and produce descriptions in its local type descriptor afresh on each activation.

`[]@char` keeps its unspecified axis and `[0]@char` its explicit zero. In `[n]@A\B` the requirement applies to the entire base `A\B`. Textually identical expressions in separate lexical scopes remain distinct computations.

Occurrence selection `S\(exp)name` retains head `(exp)name` and fields `exp` and `name`; a call uses `name(args)` in the second field. The full path is one Structure headed by `\`. Ready slots contain pointers; computed slots evaluate to pointers. The occurrence number itself remains a `size_t` value supplied to the ordinary occurrence operation.

Modifiers are recorded separately as arena address sets containing only true entries. Their combinations do not create new common types. Neither a permanent head-type field nor runtime modifier-name lookup is required. See [path grammar](LMX_grammar.en.md#paths) and [retained bracket forms](BRACKET_SUBPARSER.en.md#square-occurrence-graph).

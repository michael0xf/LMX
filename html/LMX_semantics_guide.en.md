# Lingvamyxa (LMX): semantics through examples

Lingvamyxa uses one notation for data and programs. Learning the language therefore begins with two questions: what structure does this source describe, and how does the operation receiving that structure use it?

This guide develops the answers in small steps. Read it alongside the [grammar](LMX_grammar.en.md) when a written form is unfamiliar, or follow a topic into the [semantics](LMX_semantics.en.md) for its complete contract.

## Contents

- [1. Source structures and execution](#source-and-execution)
- [2. Declarations, values and absence](#declarations-and-values)
- [3. Blocks and visibility](#blocks-and-visibility)
- [4. Links, pointers and Array types](#links-and-arrays)
- [5. Calls and their DATA](#calls-and-data)
- [6. Filling an argument sequence](#argument-sequences)
- [7. Retained DATA and local state](#data-and-local-state)
- [8. Dynamic binding](#dynamic-binding)
- [9. Passing a declaration and a body](#declaration-arguments)
- [10. Callable contracts and results](#callable-contracts)
- [11. Expressions and their effects](#expressions-and-effects)
- [12. Sharing and independent composition](#composition-examples)
- [13. Common methods and sequence views](#library-examples)
- [14. Inspecting headers and types](#reflection-examples)
- [15. Admission and execution modes](#admission-stages)
- [16. Editing a running program](#native-merge)
- [17. Messages, conversions and tables](#message-examples)
- [18. Lexical declarations and physical paths](#data-name-and-explicit-path)

<a id="source-and-execution"></a>
<a id="graph-records-and-execution"></a>
## 1. Source structures and execution

A **Structure** is an ordered collection of fields. A field can hold a primitive value or a reference to another Structure. Parent links describe lexical nesting; other references connect the resulting trees into a graph.

In a data context, this fragment describes a Structure with two integer fields:

~~~lmx
Point:
    int: x 2
    int: y 3
~~~

The order of x and y is part of the description. An explicit path such as `Point\x` selects a field of that graph.

An operation that consumes a written structure is called a **method**. Its contract says whether an argument is a value, a place to write, a name, a type description, data, or a body to execute. The same structural notation can serve all these roles. Merely storing a form does not perform its operation.

Two roles recur throughout the guide:

- **DATA** supplies declarations of inputs and a possible result.
- **CODE** is the selected executable body.

These are roles of ordinary Structures. They are not additional source languages or permanent classifications attached to every Structure.

<a id="data-receiver-execution"></a>
### Written forms and working values

The source graph preserves written methods, modifiers, operators, groups and their order. A stored `if`, `copy` or `merge` remains a stored form. The contents of square brackets are also represented in that graph.

Execution establishes the values and places used by a call. A **place** is the selected logical storage location for a value. The call's **namespace** is the set of available bindings, values, descriptions and places through which its expressions work. It is not an automatic copy of the program graph.

The distinction matters for an initializer:

~~~lmx
mark()
int: y makeValue()
~~~

In CODE, `mark()` comes first. Reading or preparing this source does not run `makeValue()` ahead of it. In DATA, a computed initializer is obtained when its receiving contract needs the value. An explicit actual argument supplying that place suppresses its initializer.

When declaration discovery needs fields contributed by `import`, `copy` or `merge`, it consumes their explicit sources through their ordinary contracts. A demanded source call can run once at that point. This is different from walking every nested DATA body and executing everything found there.

Terminal primitive declarations have a direct typed representation, explained below. Other source forms remain ordinary graph Structures even after their results have been obtained in a namespace. Explicitly writing to the graph changes the graph; changing a call's own local value changes that local place. [Representation and execution](LMX_semantics.en.md#pure-graph-and-execution)

<a id="declarations-and-values"></a>
<a id="receiver-arities"></a>
## 2. Declarations, values and absence

A declaration method introduces a place and its requirement. The following are independent examples:

~~~lmx
int: x
int: x 5

@: ptr
@: ptr 0
@: ptr @myModel
@Model: ptr @myModel
~~~

`int: x` declares an integer place without an initial value. `int: x 5` supplies the value 5. In the pointer declarations, `ptr` is the name of the place. The complete head before the colon supplies the requirement: bare `@` accepts a void pointer, while `@Model` requires a pointer admitted by Model.

An existing place is updated with `:=`:

~~~lmx
int: x 5
x := 8
~~~

Writing a second distinct `int: x` at that lexical level is a duplicate declaration. Executing the same source declaration again in a loop or a later call is ordinary repeated execution.

The declared name belongs among the method's arguments. `x: int: 5` has a different structure: in DATA it declares an ordinary Structure named x; in CODE it applies the resolved head x. It does not mean “declare integer x with value 5.”

### An absent value is not zero

For a source declaration `int: x`, the graph stores an absence type, `uninit:int`, with zero payload bytes. No hidden integer cell waits there to be filled. The executing call can establish its own local x, but an explicit source-graph write `S\x := 5` cannot write into a payload that does not exist.

With `int: x -1`, the initialized graph record has a value place, so an admitted `S\x := 0` is possible. The place retains its declared type. The same distinction applies to other types admitting absence, including pointers.

An Array declaration behaves differently: it creates an Array instance descriptor even without an initializer. There is no `uninit:Array`. An empty Array is also different from an absent pointer to an Array. [Declarations and absence](LMX_semantics.en.md#uninit-zero-payload)

<a id="blocks-and-visibility"></a>
<a id="blank-line-blocks"></a>
## 3. Blocks and visibility

A blank physical line outside protected literal or comment contents completes the current syntax block to the current document root. Its indentation does not change that effect.

~~~lmx
First:
    Child:
        int: value 1

Second:
    int: value 2
~~~

First and Second are siblings. After the blank line, indentation cannot resume the old Child body. Keep the lines of a continuing block consecutive.

A line containing a comment or level dots is not blank. Blank lines inside an admitted literal or raw comment remain part of that content. A blank line adds no field, empty group, instruction or return. It also cannot replace a missing `)` or `]`. Inside Mix it completes only the local document block and does not supply the enclosing `}`. End of file completes the last ordinary block.

<a id="shadowing-levels"></a>
### Names become visible in order

DATA variables, constants and Structure declarations become visible from their declaration onward in their lexical scope and below. A CODE local belongs to its reached execution scope. A later declaration is not visible to an earlier bare-name use.

A nested declaration creates its own place and shadows an outer name. Leaving that scope exposes the outer place again. Distinct same-level variable declarations are forbidden in both DATA and CODE. Ordinary same-named Structure definitions are different: they remain separate occurrences, selected explicitly, for example with `S\[1]func()`.

<a id="inline-declaration-control"></a>
Suppose the current activation has outer x = 5. A nested inline body declares `int: x` without an initializer, and the actual caller supplies no x. This creates an absent inner integer place. Entering an inline scope does not create a new caller, so the outer 5 is not copied into it automatically. A reached requirement for a value rejects the absence. After the inner scope ends, the outer x is still 5.

Direct paths from an accessible base can express forward references and cycles in the graph. This does not hoist future declarations into the current bare-name namespace. [Visibility](LMX_semantics.en.md#fields)

<a id="links-and-arrays"></a>
## 4. Links, pointers and Array types

### A link and a pointer have different roles

The type `lmx` is a link to the Array representing an LMX Structure. Its value is the target Structure's address. Assigning the link does not copy the target's parent, length or storage header.

~~~lmx
lmx: link @Model
~~~

This initializes a link to Model after admission. In an ordinary Expression or actual-argument sequence, a reached nonoperator lmx expands its elements at its current position. A computed lmx result follows the same rule. To transport the Structure whole, use `@link` or `@Model`.

`@link` has the same target address as the lmx link, but has an ordinary pointer TYPE and translation. It does not address the link variable's cell. By contrast, `@p` for an ordinary pointer variable p addresses p's own selected cell. To pass the target already stored in p, read p itself.

| Array type | Stored elements |
| --- | --- |
| `[]lmx` | lmx link values |
| `[]@` | Raw void-pointer addresses |
| `[]int` | Integers |

The directed admission of an lmx storage view to `[]@` does not make the types equal or make the reverse narrowing automatic.

### Assigning a pointer

An ordinary pointer on the right of `:=` supplies its stored address. A number supplies an address candidate. For `@int: p`, `p := 16384` checks address 16384 against the pointer requirement; it does not check the integer 16384 as a pointee value. Zero passes ordinary address admission. Bare `@` admits numeric addresses.

The right side is obtained once. If address admission fails, the operation is not retried as a write through the pointer. To write a scalar target, select its dereferenced place explicitly. An Array value assigned through a pointer-to-Array instead copies elements into the existing target storage under the Array assignment contract. [Pointer assignment](LMX_semantics.en.md#pointer-assignment)

### The whole requirement is in the head

These are independent declarations:

~~~lmx
@Model: p
@int: left
[]Model: arr
[]int: values
[]Model: arr [@Model @Model]
[]Model: [@Model @Model]
[]int: values [1 2 3]
[]int: [1 2 3]
~~~

The anonymous initialized forms create a value without inventing a variable name. Model in the two Model initializers is an existing value; its reference identity is retained. Compositions such as `[]@int`, `@[]int`, `[][]int` and `@@int` stay in the complete head. They distinguish an Array of pointers, a pointer to an Array, Array rank, and pointer depth.

<a id="sized-array-declarations"></a>
### Rank, extents and initial values

An **axis** is one logical dimension of an Array. Its **extent** is that dimension's size; **rank** is the number of axes.

| Requirement | Meaning |
| --- | --- |
| `[N]T` | One Array axis with extent N |
| `[](N)T` | N unspecified Array axes |
| `@(N)T` | N pointer levels |
| `[](3)` | Three unspecified Array axes with no element requirement |
| `[]([2 3])` | Extents 2 and 3 with no element requirement |

Rank and pointer-depth counts are positive. An extent is a nonnegative integer, so zero is valid. An omitted element requirement is void, not the reference-Array requirement `[]@`. The group after `[]` is a rank or extent vector even without a following base type.

For an untyped Array `[]`, the implied element size is `sizeof(unsigned char)`: one C byte. It can hold arbitrary flat data copied byte by byte. This specifies its storage unit without imposing the element requirement of `[]@` or `[]lmx`.

These forms provide the same ordered six-element payload:

~~~lmx
[][3]int: var [1 2 3    4 5 6]
[][]int: var [1 2 3;    4 5 6]
[][]int: var [[1 2 3]  [4 5 6]]
[][3]int: var [1 2 3
              4 5 6]
~~~

Their written requirements still differ. `[][3]int` retains width 3 and derives the other extent as 6 / 3. `[][]int` leaves both sizes unspecified. Explicit rows validate rectangular input and are flattened; they do not become hidden runtime shape information. An ordinary newline inside the bounded initializer is whitespace, not a row separator.

To retain shape [2, 3], write `[2][3]int`. It differs from `[3][2]int` even at the same total length. `[][]int` and `[](2)int` normalize to the same TYPE.

A flat `[][]int: [1 2 3 4 5 6]` is valid without choosing [2, 3] or [3, 2]. Flat operations remain available. An operation that needs undetermined dimensions diagnoses that missing information when reached. One missing extent is derivable only by exact division by the positive product of the specified extents.

Consequently:

- `[][3]int: [1 2 3 4 5]` is invalid.
- Contradictory rows or violated written extents are invalid; padding and truncation do not repair them.
- `[0][]int: []` and `[][0]int: []` are valid incomplete zero shapes; the remaining extent is not guessed.
- `[2][0]int: []` is fully specified.

Extents can be ordinary expressions:

~~~lmx
[][width + 1]int: values
[rows()][cols()]int: matrix
[][sizes[axis]]int: selected
[][length(row)]int: sameWidth
~~~

Each extent is obtained once in written order. Its contents have VALUE role inside the outer TYPE requirement. An inner index or call does not introduce another Array axis. An absent, negative or noninteger extent is an error.

### A descriptor always exists

Fully specified extents allocate fixed storage immediately, even when an extent is zero. Its size is immutable and it has no capacity. Missing extents select dynamic storage, with reserve proportional to the written axes; no numerical multiplier is prescribed. Primitive elements need not become initialized merely because storage was allocated.

A declaration can have an optional name:

~~~lmx
[2]Struct: [a b]
[2]Struct: var [a b]
[]Struct: var [a b]
[2]Struct: var
~~~

Here Struct supplies the element requirement, and a and b are existing admitted values. The final form allocates fixed storage for two elements without supplying their values.

The similar-looking `Struct[2]:= [a b]` is an assignment to the third element of an existing indexed value. Atomic `:=` does not declare an Array type. The consumer chooses TYPE or VALUE/PLACE role before evaluation; it does not try index execution to discover the role.

The complete normalized requirement has one shared immutable TYPE description. Names, initializer rows and reserve are not part of its identity. Passing an Array through a generic requirement preserves its full actual TYPE. Bounds checks cannot justify narrowing to a receiving size requirement that the actual TYPE does not establish.

An existing typed Array assignment validates exact shape and obtains the right-side snapshot before writing elements. It preserves the destination descriptor, parent, TypeRef, length and storage pointer. Resizing is a separate operation. [Arrays and backing](LMX_semantics.en.md#arrays)

<a id="calls-and-data"></a>
<a id="callable-description"></a>
<a id="native-structures"></a>
<a id="call-receivers"></a>
<a id="structural-call"></a>
## 5. Calls and their DATA

A callable is an ordinary Structure selected for execution. For a target C selected by an explicit reference, its actual parent supplies DATA: the input declarations and the description of its result. C itself supplies CODE.

This data fragment describes two inputs, an integer result, and the body that adds them:

~~~lmx
SumContext:
    int: lhs
    int: rhs
    return: int
    sum:
        return: lhs + rhs
~~~

In executable code, `SumContext\sum(2; 3)` supplies the two inputs and returns 5. The `return: int` in DATA describes a result; `return: lhs + rhs` in CODE produces it.

The main call forms are:

| Form | Body executed | Explicit actual material | DATA |
| --- | --- | --- | --- |
| `call(@C)` | C | None | `parent(C)` |
| `call(@A @C)` | C | Arguments supplied by A | `parent(C)` |
| `C()` | C | Empty sequence | `parent(C)` |
| `C(args)` | C | Written actual sequence | `parent(C)` |

A and C in this table name known Structures passed whole by address. An ordinary pointer variable already holding an address is passed by its stored value. The explicit method names are `args` and `code`:

~~~lmx
call(code := @C)
call(args := @A; code := @C)
~~~

The args parameter supplies arguments; it does not replace the target's DATA. Storing a reference to C in another container does not change C's parent. A copied method pointer still targets the same body and parent; deep composition can construct a corresponding copied body and parent.

A headed form in CODE applies its resolved head. In a data-description role, an ordinary user form declares a Structure. A system method retains its own contract in either placement: `int` declares a place, modifiers mark declarations, and `::` describes a signature. [DATA and CODE](LMX_semantics.en.md#data-code-roles)

<a id="method-pointer"></a>
### Calling through a pointer

~~~lmx
@: ptr @myFunc
ptr()
ptr := @otherFunc
~~~

The declaration retains the whole method pointer. The call executes the selected target. Assignment replaces it with another admitted target. A second same-level declaration of ptr would be a duplicate.

A bare myFunc is an lmx link and participates in common expression processing; `@myFunc` transports it whole. `@ptr` addresses the pointer variable's own place, not the method. Neither address-taking nor grouping an address extends its lifetime.

<a id="root-entry"></a>
### Where a program begins

Execution starts at the root, R0, as an ordinary L3 Thread. R0 is a procedural entry with no DATA and no user actual arguments. Its CODE can declare locals and make ordinary calls. A parent that has values to deliver can send an ordinary Message to that root.

An example call such as `Example\run()` is a later ordinary call made by executing root code or a reached message handler. It does not select another process entry.

A reference to a direct child gives a route to its root through `parent(child)`. Without such a reference, there is no universal source-level name for the R0 object. Queries whose omitted argument means “current DATA” do not manufacture DATA for R0.

<a id="removed-builtins"></a>
### Lexical access with node

The reserved operator `node` starts in the lexical space above the selected method and stays fixed for that activation, including inside control bodies. `node\x` follows that lexical source. It does not mean the current call namespace, every target's physical parent, or the destination collecting copied fields.

When a specific graph object is intended, use its explicit path, such as `D\x`. The word data is available as an ordinary user name; the role DATA does not introduce a special variable with that spelling.

<a id="argument-sequences"></a>
<a id="whole-arguments"></a>
## 6. Filling an argument sequence

A call has one selected target and one ordered sequence of actual occurrences. An **occurrence** is a particular written or supplied item at a particular position; two occurrences may refer to the same value.

The common expression mechanism reduces operators and expands reached nonoperator lmx links. It inserts a link's elements at that position and resumes from the first inserted element. A computed lmx result is processed the same way after its producer has run once.

| Written actuals | Supplied material |
| --- | --- |
| `f(a b)` | Two occurrences |
| `f((a b))` | One group |
| `f()` | No actuals |
| `f(())` | One empty group |
| `f(S)`, S is nonoperator lmx | S's expanded elements |
| `f(@S)` | One whole structural pointer |
| `f(makeLmx())` | Process the producer's obtained lmx result |

An anonymous group is not stripped just because it is the only argument. An ordinary Array and an ordinary pointer also remain single occurrences unless their receiving operation explicitly consumes their contents.

<a id="two-kinds-of-receivers"></a>
### The consumer decides what an argument means

| Role | What the operation needs |
| --- | --- |
| VALUE | The obtained value |
| PLACE | A selected storage location |
| NAME | A name, without reading the value currently bound to it |
| TYPE | A type requirement or description |
| DATA | A structural description interpreted under a data contract |
| Retained body or expression | Written form and its established source context, for execution when demanded |

These roles explain why describing a signature does not execute its initializers, while an ordinary `Producer()` actual does execute a call. `copy`, `merge` and `import` use their source-argument contracts wherever their forms are stored. A whole named source is passed as `@Source`.

An anonymous body used as a CODE statement executes in place. It does not become a new callable activation. In another receiving position, that position's contract controls how the same structural form is consumed.

<a id="declaration-selection"></a>
### Fill the places of the selected target

The call resolves its target before filling inputs. Same-named Structures need explicit occurrence selection, such as `S\[1]func()`. Argument types do not select a different declaration.

The target's DATA declarations determine the ordered input places. Ordinary Structure definitions are not variable input positions. The call creates or reuses the applicable DATA frame, processes its actual sequence, and admits each supplied value into its selected place.

A named actual at the current positional position advances the positional counter. A name selecting another position disables positional supply for the rest of that call:

~~~lmx
f(a := 1; b := 2)
f(a := 1; 2)
~~~

For inputs a then b, both follow positional order. `f(b := 2; 1)` is invalid: after selecting b out of order, the remaining actual must also be named.

Unknown names, repeated supply of one place and excess actuals are errors. An absent actual is not explicit zero. A failed admission does not retry another target or reinterpret the sequence differently. Only demanded occurrences execute, and an occurrence's effects are not repeated.

<a id="selection-examples"></a>
The same rules also cover less obvious cases:

- A supplied actual suppresses the selected place's initializer.
- An unused computed default does not run.
- A signature-constrained pointer maps its public argument names to the already selected target's positions.
- Reusing active DATA retains its places; filling arguments does not create a second frame for that same active owner.
- Reexecuting one declaration is not the same as writing two declarations of a variable at one lexical level.

<a id="data-and-local-state"></a>
<a id="retained-data-frame"></a>
## 7. Retained DATA and local state

A call has its own CODE locals, control state and result. Its DATA may already belong to an active execution context.

At any depth, a call reuses an applicable active DATA frame for the selected owner. Otherwise it creates DATA places through the ordinary call mechanism. Separate Threads and unrelated execution contexts do not share activation places merely because they refer to the same source Structure.

In this data fragment, both bodies use Shared as DATA:

~~~lmx
Shared:
    int: x 1
    return: int
    read:
        return: x
    update:
        read(8)
        return: x
~~~

During `Shared\update()`, the inner `read(8)` supplies 8 to the active DATA place x. The final `return: x` therefore returns 8. Returning from read does not restore the earlier input or copy it back to the source declaration.

The rule also applies to recursion. New actuals can update DATA seen by a suspended caller. If the caller needs an old value after a recursive call, it can save that value in one of its own CODE locals.

### Omitted actuals and Array fields

An omitted actual preserves the active place's current value or retained computed description. It does not reinstall the source default. Default, dynamic-fill and absence rules apply when a value or source has not yet been established; ordinary admission and requiredness still apply at each call.

For an existing Array DATA field, an actual copies elements into its retained storage after exact-shape validation and an RHS snapshot. Descriptor, parent, TypeRef, length and storage pointer stay the same. First construction of an Array field is separate. A pointer formal receives an admitted reference or alias instead.

An active outer lexical DATA owner can remain available through descendant branches. Inactive intermediate DATA is not initialized merely to reach it. A nearer own declaration shadows the farther owner.

A saved CODE reference does not keep an ended DATA activation alive. An independent later call establishes its own active places from the ordinary sources. CODE does not declare implicitly capturing nested functions; explicitly passed values, addresses and retained bodies follow their own lifetime and source-context contracts.

<a id="call-frame-20261115"></a>
### When a computed initializer is obtained

There is no eager pass running all initializers at entry. For `int: x next()` in DATA, the place retains the initializer description until its value is needed. The obtained result stays in that activation's place, and later reads use the current value.

Reexecuting that same source declaration can obtain and assign a new value under its contract. This is different from reading x again.

Similarly, `@: fptr getFuncPtr()` obtains its pointer when needed; an explicit `fptr("hello world")` then calls the selected target. Obtaining a reference alone does not call its referent.

### A local cell and a source record

Bare x and `@x` refer to the place selected by binding. That may be an own local, an active outer DATA place, or an admitted caller place. For a computed own input, `@x` first obtains its value and then addresses the local cell.

A source path inspects the written graph. For the computed source declaration `int: field getValue()`, the record is the Structure int, reached through `D\int`. `@D\int` addresses that written declaration, not the value of `getValue()`. A terminal initialized primitive instead has its direct typed value record.

Replacing a source field later does not automatically replace an already selected local value or description. Retained references can still share their referents; “own value” does not imply a deep copy. Own local writes have no copy-out to the source graph. Explicit graph writes use the graph's normal type, protection and payload rules.

<a id="binding-places"></a>
<a id="dynamic-binding"></a>
## 8. Dynamic binding

Ordinary receiving names use lexical lookup. A receiving declaration marked `dynamic` also permits lookup in a caller's namespace, ahead of a same-named lexical source.

~~~lmx
dynamic: int: x
dynamic: x
~~~

The first combines dynamic permission with an explicit int requirement. The second is a complete declaration whose type is computed under the admitted actual/source rules. In DATA either occupies an argument position. In CODE either is an own local declaration.

The second form is not an untyped pointer or merely a mark on a free name. Reflection, signature matching and partial application retain its actual position and the written type computation. There is no separate declaration spelling for “computed type but not dynamic”; this does not restrict computed values of explicitly typed variables or ordinary type expressions.

### Reading and writing are separate permissions

Receiving `dynamic` permits contextual lookup. The caller's source needs no modifier to supply a read or fill an own receiving place. A direct dynamic write into the selected caller place additionally requires `dynamic` on that source declaration and the ordinary rules for a lexical write.

An explicit path or an explicitly passed reference keeps its ordinary write rules. It does not need the extra permission for an implicit dynamic write.

<a id="binding-autofill"></a>
### An own input or local remains own

An own receiving place uses these sources in order:

1. An explicitly supplied actual.
2. Its own established value or initializer.
3. Caller filling, if the receiving declaration is dynamic and still has no source.
4. Its ordinary absent or unresolved state.

A computed initializer is already a source even before it has run. A same-named caller local does not replace an explicit actual or default. After a place has been filled, writes to that own place remain its own. Hidden binding cannot rescue a call rejected by ordinary requiredness or admission.

An omitted argument can still be provided by applicable binding. A current lexical DATA place needs no dynamic modifier; a source in another caller namespace requires receiving dynamic. A caller's initially absent local can acquire a value in its frame and pass that value, while its original source graph remains absent.

<a id="binding-caller-place"></a>
### An external declaration can select a caller place

A dynamic declaration in a farther lexical ancestor can be external to the current call's own DATA and CODE. Its reached use may select the immediate caller's actual place. An admitted write then changes that cell immediately, and `@x` addresses it.

Declaring `dynamic: x` inside the current CODE instead creates an own local. Whether the type was explicit does not decide ownership.

<a id="binding-fallback"></a>
<a id="binding-chain"></a>
### Looking through a caller chain

If an external dynamic name has no selected immediate caller place, lookup can continue through the available caller chain and then lexical sources. An applicable active outer DATA owner supplies its existing place. Only source fallback without such an active owner supplies an own working value. A retained reference does not deep-copy the object it refers to.

In A → B → C, B need not declare a name merely to forward it. C needs its own applicable receiving dynamic declaration. If B does not consume the name, C's fallback value does not become a write-back route to A. If B has an own copy, C may address that copy; if B already addresses A's place, C may reach the same place.

<a id="private-binding"></a>
<a id="private-examples"></a>
The default remains lexical receiving. Source lookup does not merge namespaces or modify the lexical graph. Failed write permission refuses that write; it does not silently choose another source or arrange a later copy-back. Type admission, initialization, const/immutable restrictions and lifetime still apply to the selected place.

For computed-type `dynamic: x`, the received value's TypeRef identifies its actual type. A statically known incompatible use is rejected. The interpreter checks reached uses against the actual type; native L3 checks outstanding requirements before the operation. Native L2 uses the actual type information needed by its operation without requiring a check at every use.

<a id="dynamic-fallback"></a>
For a concrete example, suppose the lexical graph source x contains 10 and an external receiving declaration is dynamic. An available caller place containing 25 supplies the dynamic read, while `node\x` still reads 10 from the source graph. A later independent caller containing 40 supplies 40. Without that dynamic source, an applicable active lexical DATA owner supplies its current place; only the fallback without such an owner obtains its own working value from 10.

<a id="declaration-arguments"></a>
## 9. Passing a declaration and a body

A declaration can be supplied as data for another operation to execute. Passing it does not execute either the declaration or its initializer.

Suppose g receives two inputs, a and b. In `g(int: b producer())`, the entire declaration goes to the first positional input, a. The internal name b belongs to that declaration; it does not select g's input b. To select that input, use the outer argument name: `g(b := int: item producer())`. The supplied declaration still introduces item when executed.

This gives two independent names:

| Name | Purpose |
| --- | --- |
| Outer argument name, such as b | Selects the receiving input |
| Name inside the declaration, such as item | Names the place that the declaration introduces |

If the selected input cannot admit a declaration Structure, admission fails. It does not retry another input or substitute the initializer's result. An ordinary `Producer()` actual remains an ordinary call; the declaration's DATA role follows the resolved receiving contract.

### Building an iterator from ordinary Structures

Here cycles receives an iteration step and a body. The step obtains the next number; the body doubles it and accumulates a total.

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

The call to `cycles\iterate` supplies two structural arguments. The declaration `int: item numbers\next()` becomes iteration; the following indented body becomes body. Sending those arguments does not call next.

Each reached `iteration()` executes the same supplied declaration again. It calls next once and establishes or updates the item place in the receiving execution. Reexecuting one source declaration is allowed; it is not a second declaration with the same name.

The associated body uses that item and the existing total place of its supplied context, `numbers\demo`. It updates the original live total. This does not add a field to source CODE, change the declaration's physical parent, or replace its written initializer with the latest value.

The call `numbers\demo()` proceeds as follows:

| Step | Iteration result | Body effect | Total |
| --- | --- | --- | ---: |
| 1 | Position and item become 1 | Item becomes 2 | 2 |
| 2 | Position and item become 2 | Item becomes 4 | 6 |
| 3 | Position and item become 3 | Item becomes 6 | 12 |
| 4 | next throws Stop before incrementing | The handler breaks the loop; body is skipped | 12 |

There are four calls to next and three calls to body. The result is 12, and the graph field position remains 3.

The same two arguments can be named explicitly within the active demo context:

~~~lmx
cycles\iterate(
    iteration := int(item numbers\next());
    body := (item *= 2; total += item))
~~~

The outer names select iteration and body. The internal item name has no part in that selection. A present empty body `()` still supplies one Structure.

The connection to the supplied source context belongs to this declaration/body contract. It does not create a general closure object or extend a finished activation's lifetime. Independent receiving executions have independent contexts, and genuinely nested declarations still shadow normally. [Declaration and body contracts](LMX_semantics.en.md#declaration-arguments)

<a id="callable-contracts"></a>
<a id="fn-signature"></a>
## 10. Callable contracts and results

A **signature** describes ordered inputs and a result. It is useful when callers should depend on an interface while implementations choose their own parameter names.

The ordinary expression `Name :: DATA` declares a constant signature name from one complete DATA description. Its left operand is a declaration name, not a value lookup. The template's fields are inspected without running their initializers. The declaration creates neither an executable body nor a native entry.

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

The typed head `@SumSignature` checks the selected sum implementation against two int input positions and an int result. It does not search for a different target. The method's DATA remains SumContext.

### Public names map to positions

These calls both return 5:

~~~lmx
sumPtr(b := 3; a := 2)
SumContext\sum(rhs := 3; lhs := 2)
~~~

The first call uses signature names: b selects the second position, which is rhs in the implementation; a selects the first position, lhs. Each right-hand side is evaluated once in written order. The mapping does not rename candidate fields or expose lhs and rhs as extra public aliases.

Input order remains significant. An interface with int then `[]char` cannot be matched by a candidate with `[]char` then int merely because their names agree. Optional inputs still occupy positions. So does a computed-type `dynamic: x` in actual DATA; it keeps its source declaration and computed-type policy.

Signature matching compares the ordered input requirements and result. Hidden native arguments, external bindings and CODE locals do not become formal inputs. The selected implementation keeps its own defaults, required checks, declared failures and binding rules. Values written as defaults in a signature template are neither compared as default values nor copied into the implementation.

### A signature and a structural model ask different questions

A structural model checks the named fields and subtrees it actually describes. Extra fields in a candidate are allowed; missing required fields are not.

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

@PrioritySignature: priorityCall @PriorityProvider\lookup
~~~

PrioritySignature accepts lookup by its one character-Array input and integer result. A call `priorityCall(name := "+")` maps the public name to query. A structural requirement for the field name does not accept query in its place. Adding a method and a subtree to the structural model would require those too.

The same principle applies when a caller uses only part of a callable's interface. Both a candidate with input x and one with x plus a defaulted y can admit `f(1)` if the reached requirements are satisfied. A call supplying y needs a candidate that actually admits it.

### Compact arrow signatures

The arrow method expresses inputs followed by a result:

~~~lmx
f :: (int -> (int int))
fFlat :: int -> (int int)
f3 :: int -> (int int int)
fNested :: int -> (int -> int)
f0 :: (return: int)
~~~

| Signature | Inputs | Result |
| --- | --- | --- |
| f and fFlat | Two ints | int |
| f3 | Three ints | int |
| fNested | One int | A callable from int to int |
| f0 | None | int |

The arrow has one right operand. Its explicit right group supplies a TYPE list; a nested signature remains one TYPE rather than being recursively flattened. An empty right group does not describe a nullary function, because it supplies no result.

The precedence of `::` is weaker than the arrow's, which permits fFlat's spelling. `int -> int int` does not become a two-input signature by adjacency. The method's explicit tokens projection can instead receive the complete sequence `(A B R)`; `(R)` describes a nullary result through that profile.

For the DATA-template form, `Name :: A B` does not combine A and B into one description. Write `Name :: (A B)` to supply them as one complete Structure. Inspecting that Structure does not execute its forms. A computed initializer such as `int: x f()` contributes its input requirement without calling f.

<a id="return-in-data"></a>
### Describing and returning a result

A DATA field named return describes the result. A nested result can describe several fields:

~~~lmx
PairData:
    int: count
    return:
        int: x
        int: y

PairSignature :: PairData
~~~

This description is not a mutable result cell shared by recursive calls. In CODE, `return: value` sends a result to the caller; bare `return` is a return without a supplied value. Reaching the end of a body does not manufacture a return operation. A signature without a result description describes a procedure.

The ordinary function-call contract also applies to named handlers in catch. One catch can contain shared DATA and several handler bodies. Failure delivery selects a handler and resumes after the entire catch. An explicit ordinary call to a handler returns to its own call site. [Signatures](LMX_semantics.en.md#fn-signature) · [Results](LMX_semantics.en.md#return-in-data) · [Handlers](LMX_semantics.en.md#catch-common-model)

<a id="expressions-and-effects"></a>
<a id="expression-priority"></a>
## 11. Expressions and their effects

An expression first groups occurrences according to operator forms and priorities. Methods then consume those occurrences in their required roles. Grouping determines dependencies; it does not execute every nested expression in advance.

For a method that supports both bilateral and unilateral forms, the bilateral template is considered first. A bilateral operation consumes left, optional depth and right operands; prefix and suffix forms consume their corresponding sides. The right operand is one argument, even when that argument is a group or an Array.

### Priority and dependency work together

Ordinary arithmetic follows the documented C-like priorities. Assignment has low priority and associates to the right. Exponentiation binds more tightly than multiplication and prefix negation and also associates to the right:

| Expression | Result or interpretation |
| --- | --- |
| `2 ** 3 ** 2` | `2 ** (3 ** 2)` = 512 |
| `2 * 3 ** 2` | 18 |
| `2 ** 3 * 4` | 32 |
| `-2 ** 2` | −4 |
| `2 ** -2` | The numeric method decides the admissible result type |

The exponentiation priority is 131, above multiplication's 110 and the prefix threshold 130. Its right side admits equal-priority exponentiation, producing right association. Depth forms preserve this grouping; `**=` remains an assignment-priority operation.

An assignment used as an operand supplies the value of that assignment occurrence. A surrounding operator waits for that value:

| Expression | Effect on v | Value supplied to f |
| --- | --- | --- |
| `f(1 + v := 2 + 3)` | v becomes 5 | 6 |
| `f(10 * v := 2 + 3)` | v becomes 5 | 50 |
| `f(1 + (v := 2) + 3)` | v becomes 2 | 6 |
| `f(1 + v := read_once() + 3)`, when read_once returns 4 | v becomes 7 | 8 |

In the last row, read_once runs once for that occurrence. The result is not obtained by rereading v after unrelated effects. `v := v + 1` still reads the old v on its right side.

The v selected by a named assignment in this receiving argument context is that method's input place. It is not automatically a same-named caller local or a source graph field. In `f(v := 2 + 3; 6)` the outer argument sequence also matters: the named supply is followed by another actual. Arithmetic adjacency alone does not create such argument boundaries or type declarations.

### Effects happen only when reached

Short-circuit methods preserve their control flow. `0 && expression` and `1 || expression` skip the unnecessary expression, including assignments inside it. There is no preliminary pass that runs all brackets.

Consider a loop condition `(c := getchar()) != EOF` with input A, B, EOF. The condition is evaluated three times; the body runs twice, and c ends as EOF. Each iteration obtains a fresh value. Moving the comparison inside the assignment changes the expression: `c := getchar() != EOF` assigns the comparison result and must also meet the receiving call's named-argument contract.

The linear grouping method deliberately changes grouping: `linear(2 + 3 * 4)` gives 20 instead of the ordinary 14. Its argument boundaries, operand roles and short-circuit obligations still apply.

<a id="operand-templates"></a>
<a id="operand-values"></a>
<a id="operand-raw"></a>
### The method decides what an operand means

The same source occurrence can be consumed as a VALUE, PLACE, NAME, TYPE, DATA Structure or retained form. A VALUE is obtained when required; a PLACE identifies where an operation may write; a NAME or TYPE is not an ordinary value lookup.

This is why declaration, assignment and signature methods do not need competing parsers. They use the same grouped expression and apply their respective roles. Square syntax has its own enclosing boundary and uses the same common expression parser for its contents.

<a id="operand-references"></a>
Only a reached nonoperator lmx expands into the current actual sequence. If a producer returns such a value, it runs once and the inserted sequence is processed from its first occurrence. An ordinary Array, pointer or anonymous group is not recursively flattened.

### Depth describes how an operation reaches array axes

Write an explicit depth as `.(d)` before the operation, for example `a .(2)[*] b`. Depth is transported as a signed integer with a separate absent state. A custom method can interpret it according to its own contract. Standard Array operations use nonnegative depths bounded by rank: zero reaches the maximum applicable depth, while a positive number selects that many outer axes. An omitted depth uses the operation's default.

Elementwise assignment `:=` and slice broadcast `.:` have distinct contracts. Changing depth does not turn one into the other. [Depth and arrays](LMX_semantics.en.md#arrays)

<a id="operand-name-priority"></a>
### Operator names and single evaluation

Operators are ordinary named methods with declared occurrence forms. `a + b` selects the exact method `+`. The suffix expression `items[next()]++` selects `var++`: it determines the selected place once, updates it and returns its old value. Prefix `++var` returns the new value.

The exact identifier `` `++counter` `` is a different whole name; it is not automatically split into an increment of counter. The ordinary address method keeps the unquoted name `@`.

`sys\name` consumes a NAME occurrence. `sys\priority` reads the applicable ready priority description; it does not execute a method merely to discover its priority. [Expression contracts](LMX_semantics.en.md#expression-structural-grouping)

<a id="composition-examples"></a>
<a id="field-streams"></a>
## 12. Sharing and independent composition

Structures store fields through slots holding addresses. Copying a slot and copying the record it points to therefore produce different kinds of sharing.

### Copy: new slots, shared records

`copy` takes one whole source. It copies the held addresses into distinct receiving slots, retaining the target records and their parents:

~~~lmx
Source:
    int: x 5
    int: y 8

Destination:
    copy(@Source)

[]@: sourceSlots @Source
[]@: destinationSlots @Destination
~~~

Initially, corresponding slots address the same records. Assigning `destinationSlots[0] := sourceSlots[1]` changes destination slot 0 to point at Source's y record. The slot's name remains x, and source slot 0 is unchanged. A later `Destination\x := 9` writes through the new selection, so Source's y also reads 9.

These are the receiving slots obtained when copy is consumed. The written source operation `copy(@Source)` remains in the source graph; consuming it does not automatically replace that form with its result.

<a id="stream-grouping"></a>
`@Source` supplies one whole source. A group preserves its own boundary, and an ordinary pointer Array does not implicitly narrow to lmx. Only a reached nonoperator lmx expands its fields into the surrounding sequence.

<a id="import-selection"></a>
Import selects original root constant declarations and retains their targets and parents. Distinct variable declarations with the same name at one level remain an error, including when supplied by an imported sequence. Same-named ordinary Structures use explicit occurrence selection.

<a id="copy-relations"></a>
A copied method reference still selects the original method and its actual DATA owner. A different receiving container does not reparent it. An explicit `sys\changeParent` changes the one target seen by all its aliases; it does not make an independent copy.

<a id="factory-result"></a>
### Merge: an independent composed graph

Merge accepts at least two sources and uses one source-to-clone map for the used graph, internal references and required lexical owners. It preserves sharing and cycles within the copy. Model slots retain their order, and later compatible sources replace admitted values without changing the original graph.

~~~lmx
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
~~~

`Demo\run()` returns 30. The two merges have separate maps: first reads its own 10 and second its own 20. Updating the original payload to 99 changes neither result. A shallow copy would retain the original records.

A qualified `independent: immutable` branch can retain its original physical reference after the required preflight. Reusable native implementations remain machine references, while mutable callable occurrences and their required owners are copied.

Neither operation captures a stack frame, extends a stored stack address's lifetime or compiles code. A group collecting the output has its own outer slots but introduces no additional deep copy or lexical owner. A returned lmx follows normal caller-side expansion; a whole pointer follows its pointer contract. [Graph composition](LMX_semantics.en.md#merge-graph-copy)

<a id="library-examples"></a>
<a id="general-receiver-guide"></a>
## 13. Common methods and sequence views

The common methods are available through the kernel's ordinary constant namespace. Word names use lowerCamelCase; symbolic names retain their exact identifiers. They follow the same argument, DATA and failure rules as other callables.

A Structure already supports a reference sequence through `length(S)` and `S[i]`. It can serve as a captured prefix or a List without an extra items wrapper. Dense primitive Arrays retain their own storage layout.

### Read each result through its declared contract

Maybe, Result and Array are distinct families even when their representations use Structures. Capturing one whole value does not flatten a nested Array or erase a reference result.

`apply` returns a typed value-record reference, which the caller reads according to the actual type. Callable factories such as partial, curry, flip and composition return references to ordinary callable Structures. Their generated DATA retains the precise result requirement R.

The trampoline method also returns a typed value-record reference. For an integer result, these forms make the same read:

~~~lmx
@: result trampoline(first)
int: answer \result
~~~

~~~lmx
int: answer \trampoline(first)
~~~

The call binds more tightly than prefix dereference. The leading backslash reads the returned record; it does not qualify a root namespace or call the final value again.

Declared failures need a covering catch or forwarding through the caller's throws. A shared list such as `throws: copy(@Steps\throws)` reuses declarations without installing a handler. The generic callable boundary uses its specified FxCallFailure contract. [Callable methods](LMX_semantics.en.md#functional-receivers) · [Shared failure lists](LMX_semantics.en.md#shared-throws)

<a id="unified-20261122"></a>
### Selection, concatenation and search

~~~lmx
[]int: values [1 2 3]
@: selected compress(source := values; mask := values > 1)
@: joined concat(parts := (values; values))
@: found index(items := values; accepts := Positive\run)
~~~

Here Positive\run is a predicate provided by the caller. Search returns Maybe rather than a sentinel index. Selection preserves the dense int storage profile.

`[]: pending` creates a dynamic Array descriptor with the untyped element contract and implied element size `sizeof(unsigned char)`. It is not an absent Array. `[]int: []` creates an empty typed int Array. An absent name uses `uninit:@[]char`; a ready name points to an existing character Array.

For a graph field's address, use `@node\x`. The compact form `@(node\x)` is a declaration form with its own receiving contract.

### Patterns are composed values

~~~lmx
wholeMatch(utf8Text("AB-09"); ((within("A"; "Z") times 2) then "-" then (asciiDigit times 2)))
~~~

Ordinary operands build this Pattern: two letters, a hyphen and two digits. The UTF-8 view selects scalar positions, and wholeMatch requires the entire input to match. Building the Pattern and applying it are separate operations; the string is literal text.

The [full method chapter](LMX_semantics.en.md#functional-receivers) describes the remaining sequence, Pattern and callable operations. The [functional examples](../docs/spec/patterns/09_functional_computation/README.md) show them in larger programs.

<a id="reflection-examples"></a>
<a id="header-receivers"></a>
## 14. Inspecting headers and types

An Array or Structure has a primary header containing parent, length and storage. Ordinary methods read those fields; separate tables provide native implementations and optional dynamic capacity.

| Method | Result |
| --- | --- |
| `parent(S)` | Actual parent link |
| `length(S)` | Current element count |
| `sys\storage(S)` | Storage address |
| `sys\native(S)` | Registered native descriptor, or 0 |
| `sys\capacity(S)` | Dynamic capacity; length if no reserve entry is needed |

All five no-argument forms select the current call's DATA, including inside control bodies. CODE requires an explicit argument. A fixed Array has no capacity, so that query does not apply. Reading metadata neither invokes nor compiles code.

The path `D\length` selects a user field, while `length()` reads the DATA header. The method `sys\changeParent(Struct, Parent)` changes only the actual parent. The method `moveField` moves a Structure in the lexical tree and preserves its existing name, so the move needs no new name-table entry.

A system method obtains a name from a known address. The reverse direction requires a search: names may repeat, and the graph catalogue prepared during compilation records their occurrences in the database. The store `struct[5] := @newField` only changes the selected element; use `sys\changeParent` for a parent-only change or `moveField` for the complete move. [Names and field moves](LMX_semantics.en.md#field-name-keys).

### Type identity survives dynamic storage changes

An Array's TypeRef describes its complete declared requirement. Two `[]int` values with different current lengths have the same TYPE; `[][]int` and `[](2)int` agree, while `[2][3]int` and `[3][2]int` differ.

`sys\resize` changes dynamic length under the written axis constraints, and `sys\reserve` changes reserve. Storage may move, but descriptor identity and TypeRef remain. Fully specified extents, including zero, give fixed storage with immutable size.

Typed Array assignment instead validates shape and copies a snapshot of the right-side elements into existing storage. It preserves the destination's descriptor, parent, TypeRef, length and storage pointer. Passing through a generic requirement does not retag the target.

Indexing uses TYPE plus current length to obtain any required dimensions. If they cannot be derived uniquely, the reached coordinate operation fails. Negative scalar indices are invalid; negative slice bounds instead count from the end. Backward address offsets use pointers. L3 and interpreted L2 check the final linear element of an adjacent coordinate chain. Native L2 adds no automatic check.

An L3 element reference retains the Array descriptor and index across a storage move. A raw L2 address is not repaired. [Array storage](LMX_semantics.en.md#array-capacity)

<a id="get-descriptor"></a>
### Addressing header fields

For an ordinary value S, `sys\descriptor(S)` returns a Structure containing the three actual header-field addresses: `Lmx **`, `size_t *` and `void **`. Omitting S selects current DATA. The result exposes those primary fields, not type metadata, native entries or reserve information.

With d holding this result, `\(d\length) := n` writes S's length. By contrast, `d\length := p` changes the pointer stored in d. A direct length write allocates no storage and must preserve the fixed-size or dynamic-capacity invariants. Use resize when a consistent storage resize is needed.

Typed paths and dereferences also permit pointer writes; they are not restricted to bare Structure names. Pointer depth and Array rank can be any admitted finite values, while address lifetimes retain their usual constraints.

<a id="get-type-descriptor"></a>
### Reading a TYPE description

`typeof` and `sys\typeof` return **TypeRef**, a reference to a canonical immutable TYPE Structure. When descriptor receives that canonical Structure, it returns the same TYPE description. This more specific contract takes precedence over ordinary header-field handling.

~~~lmx
@: savedType sys\typeof(obj)
@: valueFields sys\descriptor(obj)
@: typeInfo sys\descriptor(savedType)
@: currentTypeInfo sys\descriptor(sys\typeof(obj))
@: primitiveTypeInfo sys\descriptor(int)
~~~

For an ordinary Array or Structure obj, valueFields gives header-field addresses; typeInfo and currentTypeInfo refer to the canonical TYPE description. It exposes the normalized storage requirement, rank, written axis constraints and compatibility relationships.

Unknown axes remain unknown. Inspecting `@[]int` describes its target TYPE without creating an Array instance or executing an initializer. A user Structure that resembles a TYPE descriptor does not acquire this system contract merely through its fields or name.

Saved TypeRefs stay immutable. Resize and reserve preserve an Array's TYPE; rebinding a pointer or replacing a graph value changes what a fresh query selects without modifying the old description. System TYPE Structures themselves have a finite bootstrapped meta-description, which can use ordinary graph cycles.

<a id="system-indexof"></a>
### Finding an immediate occurrence

`sys\indexof(field parent)` returns the physical index of a unique immediate occurrence of the selected reference. A missing or repeated occurrence fails.

`sys\indexof(field index parent)` selects the zero-based occurrence number first. If a reference appears at physical positions 2 and 5, occurrence 1 returns 5. Both forms require parent explicitly.

The lookup compares reference identity, not equal names or values, and does not follow nested links. Structure and `Array<@>` use the same immediate-element mechanism. [Header and reflection contracts](LMX_semantics.en.md#system-indexof)

<a id="admission-stages"></a>
<a id="callable-admission"></a>
## 15. Admission and execution modes

**Admission** checks whether a selected value can meet a receiving requirement. Its direction matters: a flat formal `[]int` admits a `[2][3]int` matrix, whose length is 6. A generic requirement does not, by itself, guarantee the dimensions needed by the reverse conversion.

The standard method for this check is satisfies. Interface analysis and checks involving actual values occur at different points:

| Point | What is checked or executed |
| --- | --- |
| Semantic preparation and translation with a known candidate | Applicable interfaces, without executing the candidate body, initializers or test |
| Explicit build/test phase | Reached checkers and their candidate calls, interpreted on the graph being accepted |
| Reached interpreted call | The admission needed at that receiving site |
| Prepared native call | Established matches within their scope, plus outstanding checks required for actual values |
| Explicit satisfies call | The written check in either execution mode |
| First required check returns 0 | Admission stops; remaining checks do not run |

For computed-type dynamic values, the interpreter at both levels and native L3 use the checked system-method wrapper with satisfies and declared failures. Native L2 uses the core method and the actual type tag. Required actual-value conversion checks keep their contracts.

A separate table can reuse completed directed TYPE-pair results for stable full requirements in the applicable type and conversion context. It does not preserve concrete field maps or replace range, lifetime, access and value-dependent checks. A recursive pair still being checked is not a completed success.

Known interface facts neither waive required receiving checks nor make every store rerun all tests. `sys\check`, `sys\checkL3` and `sys\translate` execute no application code or tests. Compilation's explicit test phase is described next. [Admission](LMX_semantics.en.md#admission)

<a id="native-merge"></a>
## 16. Editing a running program

A running program has a source graph, activation values and machine implementations. Each has its own lifetime. An explicit graph write is immediately visible to direct graph reads and subsequent interpretation, while an active call keeps its established local values and bindings.

<a id="binding-executors"></a>
### One call contract across execution modes

Native and interpreted callers can call either native or interpreted bodies. The same value and place rules apply in all four combinations. Own-place filling becomes a value parameter; a transparent caller place is passed by address; fallback supplies its own working place. Native locals need no arena header.

Entering a call requires no automatic copy of CODE or its environment. Distinct CODE activations can reuse applicable active DATA. A transparent link does not extend its target's lifetime or rebind to a new caller's same-named place at yield.

<a id="flush-receiver-contract"></a>
<a id="direct-access-cache"></a>
Local changes stay local unless an explicit operation writes to the graph. Returning from a call publishes no locals and performs no automatic copy-back.

### Explicit compilation prepares native code

`sys\compile(S)` proceeds through these stages:

1. Build and check the clean graph.
2. Translate it to L1/C.
3. Interpret the required build/test operations on the graph being accepted.
4. After successful tests, compile and link machine code, register the result and return diagnostics.

The test phase can call candidate code. It neither launches S's application entry nor recursively discovers every test in nested DATA. If a test has effects and then fails, those effects remain; machine compilation is left undone. Isolation requires an explicit copy where the program needs one.

Native descriptors are stored in a table keyed by Structure address. Graph writes do not clear them or trigger compilation. Copy and merge can retain reusable machine references, but compilation or restoration establishes the call-table binding. Sharing a machine implementation does not replace a callable occurrence's lexical links.

When A directly calls B in C, updating that call requires compiling the unit containing the relevant caller and callee code. Recompiling B alone does not guarantee that A's existing direct call changes.

### The next turn provides an update boundary

After successful explicit compilation, `sys\endturn()` guarantees the update at the next entry. It exits through registered finally blocks; catch does not intercept it, and control does not return to its call site.

Endturn itself compiles nothing, publishes no locals and does not terminate a Thread or Message. Before the boundary, the activation point of an updated machine implementation is unspecified. Direct reads and interpretation still observe explicit graph writes under normal alias and ordering rules.

### Saving the running system

`sys\toLmx(Thread)` serializes the selected Thread and the serializable contents of its arena tables, including native/call tables. Same-platform restoration can reuse ready binaries through module and entry identifiers without retranslating them.

This does not attach those tables to an arbitrary Structure. R0 is one particular Thread rather than the only persistent root. [Compilation and turns](LMX_semantics.en.md#explicit-compilation) · [Serialization](LMX_semantics.en.md#source-codec)

<a id="message-examples"></a>
<a id="message-conversion-context"></a>
## 17. Messages, conversions and tables

A Message supplies the context in which its operations run, including available conversions. Delivering data from another Message does not import that sender's conversion rules.

Suppose Message A interprets a through an integer conversion and Message B through a string conversion. The same receiving method can therefore obtain different admitted meanings in those contexts. These descriptions are conceptual, not extra LMX syntax.

Similarly, a primitive Foot-to-Meter conversion does not establish satisfies for arbitrary Structures. A call accepting an int as double and returning double into int needs two directed conversion routes in its active context.

<a id="post-transport"></a>
### Separate execution from delivery

Three getPixel requests execute three times. If each result has three answer destinations, they produce three original replies and nine deliveries. Correlation uses the source Message, rather than a delivery branch or an invented numeric identifier.

Prepare answer before sending ask. One undelivered request does not stop the others: undelivered receives that source request's already formed arguments, while a declared failure follows catch.

Timeout starts at the original send. A 500 ms threshold can be observed at 512 ms without changing the stored threshold to 512. A late reply is not automatically discarded. [Message transport](LMX_semantics.en.md#thread-message-api)

<a id="tables-and-registries"></a>
### Tables make policy explicit

A Table can map a spelling such as u8 to a target-language name or an operation/type combination to an implementation. Those rows are ordinary program data. They do not automatically declare types, create a namespace or search providers.

The consuming profile defines source precedence, conflicts and the representation of a missing cell. This keeps the table's data and the operation that uses it independently understandable. [Tables and registries](LMX_semantics.en.md#registries)

<a id="data-name-and-explicit-path"></a>
## 18. Lexical declarations and physical paths

Lexical visibility determines which Structure a name finds. The selected target's actual parent determines its DATA and result contract. A modifier can preserve a declaration's visibility while remaining a physical node in the graph.

~~~lmx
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
~~~

This version cannot obtain a result from `Inner()`. Inner's parent is the `const` record, which has no result description. The result-consuming call is rejected before Inner executes. The `return: int` in D describes Call, a direct child of D; it does not describe Inner through the intervening const node. Finding Inner by its bare name does not change that parent.

Now replace only the declaration of D, keeping the lines from `int: a 0` through `return`:

~~~lmx
@: D (
    return: int
    Inner(return: 7)
    Call(return: Inner())
)
~~~

Without const, Inner is a direct child of D. Its actual DATA now contains `return: int`, so `Inner()` yields 7, a becomes 7, and the program sends exit code 7.

In the version with const, consuming a result inside Call has these outcomes, assuming D resolves to the original Structure:

| Expression inside Call | Outcome |
| --- | --- |
| `Inner()` | The visible name finds Inner, but result admission fails: its parent const has no result description. |
| `D\Inner()` | Field selection fails: D has no direct Inner field. |
| `D\const\Inner()` | The path finds the same Inner; result admission fails for the same missing result description. |
| A pointer call to that Inner, or `call(@D\const\Inner)` | The target still has const as its parent; consuming a result fails. |

A direct result-consuming call from R0 follows the same rule. Two pointers to one Inner address use the same DATA, however they acquired the address. The two-argument call supplies actuals without substituting another parent. Neither finding a name nor storing its pointer elsewhere changes the target's parent.

A Structure declaration already binds its name permanently in the frame. When an explicit `D\const\Inner` path accesses the graph, frame modifiers do not apply. Each step selects a physical field, and writes obey the selected slot's ordinary type and storage rules. [DATA declarations and physical paths](LMX_semantics.en.md#data-root-declaration-execution).

## Where to go next

Use the [grammar](LMX_grammar.en.md) to check a written boundary or operator form, and the [semantics](LMX_semantics.en.md) for the complete receiving, execution and lifetime rules. The [design-pattern comparisons](patterns.en.md) apply these mechanisms to larger examples.

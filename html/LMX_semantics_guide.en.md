# Lingvamyxa (LMX): semantics through examples

LMX uses one notation for data and programs. A **Structure** is an ordered collection of fields; a field holds a value or a reference to another part of the program. The same structures can describe a configuration, an expression or a **method**: an operation whose contract defines how it consumes its arguments. What happens to a description depends on the method that consumes it.

The clean graph is built by grammar and may contain any Structures, literals or other data. Semantic rules apply during compilation or execution when those data affect calls. Their mere presence is not a reason to reject the graph.

This guide starts with values and written forms, then follows a call from its arguments to its result. Addresses, arrays and composition build on those foundations. Messages and changes to a running program come afterwards, once the local execution model is clear. The [grammar](LMX_grammar.en.md) explains source boundaries in detail; the [semantics](LMX_semantics.en.md) gives the full contracts.

LMX has two source profiles. **L2** includes low-level machine operations and direct address access. **L3** provides higher-level operations with checked contracts. Either profile can be interpreted or compiled to native machine code.

## Contents

1. [Values and relationships](#guide-values)
2. [Writing a Structure](#guide-forms)
3. [From a written form to a computation](#guide-consumption)
4. [Methods, arguments and results](#guide-calls)
5. [Requirements, names and control](#guide-contracts)
6. [Addresses, Arrays and graph fields](#guide-storage)
7. [Composing values and methods](#guide-composition)
8. [Messages and program execution](#guide-messages)
9. [Editing, persistence and external interfaces](#guide-live-program)

<a id="guide-values"></a>
## 1. Values and relationships

An integer such as 5 is a primitive value. A Structure groups fields in a definite order. An **Array** stores a sequence of elements under one element requirement, such as integers or pointers. A reference points to an existing value without copying its contents.

These distinctions matter when values are stored and passed. Two references can reach the same Structure. Two separate integer cells can contain the same number. Equality of their contents alone does not make those cells identical.

<a id="declarations-and-values"></a>
<a id="receiver-arities"></a>
### 1.1 Declaring a place

A **place** is a location that an operation can read or update. A declaration gives it a name and a requirement. In the following independent alternatives, `int` requires an integer:

```lmx
int: x
int: x 5
```

The first declares x without an initial value. The second supplies 5. The name x is an argument of the declaration method; the head before the colon supplies its type requirement.

An existing place is updated with `:=`:

```lmx
int: x 5
x := 8
```

Here the declaration introduces one place and the assignment changes its value to 8. In code being compiled or executed, another distinct `int: x` at the same lexical level would declare a duplicate variable; the clean graph itself may store repeated forms. Executing the same source declaration again in a loop or a later call is ordinary repeated execution.

The reversed form `x: int: 5` has a different structure. In a data description it introduces an ordinary Structure x; in executable code it applies the resolved head x. It does not declare an integer variable x.

### 1.2 Presence, absence and zero

A source declaration `int: x` contains the absence description `uninit:int` and zero payload bytes. There is no hidden integer cell in that source record. A call can establish its own working value for x, but a direct graph write `S\x := 5` cannot write a payload that does not exist.

With `int: x -1`, the source record already has an integer value place. An admitted `S\x := 0` can change it to zero while retaining the declared type. The difference is the existence of the value place, not whether its number is nonzero.

Pointers make the same distinction. These are independent declarations:

```lmx
@: ptr
@: ptr 0
@: ptr @myModel
@Model: ptr @myModel
```

The first has no initial address. The second has an explicit null address. The third points to the existing Structure myModel; the last uses the same target with the additional Model requirement. An absent pointer and a pointer containing zero are different values.

When the declaration method is applied to create an Array value, it constructs the instance descriptor: the record that identifies that Array and its storage. Thus executing `[]int: values` creates an empty dynamic integer Array. There is no `uninit:Array`; individual primitive elements may still lack initialized values. [Values and absence](LMX_semantics.en.md#uninit-zero-payload)

<a id="links-and-arrays"></a>
### 1.3 Structures, links and element storage

Every LMX Structure is represented by an Array; the type `lmx` is a link to that Array. Its value is that Structure's address. Suppose Model names an existing Structure:

```lmx
lmx: link @Model
```

This initializes link after admission. The link retains the target's identity; it does not contain a fresh copy of the target's parent, length and storage fields. A pointer can also reach that same target, but a pointer and an lmx link have different receiving contracts.

Ordinary Arrays store their declared elements directly:

| Array requirement | Stored elements |
| --- | --- |
| `[]int` | Integers |
| `[]@` | Raw void-pointer addresses |
| `[]lmx` | lmx link values |
| `[]` without an element type | Storage with implied element size `sizeof(unsigned char)`, one C byte |

Arbitrary flat data can be copied into untyped `[]` bytewise. Its storage unit is one C byte. Length and allocation follow the ordinary Array rules.

An lmx link can supply the wider raw `[]@` storage view of its target. This directed admission does not equate the types, and an arbitrary raw-pointer Array is not implicitly narrowed to lmx. How links participate in expressions is explained after the source forms below.

<a id="guide-forms"></a>
<a id="source-and-execution"></a>
## 2. Writing a Structure

Field order is part of a Structure, including the order of repeated names. In a data description, this source gives Point two integer fields:

```lmx
Point:
    int: x 2
    int: y 3
```

The path `Point\x` selects x. A nested Structure also has an actual **parent** link describing its lexical placement. Other references may reach that Structure without changing its parent. This distinction will determine the data used when a Structure is called.

### 2.1 A head and its arguments

A written **Frame** has a head and an argument Structure. In `head: arguments`, the head determines how the following fields are consumed. The colon records that boundary; it does not itself evaluate the arguments.

Compact, line and vertical forms can describe the same Frame. These are three alternative spellings of one declaration:

```lmx
int(count 3)
```

```lmx
int: count 3
```

```lmx
int:
    count
    3
```

Each gives int the name count and the value 3. For execution, choose one of these alternative declarations.

The common structural parser is called **P0**. It preserves heads, fields, groups and their source order. The written form establishes group boundaries; the consuming methods then determine the roles of their fields.

A bounded group keeps its boundary: `f(a b)` contains two written occurrences, while `f((a b))` contains one group. An **occurrence** is one element in one position; two occurrences can refer to the same value. The receiving method determines how to use the group.

In a short line form `head: ...`, a semicolon ends that form. In a block or bracketed body with no open short form, `;` divides the contents into unnamed Structures. Thus `(1; 2)` and the body of `f(1; 2)` contain two groups, `(1)` and `(2)`. Ordinary argument lists can use `f(1, 2)` or `f(1 2)`.

### 2.2 Names and text

An ordinary identifier can name a field, a declaration or a method. Backticks give an exact identifier whose complete written token forms its key: bare `x` and exact `` `x` `` are different names. Strings, by contrast, are values. A method that explicitly accepts a string as a name uses that value's exact bytes under its NAME contract.

<a id="graph-field-occurrences"></a>
The clean graph can contain arbitrary repeated fields, including Structures and literals. A path `struct\[index]field` selects a same-named occurrence of a field of any kind. Numbering starts at zero and counts only fields named field; other fields and literals between them do not advance that occurrence number. Index may be any expression returning size_t, the unsigned size/index type.

Here the pointer declaration gives S a Structure containing two named fields and two equal literals:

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

S retains both field occurrences and both 7 occurrences. `S\[0]field` reads 10; with i = 1, `S\[i]field` reads 20, so selected becomes 20. `S\[choose()]field` also works when choose returns size_t. The path reads the chosen record without treating S's contents as executable declarations. Preparing a call that uses those fields as input declarations is a separate step, shown in [§4.2](#graph-data-and-call-validation).

LMX also supports **Mix**, markup in which named spans of text can overlap. The [grammar's Mix chapter](LMX_grammar.en.md#mix) explains its notation. Its literal and marked regions matter when deciding where ordinary source blocks end.

<a id="blocks-and-visibility"></a>
<a id="blank-line-blocks"></a>
### 2.3 A blank line finishes a block

A blank physical line outside protected content completes the current syntax block to the current document root. Its indentation does not change that effect.

```lmx
First:
    Child:
        int: value 1

Second:
    int: value 2
```

First and Second are siblings. Indenting a line after the blank cannot resume Child's closed body. Keep the lines of a continuing block consecutive.

P0 treats this boundary as virtual level −1. It adds no field, anonymous Structure, instruction or return. A comment line or a line containing level dots is not blank. Blank lines inside a permitted literal or raw comment remain part of that content.

A blank line cannot provide a missing paired closer such as `)` or `]`; an unmatched internal delimiter is an error. Inside Mix it finishes only the local document block and does not replace the enclosing `}`. End of file finishes the last ordinary block without an additional trailer. [Source levels and boundaries](LMX_grammar.en.md#levels)

<a id="guide-consumption"></a>
<a id="graph-records-and-execution"></a>
## 3. From a written form to a computation

Syntax builds a Structure; the method consuming it determines its meaning. A Structure can describe a configuration, a call or an expression. Storing the description does not execute it.

Each method defines what it needs from its arguments. One argument may supply a value, another a place to write, a name, a type description or a body retained for later execution. The receiving role determines what happens to the written form.

<a id="data-receiver-execution"></a>
### 3.1 Preparation preserves the program

The source graph retains written methods, modifiers, operators and groups, including square-bracket contents. An `if`, `copy`, `merge` or `import` remains an ordinary written Structure. Explicit graph operations can inspect or replace it under the normal Structure and Array rules.

Preparing that graph does not run every initializer or method it contains:

```lmx
mark()
int: y makeValue()
```

When this is executable code, mark runs before the declaration obtains makeValue. Preparation does not move the second call ahead of the first. In a data description, a computed initializer is obtained only when its receiving contract needs the value. Supplying that place with an explicit actual argument suppresses its initializer.

Terminal primitive declarations have the direct typed representation described in chapter 1. Computed initializers remain in the graph until demanded. When compiling or executing a call needs fields contributed by copy, merge or import, it consumes their explicit sources under those methods' contracts; a demanded source call can execute at that stage. Nested data bodies remain available for their own uses.

<a id="expressions-and-effects"></a>
<a id="expression-priority"></a>
### 3.2 Expressions group before they consume

An expression groups its occurrences according to operator forms and priorities. The selected methods then obtain what they need. Grouping itself does not execute every selected argument.

```lmx
int: normal 2 + 3 * 4
int: sequential linear(2 + 3 * 4)
```

Normal receives 14: multiplication supplies 12 to addition. Sequential receives 20: linear consumes this level from left to right. Linear keeps the same group boundaries, operand roles and short-circuit obligations; it does not make an operation variadic.

LMX precedence extends C: every operation with a C counterpart keeps that operation's relative precedence and associativity. The correspondence follows the operation's meaning: LMX `:=` matches C assignment `=`, and LMX `=` matches C equality `==`. Additional LMX and user-defined operations extend this table. Assignment has the lowest priority and associates to the right. Exponentiation binds more tightly than multiplication and prefix negation and also associates to the right:

| Expression | Grouping and result |
| --- | --- |
| `2 ** 3 ** 2` | `2 ** (3 ** 2)` = 512 |
| `2 * 3 ** 2` | `2 * (3 ** 2)` = 18 |
| `2 ** 3 * 4` | `(2 ** 3) * 4` = 32 |
| `-2 ** 2` | `-(2 ** 2)` = −4 |
| `2 ** -2` | `2 ** (-2)`; the numeric method determines the admitted result |

The power priority is 131, the least integer above multiplication's 110 and the prefix-sign threshold 130. Its right side admits an equal-priority power, which produces right association. The depth form `.(depth)**` and Array form `[**]` retain this grouping; `**=` keeps assignment priority.

<a id="operand-templates"></a>
<a id="operand-values"></a>
<a id="operand-raw"></a>
### 3.3 An operator has a receiving shape

A binary operation has one left and one right operand and is written between them. Unary operations use a prefix or suffix form with one operand. A separate optional **depth** parameter selects the depth of operations on nested values:

| Form | Inputs |
| --- | --- |
| Binary infix | left, depth, right |
| Unary prefix | depth, right |
| Unary suffix | left, depth |

When a reached lmx might be an operator, the common structural test tries the bilateral form before the unilateral forms. A ready `PRIORITY` constant supplies the operation's priority. Each side receives one argument, which can itself be a group or Array.

For `(a b c) op (d e f)`, the method receives two complete groups and decides how to consume their fields. In `(a b c) := (a c b)`, assignment receives one left PLACE group and one right group; several right groups must themselves be grouped if one operation is to consume them. Every such group is itself an LMX Array. A VALUE role obtains a value; a PLACE role selects where to write. A retained body or expression executes when demanded. Name and type roles read their respective descriptions instead of looking up an ordinary value.

Short-circuiting follows this consumption order. In `0 && (x := 1)` and `1 || (x := 1)`, the assignment is not executed. On a later evaluation of the same source, the methods obtain the values needed for that evaluation again.

<a id="operand-references"></a>
### 3.4 Grouping arrays within an expression

A group is itself an LMX Array and Structure; parentheses mark its boundaries. When the Array is used as a value in an expression, grouping works within those boundaries. Consider these stored values:

```lmx
S: 2 + 3
S1: 3
S2: 5
```

The following expressions retain the boundary of S:

```lmx
1 + 2 + S + 4
10 * S
```

The first groups as `1 + 2 + (2 + 3) + 4` and yields 12; the second as `10 * (2 + 3)` and yields 50. In both cases, S's contents are evaluated within their own group. If an lmx denotes an operator, its template and priority from §3.3 apply.

Now put two values next to each other:

```lmx
1 + 2 + S1 S2 + 4
```

Here S1 and S2 denote data. The space between them separates two expressions: `1 + 2 + S1` yields 6, and `S2 + 4` yields 9. The other spaces in this spelling remain inside those expressions. The two results become two elements of one LMX group, `(6 9)`. This boundary also determines argument supply:

```lmx
print(1 + 2 + S + 4)
print(1 + 2 + S1 S2 + 4)
```

The first call receives one argument, 12; the second receives the two elements of its argument group, 6 and 9. A method that needs a group's fields reads them under its own contract. The grouper simplifies nested single-atom groups: in a numeric expression, `(((1)))` gives the same atom as `1`. The stored graph is preserved, and a multi-field group keeps its own occurrence.

Consider a separate variant with an incomplete expression inside S1:

```lmx
S1: 3 +
S2: 5
```

The clean graph can store these data. In the numeric use `1 + 2 + S1 S2 + 4`, the `+` inside S1's group lacks its right operand. S2 belongs to the second expression, so it cannot supply that missing operand. The error belongs to the demanded numeric use of S1 when a call is compiled or executed.

A method can return a reference to the same S:

```lmx
Producer:
    return: lmx
    make:
        return: @S
```

Returning transfers S's address. In `10 * Producer\make()`, make runs once, then the returned value is grouped like S: `10 * (2 + 3)`, yielding 50. Returning the reference and consuming its value are distinct steps; unneeded producers are not called to determine future argument roles.

Structural data means nonprimitive values: functions, Structures and Arrays. A typed pointer supports its target's operations: a function can be called, and a Structure or Array can be accessed through the pointer. Assignment follows its own pointer contract in [§6.1](#guide-storage). The explicit address form `@S` supplies a whole pointer under the receiving role's contract. An explicit group remains one occurrence until the receiving method requests its contents. An ordinary Array likewise follows the receiving operation's consumption rules.

<a id="operand-name-priority"></a>
### 3.5 Operator spelling and one selected place

Exact identifiers name the same operations as their operator spellings. Each pair below gives alternative forms:

```lmx
a + b
`+`(a, b)

items[next()]++
`var++`(items[next()])
```

The increment determines its indexed place once, updates it and returns the previous value. Prefix `++var` returns the new value. Here var is the sole argument slot in the operation name. The exact name `` `++counter` `` is a separate whole identifier; it is not split into an increment of counter. The ordinary address method retains its unquoted spelling `@`.

`sys\name(identifier)` returns the written identifier's bytes under its NAME contract; it does not follow a pointer to discover a field name. `sys\priority` reads an available operation's ready priority without executing that operation. Both queries use the representation that is already present.
<a id="guide-calls"></a>
<a id="calls-and-data"></a>
<a id="callable-description"></a>
<a id="call-receivers"></a>
<a id="structural-call"></a>
## 4. Methods, arguments and results

A call selects an ordinary Structure as its executable body. That body has the role **CODE**. Its actual parent supplies **DATA**: the declarations of its inputs and, when present, its result. A Structure can participate in different calls; its role follows its particular use.

```lmx
SumContext:
    int: lhs
    int: rhs
    return: int
    sum:
        return: lhs + rhs
```

Here sum is a direct child of SumContext. In executable code, `SumContext\sum(2, 3)` supplies lhs and rhs and returns 5. The `return: int` in the parent describes the result; the `return: lhs + rhs` in sum produces it.

### 4.1 The target keeps its actual parent

The ordinary call forms use the same relationship:

| Form | Body executed | Explicit argument material | DATA |
| --- | --- | --- | --- |
| `call(@C)` | C | None | `parent(C)` |
| `call(@A @C)` | C | A's supplied arguments | `parent(C)` |
| `C()` | C | Empty sequence | `parent(C)` |
| `C(args)` | C | Written argument sequence | `parent(C)` |

An actual parent may be 0, in which case it provides no DATA. A and C in this table are known Structures passed whole by address. A pointer variable that already holds an address is passed by its stored value, without another `@`. The explicit parameter names of call are args and code:

```lmx
call(code := @C)
call(args := @A; code := @C)
```

Args supplies input values; it does not replace C's DATA. Selecting C by a bare name, a path or a pointer also leaves its parent unchanged. `NewContainer: ExistingCode` stores a link to ExistingCode; NewContainer does not thereby become that body's DATA. Copying a reference retains the same target and parent. An explicit parent change or deep construction is a separate operation.

A headed form reached as CODE applies its resolved head. In a data-description position, an ordinary user form declares a Structure. Methods such as int, modifiers and signature construction retain their own contracts in either placement. Ordinary calls, call, pointer calls, tests and converters all use the same execution mechanism.

<a id="method-pointer"></a>
A reference to a method is also a value. The method runs when it is called:

```lmx
@: ptr @myFunc
ptr()
ptr := @otherFunc
```

The first line retains one whole method pointer. The second calls its target. The assignment selects another admitted target. `@ptr` would address the pointer variable's place; it is not a way to read the stored method address. Taking or grouping an address extends no lifetime.

<a id="argument-sequences"></a>
<a id="whole-arguments"></a>
### 4.2 One target receives one sequence

The call resolves one target by name or reference before filling its inputs. Same-named methods require an explicit occurrence, such as `S\[selectIndex()]func()` with a size_t-valued selectIndex; argument types do not choose among those declarations.

The selected target's DATA determines its ordered variable places. Ordinary Structure definitions in that DATA are not input-variable positions.

<a id="graph-data-and-call-validation"></a>
The same stored data can be valid for a direct read and unsuitable for preparing a particular call:

```lmx
Model:
    int: x 5
    int: x 8
    return: int
    read:
        return: x
```

The clean graph may hold both x fields. `Model\[0]x` reads 5 and `Model\[1]x` reads 8 without calling read. But `Model\read()` does not compile: its actual DATA is Model, whose preparation would introduce two variables named x at one lexical level. `Model\read(x := 5)` gives the same error before the argument is bound or the body runs. The restriction applies to this call's working places. Another method that does not use Model can compile with both records present.

Once the selected DATA has established its ordered places, actual arguments are processed as one ordered sequence:

| Written form | Supplied material |
| --- | --- |
| `f(a b)` | Two occurrences |
| `f((a b))` | One group |
| `f()` | No actuals |
| `f(())` | One empty group |
| `f(S)`, with nonoperator lmx S | S's contents as one group, consumed under the input's contract |
| `f(@S)` | One whole pointer |
| `f(makeLmx())` | The producer's obtained lmx result, with its group boundary preserved |

An empty or multi-field group keeps its boundary even as the only argument. In an expression, the grouper simplifies nested shells around one atom, for example `(((1)))` to `1`, without removing typed Array dimensions. Written and computed lmx values, ordinary Arrays, and pointers follow their receiving contracts; type descriptions (TYPE), data (DATA), and whole values (WHOLE) retain their roles. A demanded occurrence runs once; adjacent expressions are not joined.

<a id="two-kinds-of-receivers"></a>
The role of an argument belongs to its method:

| Role | What the method receives or obtains |
| --- | --- |
| VALUE | An obtained value |
| PLACE | A selected location for reading or writing |
| NAME | A name without reading its currently bound value |
| TYPE | A type requirement or description |
| DATA | A description inspected under a data contract |
| Retained body or expression | Written form with its established execution context |

An ordinary `Producer()` argument is a CODE call. A signature template is inspected as DATA. A declaration supplied as an argument is also DATA until its receiving operation executes it. An anonymous group used as a standalone CODE statement executes in place; it does not create a separate call merely by being a group.

<a id="declaration-selection"></a>
### 4.3 Positional and named supply

Actuals fill the already selected target's input places. A named actual at the current position advances the positional counter. Selecting a different position disables further positional supply for that call:

```lmx
f(a := 1; b := 2)
f(a := 1; 2)
```

Here the semicolon closes the short right side of `:=`; it is not a plain separator between values.

For inputs a then b, both forms supply 1 and 2 in order. `f(b := 2; 1)` is invalid: selecting b out of order requires the following actual to be named too. The counter does not restart.

Unknown names, repeated supply of one place and excess actuals are errors. An omitted actual is different from an explicit zero. A failed admission does not retry another target or reinterpret the same sequence as a whole-Structure argument.

<a id="selection-examples"></a>
An explicit actual suppresses the selected place's initializer. A computed default that is never needed does not run. Applicable required, default and contextual-binding rules are applied to the selected target; they do not participate in a new search for another declaration. A signature-constrained reference maps its public names to the target's already known positions, as chapter 5 shows.

Checks that can precede effects remain before them. If a producer must run to obtain an lmx sequence, processing continues from that obtained material without repeating its effects. Native variants select an implementation of the resolved call, not a different language declaration.

<a id="return-in-data"></a>
### 4.4 Describing and producing a result

A return description belongs to DATA. It may name a scalar requirement or describe a structured result:

```lmx
PairData:
    int: count
    return:
        int: x
        int: y
```

The return branch describes two fields. It assigns neither one and is not a result cell shared by recursive calls. In CODE, `return: value` supplies the result; bare `return` exits without a supplied value. Reaching the end of a body does not manufacture a return operation. A signature without a result describes a procedure.

Named catch handlers follow the same ordinary call rules. A catch can hold shared DATA and several handler CODE children, with inputs and results. An explicit ordinary call to a handler returns to its call site. Failure delivery instead selects the applicable handler and resumes after the whole catch under that delivery's scope.

<a id="data-and-local-state"></a>
<a id="retained-data-frame"></a>
### 4.5 Active DATA and call-local state

An **activation** is one running invocation. Its **execution frame** holds the working places of that call. Its **namespace** connects visible names with selected working places, values and descriptions. Each invoked CODE has its own local variables, control state and result, while an applicable active DATA frame is reused.

```lmx
Shared:
    int: x 1
    return: int
    read:
        return: x
    update:
        read(8)
        return: x
```

During `Shared\update()`, read uses the same active DATA owner, Shared. The explicit 8 updates that working x place, so update returns 8. Returning from read restores no earlier value and copies nothing back into Shared's source declaration.

This applies at any call depth, including recursion. A suspended caller can observe a DATA change made by a deeper call. If it needs the previous value afterwards, it can retain that value in one of its own CODE locals. The general rule reuses the established frame context at the CODE level and deeper except for the invoked CODE's own local part.

Every call still selects and admits its actuals and applies requiredness. An omitted actual keeps the active place's value or retained computed description instead of reinstalling a source default. Defaults, dynamic filling and absence rules apply when no source or value has yet been established. Optional inputs remain optional; DATA reuse does not require all fields to be supplied.

For an existing typed Array DATA field, an admitted Array actual copies elements into retained storage after exact-shape validation and a snapshot of right-side values. Descriptor, parent, declared type, length and storage pointer remain; first construction of that Array is a separate operation. A pointer formal receives an admitted reference and can retain an alias instead.

An active outer lexical DATA owner can remain available through descendant branches. Nearer own declarations shadow it; inactive intermediate DATA is not initialized merely to reach it. An unrelated execution context does not share working places just because it has the same source-graph pointer. A saved CODE reference also does not keep an ended frame alive.

<a id="call-frame-20261115"></a>
### 4.6 A written initializer and its working value

For `int: x next()` in DATA, the call retains the initializer description until x is first needed. It then obtains the value and keeps it in that activation's place. Further reads use its current value. Reexecuting that same source declaration can perform the computation again; reading x alone does not.

For `@: fptr getFuncPtr()`, an explicit `fptr("hello world")` first obtains the pointer if needed and then calls its target. Obtaining the pointer itself does not call the referent.

A direct source path reads the written graph. With source `int: field getValue()`, the computed declaration remains a Structure int, reached through `D\int`. `@D\int` addresses that declaration record, not getValue's result. For the working variable x, `@x` instead obtains the selected value when necessary and addresses its working cell. Terminal initialized primitive declarations already have direct typed value places.

Root declaration discovery follows DATA, CODE and modifier contracts. It does not scan arbitrary nested branches or follow every graph reference. If import, copy or merge supplies required fields, the common namespace algorithm consumes that method's explicit sources. The source method remains in the graph.

Replacing a source field later does not automatically replace a call's selected local value or description. Retained references can still share their referents: owning a reference value does not deep-copy its target. Own local writes have no copy-out. A permitted write through a selected caller place changes that caller immediately; an explicit graph write changes the addressed graph value under its ordinary type and place rules.

Executable CODE declares no nested methods and does not implicitly capture its locals for another call. Explicit values, references and retained bodies have their own contracts, without an automatic environment copy or a lifetime extension for stored stack addresses.

### 4.7 An assignment can supply an argument value

A method obtaining an operand may need the result of an assignment. The assignment keeps its entire right side and supplies the value assigned by that occurrence:

| Expression | Effect on v | Value supplied to f |
| --- | --- | --- |
| `f(1 + v := 2 + 3)` | v becomes 5 | 6 |
| `f(10 * v := 2 + 3)` | v becomes 5 | 50 |
| `f(1 + (v := 2) + 3)` | v becomes 2 | 6 |
| `f(1 + v := read_once() + 3)`, with read_once returning 4 | v becomes 7 | 8 |

Here the argument-context assignment selects f's receiving input place v. It does not automatically select a same-named caller local or overwrite the source DATA declaration. The outer expression is one actual, and a previous value of v does not replace the assignment's produced value. In the last row, read_once runs once.

`f(v := 2 + 3; 6)` has two actuals: the semicolon ends the assignment's short right side. This is admitted when v is the current first input position; selecting v out of order would require the next actual to be named. Ordinary `v := v + 1` reads the current v on its right side and performs one increment.

<a id="guide-contracts"></a>
<a id="callable-contracts"></a>
## 5. Requirements, names and control

A receiving place imposes a requirement on the value it accepts. **Admission** checks that requirement in the direction from the candidate to the receiving requirement. A more specific type can meet a compatible more general requirement; the converse needs its own proof.

The standard predicate is **satisfies**. For a used interface, the **Consumer** is the concrete receiving use whose demands are being checked. An explicit structural model instead asks for its whole stated tree. A callable signature describes ordered input requirements and a result. These are applications of the same admission mechanism.

<a id="callable-admission"></a>
### 5.1 A used interface and an explicit model

A model with fields x and y also requires the subtrees it explicitly describes. A candidate must contain every required branch; additional fields are allowed. Adding a lookup method to an input/result model makes that method another required part of the model.

For a concrete call, candidates with inputs `(int: x; int: y 5)` and `(int: x)` can both admit `f(1)`. A call supplying `y := 25` needs a candidate that admits y. This check of a particular use does not replace full-tree checking when a structural model is explicitly supplied. Explicit behavioral `test` checks remain part of the applicable admission contract.

As an Array type example, `[2][3]int` meets the compatible flat requirement `[]int`; the admitted flat input's `length(a)` is 6. Admission preserves the existing value's actual type. A subsequent Array copy has separate destination-shape and storage rules, while pointer transport can retain the original object as an alias.

A **TypeRef** is a reference to the canonical immutable description of a complete type. Equal normalized descriptions share that reference. Type identity is useful evidence, but compatibility can hold between different TypeRefs. Current length, reserve and initializer rows do not themselves redefine the type.

<a id="fn-signature"></a>
### 5.2 Describing a callable interface

The expression `Name :: DATA` declares a constant signature name from one complete DATA description. Its left occurrence is the declaration name. The description is inspected without running its initializers, and the declaration creates no executable body or native entry.

```lmx
SumSignature :: (int: a; int: b; return: int)

SumContext:
    int: lhs
    int: rhs
    return: int
    sum:
        return: lhs + rhs

@SumSignature: sumPtr @SumContext\sum
```

The typed head checks the already selected sum against two int inputs and an int result. Sum's DATA remains SumContext. Input labels may differ because signature matching compares positions and complete requirements:

```lmx
sumPtr(b := 3; a := 2)
SumContext\sum(rhs := 3; lhs := 2)
```

Both return 5. Through sumPtr, b maps to the second position, rhs; a maps to the first, lhs. Each right side is obtained once in written order, so supplying an effectful b before a preserves that order. The map does not rename the candidate or expose its labels as additional public names.

Order is significant even when names match:

```lmx
SelectSignature :: (int: count; []char: text; return: int)
```

A candidate with int then a character Array can match with different parameter names. Reversing those types fails this signature match even if a direct named call could supply them in another order. Optional inputs and computed-type `dynamic: x` inputs still occupy their real DATA positions. Hidden native parameters, external bindings and CODE locals do not add positions.

Method-body trees are not signature-comparison keys. Defaults, requiredness, declared failures and hidden binding belong to the selected implementation. A default in the signature template is neither a compared value nor a replacement for the candidate's default. A model nested inside an input type retains its own named structural requirements.

The distinction from a structural model is visible here:

```lmx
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
```

PrioritySignature accepts lookup by its one character-Array input and int result. `priorityCall(name := "+")` maps name to query. An ordinary structural requirement for a field name does not accept query in its place. Adding a method or subtree to that model would require it too. The template never replaces the target's actual parent.

For the structured result from chapter 4, `PairSignature :: PairData` reads count as an input and the return branch as the result description. It reads the immediate declaration list without executing its forms or recursively flattening it.

`Name :: (A B)` supplies one complete right-hand Structure. The DATA contract reads its fields within that group. If an explicit producer obtains the description, it follows ordinary CODE expression rules; the resulting template is then read as DATA with its initializers preserved.

### 5.3 Type-token signatures

The arrow method describes inputs followed by a result. Its right side is one argument, so several TYPEs there use an explicit group:

```lmx
f :: (int -> (int int))
fFlat :: int -> (int int)
f3 :: int -> (int int int)
fNested :: int -> (int -> int)
f0 :: (return: int)
```

The first two describe two int inputs and an int result; f3 has three inputs. fNested has one int input and a callable result. f0 has no inputs. The nested signature is one complete TYPE, not a recursively flattened input list.

The explicit method projection is `` `->`(tokens := (A B R)) ``. It receives one tokens sequence whose final TYPE describes the result. Thus the form without inputs is `` `->`(tokens := (R)) ``; it still requires a result TYPE.

`::` has weaker, assignment-level priority than the addition-level arrow, allowing fFlat's spelling. Its DATA-template reader extracts variable requirements: `int: x f()` contributes int without calling f; a nested ordinary Structure contributes no input. Names and defaults are not signature identity.

DATA and type-token descriptions use the same positional compatibility rule for storage, passing, return, satisfies, signature inspection and adapter construction. A compatible target keeps its ordinary call mechanism. A named signature maps public names to positions; synthetic labels such as p0 serve only as presentation labels. [Signature forms](LMX_semantics.en.md#fn-forms-equivalent)

<a id="removed-builtins"></a>
<a id="shadowing-levels"></a>
### 5.4 Lexical names and nested places

Ordinary receiving names use lexical lookup. Declarations become visible from their position onward in that lexical scope and below. A later declaration is not hoisted into an earlier bare-name use. Direct paths from an accessible base can express forward links and cycles without changing that visibility rule.

A distinct declaration at a nested lexical level creates its own place and shadows an outer one. Leaving the nested level reveals the outer place again. When a call is compiled or executed, its frame cannot have two distinct declarations of one variable at the same lexical level, even when their types agree or the later declaration has no initializer. This includes preparing the selected call's DATA, as the [paired example](#graph-data-and-call-validation) shows. The clean graph admits repeated fields of any kind. Reexecuting one source declaration remains ordinary execution.

The reserved operator `node` starts a path in the lexical space above the selected method. This starting point stays fixed throughout the activation, including control bodies. The path `D\x` addresses the explicitly named graph object D. [§5.5](#dynamic-binding) describes access to the caller's context.

A `const` declaration protects its working binding under that modifier's contract. Its written wrapper remains a physical node of the graph. The `immutable` requirement constrains permitted mutation of the selected object. A binding rule does not erase these applicable restrictions.

<a id="inline-declaration-control"></a>
Suppose an outer working x contains 5. A nested inline body declares `int: x` without a value, and the actual caller provides no x. The new inner place is `uninit:int`. An inline lexical scope is not a new caller, so it does not copy the outer 5 into that declaration. A reached requirement for a value rejects the absence. On leaving the scope, the outer x is still 5.

<a id="binding-places"></a>
<a id="dynamic-binding"></a>
### 5.5 Opting into caller context

A visible receiving declaration marked `dynamic` permits caller-namespace lookup ahead of a same-named lexical source:

```lmx
dynamic: int: x
dynamic: x
```

The first form fixes the int requirement. The second is a complete declaration whose type is computed under the rules for an admitted actual or source. In actual DATA, both forms occupy an argument position; in CODE, both create a local variable owned by that call.

A computed-type declaration uses dynamic and thereby permits lookup in the caller's context. An explicitly typed declaration can also compute its type expression and initial value. Signature matching, reflection and partial application preserve the declaration's position, its type-computation description and the original context.

The written dynamic wrapper remains a physical graph node: `S\dynamic\x` follows that wrapper. Receiving dynamic is sufficient for a caller source to supply a read or fill an own receiving place. A direct dynamic write into a selected caller place additionally requires dynamic on that source declaration and the ordinary conditions for a lexical write. An explicit path or explicitly passed reference keeps its ordinary write rules without this implicit-binding permission.

<a id="binding-autofill"></a>
#### Own input or local

An own place first uses an explicit actual, then its own established value or initializer. Caller filling is available only to a dynamic receiving declaration that still has no source. Otherwise its ordinary absent or unresolved state remains. A computed initializer already counts as a source before it runs.

Once filled, an owned place keeps its writes. An explicit actual and an established source take precedence over a caller's same-named local. Requiredness and admission follow their ordinary rules. An omitted input may use an applicable current lexical DATA place without dynamic, while searching another caller's namespace requires the receiving permission.

A caller variable initially declared without a value may acquire one in its working frame and then pass it explicitly or through admitted binding. Its original source record remains uninitialized; that source payload has not been created by the local assignment.

<a id="binding-caller-place"></a>
#### External place

A dynamic declaration in a farther lexical ancestor can be outside the current call's own DATA and CODE. A reached use may then select the caller's real place. An admitted write changes that cell immediately, and `@x` addresses it. By contrast, inserting `dynamic: x` in the current CODE makes x own; whether its type was explicit does not decide ownership.

<a id="binding-fallback"></a>
<a id="binding-chain"></a>
#### A chain of callers

If no immediate caller place is selected, an enabled external name can search the available caller chain and then lexical sources. An applicable active outer DATA owner supplies its retained place. Only source fallback without such an owner produces an own working value; retaining a reference does not clone its target.

In A → B → C, B need not declare a name merely to forward it. C needs its own applicable receiving dynamic declaration. A retained fallback copy is not a write-back route to A. If B holds an own copy, C may address that copy; if B already addresses A's place, C may reach the same cell. Reading does not require a separate source export mark, while direct dynamic writing still needs the selected source's permission.

<a id="private-binding"></a>
<a id="private-examples"></a>
Lookup does not merge namespaces or alter physical parent links. Failed write permission refuses the write; it does not choose a different source or arrange later copy-back. Ordinary type admission, const/immutable restrictions, initialization and lifetime apply to the selected place. A native bridge local is not an additional language-level caller.

For computed-type `dynamic: x`, the received typed record carries its actual type. A statically known incompatible use is rejected. The interpreter checks reached operations; native L3 checks outstanding requirements before use. Native L2 uses the actual type information needed by its method core without a mandatory check at every operation. The explicit satisfies predicate remains an ordinary executable check.

<a id="dynamic-fallback"></a>
For a concrete read, let the lexical graph source x contain 10 and let an external receiving declaration be dynamic. A caller place containing 25 supplies the read, while explicit `node\x` still reads the graph's 10. An independent caller containing 40 supplies 40. Without that selected dynamic source, an active lexical DATA owner supplies its current place; only source fallback without such an owner obtains an own working value from 10.

<a id="declaration-arguments"></a>
### 5.6 Passing an iteration and a body

A declaration can itself be supplied as DATA for another method to execute. Passing it does not execute the declaration or its initializer. With inputs a then b, `g(int: b producer())` supplies the entire declaration to a. Its internal name b does not select g's input b. `g(b := int: item producer())` selects that input through the outer name and still supplies a declaration named item.

The selected input must admit that Structure. A failure does not retry another input or substitute producer's result. An ordinary `Producer()` actual remains a CODE call; the difference comes from the receiving contract.

This iterator takes a step and a body. The step obtains the next number; the body doubles it and adds it to a total:

```lmx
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
```

While repeats its body while its condition is true. Next declares the Stop failure with throws, and throws it when position has reached 3. The covering Stop handler in catch ends that loop with break. These control operations consume ordinary conditions and bodies.

Cycles is declared before numbers, so its bare name is visible in demo. The call supplies two Structures positionally: `int: item numbers\next()` becomes iteration, and the following body becomes body. Sending these arguments makes no extra call to next.

Each reached `iteration()` executes the same retained declaration again. It calls next once and establishes or updates item under the receiving execution's CODE context. This adds no field to the source CODE, changes no parent and does not replace the stored initializer with its last result.

The associated body uses that item and the existing total place of its supplied source context, numbers\demo. It changes that original live total rather than creating a fallback copy. Its physical parent remains the written argument Structure.

| Step | Iteration result | Body effect | Total |
| --- | --- | --- | ---: |
| 1 | position and item become 1 | item becomes 2 | 2 |
| 2 | position and item become 2 | item becomes 4 | 6 |
| 3 | position and item become 3 | item becomes 6 | 12 |
| 4 | next throws Stop before incrementing | the loop exits; body is skipped | 12 |

The call `numbers\demo()` therefore returns 12, with graph position still 3. Next ran four times and body three times. Reexecution of that one declaration is permitted by the declaration rule.

The same active context can supply the arguments by name:

```lmx
cycles\iterate(
    iteration := int(item numbers\next());
    body := (
        item *= 2
        total += item
    )
)
```

The outer names select iteration and body. Item remains inside its declaration. The ordinary named/positional counter still applies, including through a signature's public-name-to-position map. A present empty body `()` is one Structure.

This declaration/body contract retains its supplied execution context without creating a general closure object or extending an expired activation. Independent receiving executions have independent contexts, and genuinely nested declarations still shadow normally.

The same demand rule explains `(c := getchar()) != EOF` as a loop condition. With A, B and EOF as inputs, it performs three reads and two body executions; c finishes with EOF. Moving the comparison into the assignment, `c := getchar() != EOF`, instead assigns the Boolean result and must also satisfy the receiving method's named-argument contract.
<a id="guide-storage"></a>
## 6. Addresses, Arrays and graph fields

An address selects an existing place or object. The selected type and receiving operation determine whether the address itself is passed, a target is read, or a target is updated. This is why pointer assignment, element copying and field replacement need distinct explanations.

### 6.1 Reading and assigning pointers

Typed pointers to structural data support their target's admitted operations. Assignment uses its own pointer contract: an ordinary pointer on the right supplies its stored address; a number supplies an address candidate:

```lmx
@int: p
p := 16384
p := 0
```

The first assignment checks address 16384 against the pointer requirement. It does not check the integer 16384 as an int pointee value, and it can fail admission. Zero is admitted by the ordinary address rule. Bare `@` also accepts numeric addresses.

The right side is obtained once. A failed address admission is not retried as assignment to the pointee. To write a scalar target, explicitly select its dereferenced place. An Array right side through a pointer-to-Array instead copies elements into that existing target's storage under the Array assignment contract.

For an lmx link, `@link` gives an ordinary pointer to the same Structure address, with a different type and translation. It does not address the link's cell. For an ordinary pointer variable p, `@p` addresses p's selected cell. Reading p obtains its stored target address. Thus `p := @link` assigns the structural target, without copying its header or adding indirection.

Typed paths and dereferences can also select pointer and function-pointer places. They are not restricted to a bare Structure name. No address operation extends the lifetime of its selected place.

<a id="sized-array-declarations"></a>
### 6.2 The complete Array requirement

An Array's **rank** is its number of logical axes. An axis's **extent** is its size. The full declaration head supplies both the element requirement and any written dimensions:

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

These are independent forms. An anonymous initializer creates an Array value; a named form also binds it to a variable. Model in the corresponding initializers denotes an existing admitted value whose reference identity is preserved. `[]@int`, `@[]int`, `[][]int` and `@@int` respectively describe pointer elements, a pointer to an Array, Array rank and pointer depth.

| Form | Requirement |
| --- | --- |
| `[N]T` | One Array axis of size N |
| `[](N)T` | N Array axes with unspecified sizes |
| `@(N)T` | N pointer levels |
| `[](3)` | Three unspecified axes with no explicit element type |
| `[]([2 3])` | Extents 2 and 3 with no explicit element type |

Rank and pointer-depth counts are positive finite integers; an extent can be zero. The group after `[]` supplies rank or an extent vector, never a base model. When the element type is omitted, its implied size is `sizeof(unsigned char)`. These forms therefore retain the byte-storage rule for arbitrary flat data; they do not acquire the element requirement of `[]@` or `[]lmx`.

The following alternatives supply the same six ordered values:

```lmx
[][3]int: var [1 2 3    4 5 6]
[][]int: var [1 2 3;    4 5 6]
[][]int: var [[1 2 3]  [4 5 6]]
[][3]int: var [1 2 3
              4 5 6]
```

Their type requirements differ. `[][3]int` retains width 3 and can derive the remaining extent as 6 / 3. `[][]int` leaves both extents unspecified. Explicit rows validate a rectangle and flatten into element storage; they do not become hidden runtime shape metadata or specialize the type. An ordinary newline inside the bounded initializer is whitespace, not another row separator.

To retain shape [2, 3], write `[2][3]int`. It differs from `[3][2]int` despite the equal element count. `[][]int` and `[](2)int` normalize to the same type.

A flat `[][]int: [1 2 3 4 5 6]` is valid without choosing [2, 3] or [3, 2]. Flat operations remain available. A coordinate operation that needs unknown dimensions diagnoses them when reached. One missing extent can be derived only by exact division by the positive product of the specified extents.

Consequently constructing `[][3]int: [1 2 3 4 5]` fails its Array contract. Contradictory rows, violated written extents and negative or noninteger extent results also fail; padding and truncation do not repair them. `[0][]int: []` and `[][0]int: []` are valid incomplete zero shapes without a guessed remaining extent. `[2][0]int: []` is fully specified.

The same construction works for other element requirements:

```lmx
[][N]int: [1 2 3 4 5 6]
[2][5]int: [[1 2 3 4 5] [1 2 3 4 5]]
[2][5]Struct: [[a b c d e] [e d c b a]]
[2]Struct: [a b]
[2]Struct: var [a b]
[]Struct: var [a b]
```

Here Struct is an element requirement and a through e are existing admitted values. The named and anonymous length-two forms construct values with the same written requirement. `[2]Struct: var` without an initializer immediately allocates the fixed descriptor and storage for two elements, whose primitive values need not be initialized.

An extent can be an ordinary expression, such as `[][width + 1]int`, `[rows()][cols()]int`, `[][sizes[axis]]int` or `[][length(row)]int`. Its contents have VALUE role inside the outer TYPE requirement. Inner indexing or a call adds no Array axis. Each result is obtained once in written order; an absent, negative or noninteger extent is an error.

The similar-looking write has a different receiving role:

```lmx
Struct[2]:= [a b]
```

This assigns to the third element of an existing indexed value. Atomic `:=` does not declare a sized type. TYPE and VALUE/PLACE roles are determined before evaluation, without trying an index operation to discover the role.

### 6.3 Storage, length and indexing

Every constructed Array has its own instance descriptor. Fully specified extents, including zero, allocate fixed storage immediately; size is immutable and there is no capacity. Any unspecified extent selects dynamic storage, with reserve proportional to the written axes and no prescribed numerical multiplier.

A dynamic Array can omit its separate reserve entry when capacity equals length; otherwise that optional entry records the reserve. `sys\capacity` returns length when the entry is absent. The query is inapplicable to fixed Arrays.

`sys\resize(S,n)` changes a dynamic Array's size under its original type and written axis constraints. `sys\reserve(S,n)` changes reserve. Storage may move while descriptor identity and TypeRef remain. A saved raw L2 storage address is not repaired by that move; an L3 element reference retains the Array descriptor and index instead.

Typed Array assignment copies admitted elements into existing destination storage. It checks exact shape and saves demanded right-side values before writing. Descriptor, parent, TypeRef, length and storage pointer remain unchanged; resize is explicit. Passing an Array as an input for the first time constructs its receiving place, while later writes into active Array DATA use this copying rule.

Raw `[]@` elements can hold pointer addresses without promising a typed value record at each address. The canonical Array type retains the complete left requirement. Variable names, initializer rows and reserve are not type identity. Generic admission neither retags the source value nor discards its actual type. A current bounds check cannot justify narrowing to an extent requirement that the actual type does not establish.

Indexing uses the selected Array and its element requirement. A negative scalar index is invalid; negative slice bounds count from the end under their slice contract. Backward raw address offsets use pointers. Adjacent coordinate indices are reduced to a linear index: L3 and interpreted L2 check the final element, while native L2 adds no automatic check. Required dimensions come from TYPE plus current length where uniquely derivable, not from remembered initializer rows.

**Map** applies a selected operation element by element at a chosen Array depth. Depth is passed as an optional signed integer, with absence kept separate. Plain Map and explicit depth zero select maximum depth. Positive N selects N outer logical axes and must not exceed the Array rank under this standard profile. The selected base handler then receives its cell without a second automatic Map. Rank is still the number of Array axes. Absent depth selects the operation's whole-profile default; a custom method may use another depth policy and need no Map. Standard nonnegative/rank bounds are not universal syntax restrictions.

Pointwise assignment `:=` and **slice assignment with broadcasting**, `.:`, remain distinct methods. Broadcasting aligns RHS axes with the destination from the right: each extent must match or be 1, while the destination shape stays fixed. Changing depth does not turn one method into the other. See the [detailed slice contract](../docs/spec/TERNARY_AND_SLICES.en.md#slice-values) and [Array and depth contracts](LMX_semantics.en.md#arrays).

<a id="reflection-examples"></a>
<a id="header-receivers"></a>
### 6.4 Inspecting a value

The primary Lmx header has three fields: parent, length and storage. Ordinary methods read them; separate tables describe native implementations and optional dynamic reserve.

| Method | Result |
| --- | --- |
| `parent(S)` | Actual parent |
| `length(S)` | Current element count |
| `sys\storage(S)` | Storage address |
| `sys\native(S)` | Registered native implementation descriptor, or 0 |
| `sys\capacity(S)` | Dynamic capacity, or length when its reserve entry is absent |

All five no-argument forms select the current call's DATA, including inside control bodies. CODE needs an explicit argument. These resolved methods keep their contracts in DATA and CODE; simply storing their source forms does not execute them. Reading metadata neither compiles nor invokes native code.

`D\length` selects a user field of D, while `length()` reads the current DATA header. The method reads the value directly from the target's stored header. All lmx links to one target refer to that same header.

<a id="get-descriptor"></a>
For an ordinary Array or Structure S, `sys\descriptor(S)` returns a Structure containing the actual parent/length/storage field addresses, with types `Lmx **`, `size_t *`, `void **`. An omitted S selects current DATA. This result exposes the primary header, not native entries, shared type/shape information or optional reserve, and creates no secondary instance descriptor.

With d holding that result, `\(d\length) := n` writes S's length. `d\length := p` changes the pointer stored in d. The first write allocates no storage and must preserve fixed-size or dynamic-capacity invariants and written type constraints. Use resize for a consistent change of dynamic storage.

<a id="get-type-descriptor"></a>
### 6.5 Inspecting a type

`typeof` and `sys\typeof` return TypeRef. When descriptor receives a canonical TYPE Structure, its contract returns that same immutable description:

```lmx
@: savedType sys\typeof(obj)
@: valueFields sys\descriptor(obj)
@: typeInfo sys\descriptor(savedType)
@: currentTypeInfo sys\descriptor(sys\typeof(obj))
@: primitiveTypeInfo sys\descriptor(int)
```

For ordinary obj, valueFields contains its header-field addresses. TypeInfo and currentTypeInfo retain the identity of its canonical type description. The description exposes primitive or element storage, rank, written axis constraints and compatibility relationships.

The contract follows the system TYPE identity, not a user's field names, capitalization or apparent layout. An arbitrary integer is not a TypeRef, and a user Structure resembling a type description does not automatically enter this branch. Unspecified axes remain unspecified.

When an Array requirement is consumed as TYPE during compilation or execution of an affected call, normalization obtains its canonical description, including the target TYPE behind `@[]int`. Merely storing the written requirement neither normalizes it nor evaluates dimension expressions. Consuming only the pointer requirement or inspecting its TYPE does not construct a target Array or execute a value initializer. Pointer depth and Array rank can be any admitted finite values.

Reserve and admitted resize preserve an Array's type, so fresh and saved queries agree. Rebinding a pointer or replacing a graph value can select another value for a fresh query without altering a saved description. Address and reference-place queries follow their own contracts rather than a universal recursive dereference rule. System TYPE Structures have a finite bootstrapped meta-description. Thus `typeof(typeof(obj))` follows ordinary graph links and permitted cycles without an infinite tower of allocations.

<a id="system-indexof"></a>
### 6.6 An index, an occurrence and a name

`sys\indexof(field parent)` returns the physical index of the unique immediate occurrence of that reference. No occurrence or several occurrences is an error. `sys\indexof(field index parent)` first selects the zero-based occurrence number.

If one reference appears at physical positions 2 and 5, occurrence 1 gives physical index 5. Both forms require parent explicitly; there is no zero-argument form. Lookup uses reference identity, not equal names or primitive values, and follows no nested links. Structure and a raw pointer Array use the same immediate-element access; no additional reverse-index table is required.

A system method can obtain a name from a known address. Reverse lookup needs a scope and, for repeated names, an occurrence choice. During compilation, the graph's occurrences are catalogued in a database, where name search returns all matches. `sys\name(NAME)` remains the separate operation that returns the written identifier token.

The store `struct[5] := @newField` changes the selected element while retaining the target Structure's parent. `sys\changeParent(Struct, Parent)` changes only that parent. The method `moveField` performs the move, updating placement and parent while preserving an existing name. Moving an already named Structure requires no new name registration. Establishing a new address-to-name association is a separate kernel operation.

<a id="data-name-and-explicit-path"></a>
### 6.7 Visibility does not replace a parent

A modifier can keep a declaration visible while remaining a physical node. This fragment illustrates why finding a name and choosing the target's DATA are separate steps:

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
```

Call's DATA is D, whose return description is int. Inner's actual parent is the const record, which has no result description. Consequently the result-consuming `Inner()` is rejected before Inner executes. Bare-name visibility does not make D its parent.

Replace only D's declaration:

```lmx
@: D (
    return: int
    Inner(return: 7)
    Call(return: Inner())
)
```

Now Inner is a direct child of D. With the same subsequent declaration and assignment, it returns 7 and a becomes 7. The difference is the actual parent and its result description.

For the const version, with D resolving to the original Structure:

| Selection inside Call | Outcome |
| --- | --- |
| `Inner()` | Finds Inner; result admission fails at its const parent |
| `D\Inner()` | Field selection fails: D has no direct Inner field |
| `D\const\Inner()` | Finds the same Inner; result admission fails |
| A pointer to that Inner, or `call(@D\const\Inner)` | Keeps the same parent and the same failed result contract |

A result-consuming call from the program root follows the same rule. Two pointers to one Inner address use the same DATA, however they obtained the address. The two-argument call supplies actuals without substituting a parent.

A Structure declaration already binds its name permanently in the frame. When an explicit `D\const\Inner` path accesses the graph, frame modifiers do not apply. Each step selects a physical field, and writes obey the selected slot's ordinary type and storage rules. A value's own immutable protection still applies. Lexical visibility does not turn a nested field into a direct physical child. A named graph write retains the selected place's type. A physical storage write replaces the address in its selected slot under that execution mode's Array checks, rather than transferring the old target record's type to a replacement.

<a id="guide-composition"></a>
<a id="composition-examples"></a>
## 7. Composing values and methods

A Structure's slots hold addresses. Copying those slots shares their targets; copying the used graph can create independent state. The choice becomes visible when one of the values changes.

<a id="field-streams"></a>
### 7.1 Copying slots

Copy receives one whole source, conventionally through `@Source`. It contributes the stored addresses to distinct receiving slots without duplicating the addressed records or changing their parents. Here the pointer declaration explicitly consumes the copy result into a new group:

```lmx
Source:
    int: x 5
    int: y 8

@: destination (copy(@Source))

[]@: sourceSlots @Source
[]@: destinationSlots destination
```

Initially the corresponding slots hold the same addresses. `destinationSlots[0] := sourceSlots[1]` changes destination slot 0 to address Source's y record. Its slot name remains x, while Source slot 0 is unchanged. A later named write `destination\x := 9` therefore changes the shared record also read as Source's y.

The names belong to the owning slots, not to a primitive record merely shared through those slots. The declaration obtains the new group explicitly. Merely storing `Destination: copy(@Source)` as data would keep the written copy form; reading that source path would not execute it or replace it with a result.

<a id="stream-grouping"></a>
A source argument follows the ordinary grouping contract. `@Source` is one whole pointer; a nonoperator lmx preserves its group boundary, including after computation. The method determines how to read the source's fields. A raw `[]@` is not implicitly narrowed to lmx. Copy requires one source, merge at least two and import at least one; grouping does not change those counts.

<a id="import-selection"></a>
Import selects original root constant declarations and retains their targets and parents. Preparing or executing a call rejects a second distinct declaration of one variable at the same lexical level in its DATA or CODE, including declarations consumed from import or another received field sequence. The clean graph itself can store repeated Structures, literals and other fields; `struct\[index]field` selects an occurrence with any size_t-valued expression as index. This differs from compatible replacement of one model slot during merge.

<a id="copy-relations"></a>
A copied method pointer still calls the original target with its actual DATA owner. Putting it in another container does not reparent it or capture its activation. An explicit `sys\changeParent` changes the one existing target observed through all its aliases.

<a id="factory-result"></a>
### 7.2 Building independent results

Merge uses one source-to-clone map for the complete used graph, internal references and required lexical owners. Sharing and cycles remain sharing and cycles within the new graph. Model slots keep their order; later compatible sources replace admitted values. The source graph is unchanged.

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

Demo\run returns 30. The two merges have separate maps: first reads its own 10 and second its own 20. The later source write of 99 changes neither result. A shallow copy would retain the original records and would not establish this independence.

The methods in each result use the corresponding copied DATA owner. A group collecting the output has its own outer slots but creates neither another deep copy nor a new lexical owner for those methods.

A qualified `independent: immutable` branch can retain its original physical reference after the required preflight. Mutable callable occurrences and required lexical owners are copied; reusable native implementations remain machine references. Neither merge nor copy captures a stack frame, extends a stored stack address's lifetime or compiles code.

A returned lmx retains its group boundary; the caller obtains its value or reads its fields under the selected receiving contract. A whole pointer follows its pointer and receiving contract. `@pointerVariable` addresses that variable's cell; it does not read the target already stored there.

<a id="library-examples"></a>
<a id="general-receiver-guide"></a>
### 7.3 Working with returned values and methods

Standard methods are available through the kernel's ordinary constant namespace. Word names use lowerCamelCase; symbolic names use exact identifiers in explicit method calls. Each method receives its target's actual parent DATA and follows ordinary admission and failure handling.

A Structure provides a reference sequence through `length(S)` and `S[i]`. It can serve as a captured argument prefix or a List. Dense primitive Arrays retain their own physical element layout.

Maybe, Result and Array are distinct value families. A **Maybe** distinguishes a present result from absence; a **Result** distinguishes a successful value from a represented failure. Sharing a structural representation does not make their receiving contracts interchangeable. Capturing a whole value neither expands a nested Array nor erases a reference result.

`apply` returns a reference to a typed value record, which its caller reads according to that record's actual type. Factories such as partial, curry, flip and composition return references to ordinary callable Structures. The generated DATA keeps the precise result requirement R; returning a method reference does not change that method's result to `@`.

Trampoline also returns a typed value-record reference. For an integer final value, these alternative forms perform the same read:

```lmx
@: result trampoline(first)
int: answer \result
```

```lmx
int: answer \trampoline(first)
```

The call binds more tightly than prefix dereference: trampoline first obtains its result, then the leading backslash reads the returned typed record.

Declared failures need a covering catch or forwarding through the caller's throws. `throws: copy(@Steps\throws)` can reuse an explicit finite list without installing a handler. A generic helper whose static failure list cannot vary with every target uses **FxCallFailure**, an envelope containing the original failure name and payload. A generated wrapper preserving an exact target contract instead retains its original declared exits. The [method chapter](LMX_semantics.en.md#functional-receivers) supplies the complete contracts and required ordinary kernel interfaces.

The [functional examples](../docs/spec/patterns/09_functional_computation/README.md) show Maybe/bind, trampoline, bracket and partial application in larger programs, including comparisons with solutions in other languages.

<a id="unified-20261122"></a>
### 7.4 Selecting and combining a sequence

Assume Positive\run is an admitted predicate that accepts positive integers:

```lmx
[]int: values [1 2 3]
@: selected compress(source := values; mask := values > 1)
@: joined concat(parts := (values, values))
@: found index(items := values; accepts := Positive\run)
```

The mask selects 2 and 3; concatenation places the two sequences one after another. Index finds the first accepted position and returns it through Maybe rather than an index sentinel. Selection retains the source's dense int storage profile.

`[]: pending` constructs a dynamic untyped Array descriptor with element size `sizeof(unsigned char)`. `[]int: []` is a present empty int Array. An absent name is represented by `uninit:@[]char`; a ready name points to an existing character Array. `[]@int` and `@[]int` still distinguish pointer elements from an Array pointer. The address of a graph field is `@node\x`; the compact declaration `@(node\x)` is a different form.

### 7.5 Composing a Pattern

A **Pattern** is a value describing a match. Ordinary operands can combine smaller patterns:

```lmx
wholeMatch(utf8Text("AB-09"), ((within("A", "Z") times 2) then "-" then (asciiDigit times 2)))
```

The Pattern describes two letters from A through Z, a literal hyphen and two ASCII digits. The UTF-8 text view selects scalar positions, and wholeMatch requires the complete input. AB-09 fits that description.

Building a Pattern and matching text are separate operations. The string supplies literal input for matching. The Pattern is built with the same expression, grouping and consumption mechanisms as the earlier arithmetic and method examples. [Sequences and Patterns](../docs/spec/CORE_SEQUENCES_REGEX.en.md)

<a id="guide-messages"></a>
<a id="message-examples"></a>
## 8. Messages and program execution

A **Message** is an isolated graph with its own ownership. A letter or template can be a non-executing Message. An executing object is created as a **Thread**, also called an **L3Thread** in the runtime: a Message with a serial execution lane. Receiving a letter alone does not create another actor.

A Thread's **arena** holds the records it owns. Its work proceeds in **turns**, with at most one active turn for that owner. Different owners may work concurrently. A logical Thread need not have a dedicated operating-system thread; the platform can arrange its turns while preserving this serial order. The [Message model](LMX_semantics.en.md#messages) describes ownership and scheduling in detail.

<a id="root-entry"></a>
### 8.1 Starting the program

The program root R0 starts as an ordinary L3Thread. Its entry is procedural, with no DATA or user actuals. CODE locals and calls follow the same rules as the rest of the program.

Launch parameters configure the runtime. To pass values to a running root, a supervising parent sends it an ordinary Message. This supervision relationship is separate from a Structure's lexical parent.

A later `Example\run()` is an ordinary call made by running root code or a reached handler. Its target still uses its actual parent as DATA. An accessible direct child also gives a normal route to the root through `parent(child)`. Without such a reference, there is no universal source-level R0 self-name; zero-argument DATA queries and `node` do not provide one.

The successful version of the Inner example in [§6.7](#data-name-and-explicit-path) can report its result from root code with:

```lmx
send: exit(exit_code: a; stdout: ""; stderr: "")
return
```

Here a is 7, so the message carries exit_code 7. In the version with Inner below const, the result-consuming call fails before reaching these lines. Sending a result does not alter the earlier call's DATA or result requirement. [Root entry](LMX_semantics.en.md#source-entry-profiles)

<a id="message-conversion-context"></a>
### 8.2 Conversions belong to a Message

A receiving requirement can use the conversions available in its current Message. Delivery does not automatically import the sender's conversion context.

For example, the schematic routes `a → int` in Message A and `a → String` in Message B describe different contexts, not LMX source syntax. The same required a can therefore be interpreted through a different available route. A primitive `Foot → Meter` conversion does not by itself establish satisfies between arbitrary Structures.

Input and output conversion are separate. A call that supplies int to a double input and consumes the result as int may require both `int → double` and `double → int` in the current Message. One route does not imply the other.

<a id="post-transport"></a>
### 8.3 One request and several deliveries

Post describes a request and its reply destinations under the ordinary call and Message rules. The source Message links a reply to its request. The complete post must be bound before publication, and answer destinations must be prepared before ask is sent.

Suppose three getPixel requests are sent and each result has three answer destinations. The target executes three requests, produces three original replies and delivers those replies nine times. A failed delivery of one request does not stop the others.

The undelivered operation receives the source request's already formed arguments. A declared failure follows the covering catch. Timeout is measured from the original send: if the threshold is 500 ms and the response is observed after 512 ms, the threshold remains 500. A late reply is not automatically discarded. The [post contract](LMX_semantics.en.md#thread-message-api) specifies the request, reply and failure operations.

<a id="guide-live-program"></a>
## 9. Editing, persistence and external interfaces

A running program contains a source graph, active execution frames and compiled implementations. Each has a distinct role. The graph retains the written structures. A frame holds the current working values and bindings of a call. A native implementation executes compiled behavior for a selected callable occurrence.

An explicit graph write changes the addressed record immediately. A subsequent direct read sees that change under the ordinary alias and execution-order rules; subsequent interpretation reads the changed graph too. The write does not automatically replace values already established in an active frame. Updating compiled behavior has its own explicit compilation and turn boundary.

<a id="native-structures"></a>
<a id="binding-executors"></a>
### 9.1 One call model across execution paths

Native-to-native, native-to-interpreter, interpreter-to-native and interpreter-to-interpreter calls preserve the same selected places and observable effects. Entering a call requires no copy of its executable body or environment.

A newly established own value can be lowered to a machine parameter T. A transparent caller binding instead carries the address of the caller's real cell; a fallback without an active owner gives an own place. An applicable retained DATA place keeps its identity. Native locals need no arena `{type value}` header merely to represent these working places. Actual input and binding contracts can require different C signatures. A known native method can call another known native method directly in C.

A transparent reference does not extend the selected place's lifetime. Yielding does not rebind it to a same-named place belonging to a new caller. Own local writes remain local, while an admitted transparent write changes the selected caller place immediately.

<a id="flush-receiver-contract"></a>
<a id="direct-access-cache"></a>

Only explicit operations change the source graph. Working values and selected namespace bindings belong to their execution context; return and turn boundaries preserve the source graph without publishing local variables. Each new evaluation of a source expression obtains the values it needs again. Admission results are used within their applicable scope. Compilation of an edited graph is requested explicitly, as described in §9.3.

The complete program is the clean graph together with its compiled binary. The graph's parent and length are actual stored values derived from source relationships, not values reconstructed at every read. R0's compiled C method holds a local pointer to its graph; interpreted execution also uses that native R0 entry. These representations preserve the same root-entry contract.

<a id="admission-stages"></a>
### 9.2 Checking without running the application

When compiling an affected call, static analysis can establish an interface match from known descriptions. It does not execute the candidate body, its initializers or test merely to discover those descriptions. Checks that depend on a reached value remain part of the receiving operation.

| Stage or path | Admission behavior |
| --- | --- |
| Compilation of an affected call with a known candidate | Checks the applicable interface without executing the candidate, initializers or test |
| Reached interpreted call | Invokes standard satisfies, including the checks required at that receiving site |
| Prepared native call | Reuses an established match within its scope and retains required actual-value checks |
| Explicit satisfies | Executes the written operation in native and interpreted code |
| A required check returns 0 | Stops that admission immediately; later checks do not execute |

For transfers and operations on dynamic values, the interpreter in both profiles and native L3 use the same checked sys method wrapper with satisfies and throws. Native L2 calls the method core without that wrapper and uses the actual value tag. Required value conversions still follow their contracts. A known interface match does not remove a value-dependent requirement or cause every unrelated store to rerun all tests.

The kernel keeps a separate table of completed, directed TYPE-pair checks. A completed check for stable full requirements can be reused under the same applicable type and conversion context, including between calls. This table is not a saved concrete field map and does not replace range, value, lifetime or access checks. A recursive pair still being checked is not a completed positive result.

### 9.3 Compiling a changed graph

`sys\check`, `sys\checkL3` and `sys\translate` execute neither application code nor test. `sys\compile(S)` performs a larger operation:

1. Build the clean graph by grammar and check the calls affected by the compilation.
2. Translate it to L1/C, the intermediate representation used for native compilation.
3. Run the required build/test phase by interpretation on the graph being accepted.
4. After success, compile and link machine code, register the result and return diagnostics.

The interpreted build/test phase follows the ordinary contracts of its reached methods. A checker can call a candidate. This phase neither starts S's application entry nor recursively runs every test found in nested DATA. If a check fails, machine compilation stops; effects of code already executed are not rolled back. A test needing isolation must request its own copy.

<a id="native-merge"></a>
### 9.4 Selecting the new implementation

Native implementation descriptors live in an arena table keyed by Structure address. Compilation adds no native field to the Structure. A named signature description creates no entry in that table.

Copy and merge may retain permitted reusable machine references, but do not implicitly compile an implementation or register a new call-table binding. Explicit compilation or restoration supplies that binding. A shared machine address also does not replace a callable occurrence's own lexical links and DATA owner.

Graph writes do not clear an existing native descriptor or trigger hidden change tracking. If native A calls B directly, updating the call requires compiling the unit containing the relevant caller and callee code. Recompiling B alone does not guarantee that A's direct call changes.

`sys\endturn()` exits through registered finally blocks to the normal turn boundary. Catch does not intercept it, and execution does not return to that call site. It does not itself finish the Message or Thread, compile code or publish locals.

Successful explicit compilation followed by the boundary guarantees the updated implementation at the next entry. Before that boundary, the point at which updated machine code becomes active is unspecified. This qualification concerns executable implementation selection; explicit graph reads and subsequent interpretation already observe graph writes. [Compilation and turn boundary](LMX_semantics.en.md#explicit-compilation)

### 9.5 Saving state and finding source fields

`sys\toLmx(Thread)` saves the selected Thread and the serializable contents of its arena tables, including native and call tables. On a same-platform restart, saved module and entry identifiers allow ready binaries to be reused without translation. The operation does not silently add those tables to an arbitrary Structure. R0 is one possible saved Thread, not the only persistent root.

Names can repeat, so a text query needs a scope and, when necessary, an occurrence choice. Compilation catalogues graph occurrences in the database; a name search can return every matching occurrence. A known address instead permits a direct name query, as described in [§6.6](#system-indexof). The catalogue does not turn names into globally unique addresses.

The kernel itself is written in LMX. Its methods are available through ordinary graph paths. The isolation boundary is the Message: access to another owner's mutable graph follows the message-exchange rules.

<a id="tables-and-registries"></a>
### 9.6 Explicit tables and shared language interfaces

A Table holds data for a consuming method, such as the spelling `u8 → "uint8_t"` or the implementation key `plus[decimal][int] → decimal_int_add`. The consuming method gives these entries their meaning. Its profile defines source precedence, conflict handling and the missing-cell marker.

Source processing also has a shared interface. One main LMX parser contains the square-bracket subparser. For expressions and `{...}` regions, that subparser calls the main parser and resumes from its returned position. Every expression consumer then uses one shared semantic grouper; backend emission and actual preparation consume its result. These common stages preserve the grouping and argument contracts across execution paths. [Parser and grouper](../docs/spec/EXPRESSION_ALGORITHM.md#single-parser-and-grouper)

For the full language contracts, continue with [semantics](LMX_semantics.en.md). The [grammar](LMX_grammar.en.md) gives the source forms, and the [comparative pattern examples](patterns.en.md) apply them in larger programs.

# Lingvamyxa (LMX): semantics through examples

What happens when you read `f(5)`? In data you can store the form intact. In a program body it calls a method named `f`. To follow `5` all the way to the result, start with where a value lives and how to refer to it.

In LMX a **Structure** collects fields in a specified order. Each field can hold a value or a reference to another Structure. The linked Structures form a graph. The parser builds it from text according to the [grammar](LMX_grammar.en.md).

A **method** determines how to use each argument. It may need the number itself, a variable name or an entire form for later execution. This distinction will help us pass arrays, combine methods and change a running program. See [semantics](LMX_semantics.en.md) for the full rules.

LMX has two source profiles. **L2** includes low-level machine operations and direct address access. **L3** provides higher-level operations with checked contracts. Either profile can be interpreted or compiled to native machine code.

## Contents

1. [Values and relationships](#guide-values)
2. [Writing a Structure](#guide-forms)
3. [From a written form to a computation](#guide-consumption)
4. [Methods, arguments and results](#guide-calls)
5. [`satisfies`, names and control](#guide-contracts)
6. [Addresses, Arrays and graph fields](#guide-storage)
7. [Composing values and methods](#guide-composition)
8. [Messages and program execution](#guide-messages)
9. [Editing, persistence and external interfaces](#guide-live-program)

<a id="guide-values"></a>
## 1. Values and relationships

An integer such as 5 is a primitive value. A Structure groups fields in a definite order. An [**Array**](reading/arrays-lists.en.md#reading-content) stores elements under one type requirement, such as integers or pointers. A reference points to an existing value without copying its contents.

Two distinct cells can hold the same number. Two references can point to the same Structure. To check the [identity](LMX_semantics.en.md#identity) of that Structure, change a field through one reference and read it through the other. The [`copy` and `merge` examples](#guide-composition) use this test to find out which data are still shared.

<a id="declarations-and-values"></a>
<a id="receiver-arities"></a>
### 1.1 Single declarations and variable groups

```lmx
x :int 5
int:
    α := 1, β := 2
```

The first record declares one place x. The second keeps two variables in an int type group. In the graph, x is a direct named field, while int is a dense `[2]int` whose α and β names come from the common `address → name` table. During execution, the group names are visible to the frame under the ordinary rules.

The Greek letters here are ordinary names: code admits those that have no Latin look-alike ([grammar, 1.2](LMX_grammar.en.md#identifiers)).

```lmx
Counter:
    current :int 0
    limit :int 12
```

A [single declaration](LMX_semantics.en.md#colon-declares) exposes a field directly by name, as in `Counter\current` or `Counter\limit`. A group brings together two or more variables. In `int: a b c := 1` only `c` gets the default 1. The usual [binding rules](LMX_semantics.en.md#binding-autofill) apply to `a` and `b`.

An explicit argument overrides its own default. A call fails if a [required place](LMX_semantics.en.md#required-receiver) remains unfilled.

```lmx
Model:
    value :int 5
Holder:
    Model: value
    model :@Model @Model
```

`Model: value` inside Holder declares an ordinary Structure containing the written content, not a variable of type Model. Variable model is a typed pointer. Primitive and computed types have declaration operators; an ordinary user Structure does not acquire such an operator merely by existing. CODE admits the same single form `local :int 5`.

<a id="absent-or-zero"></a>
### 1.2 Presence, absence and zero

We will write a value's internal record as `{type value}`. Here `type` is a [**TypeRef**](LMX_semantics.en.md#type-reference-layout), a reference to a type description, and `value` is the value's bytes. The braces show the record layout, not source syntax.

Compare two declarations inside Structure `S`.

| Source form | Graph representation |
| --- | --- |
| `value :int 5` | Field `value` holds the ready record `{int 5}` |
| `value :int other` | The source computation is retained for field `value` |

A single declaration exposes its field directly: `S\value`, with no int level. An explicitly written group `int: a := 1, b := 2` keeps its head on the path and stores a dense Array of values. Namespace traversal sees variables through declaration groups and modifiers.

Suppose `S` contains `x :int`. The field has a type, but its source record reserves no space for the number. When a method runs, `x` can acquire a working place and a value.

Now try `S\x := 5`. The path leads straight to the source field, which has no storage for the value. The write fails. This is why we distinguish a declaration in the graph from the place used during a call.

If S instead contains `x :int -1`, the number's bytes are already present in `value`. An admissible `S\x := 0` writes zero there while retaining the declared type. An omitted initial value and an explicit zero therefore produce different graph records.

Pointers make the same distinction. These are independent declarations:

```lmx
ptr :@
ptr :@ 0
ptr :@ @myModel
ptr :@Model @myModel
```

The first has no initial address. The second has an explicit null address. The third points to the existing Structure myModel; the last uses the same target with the additional Model requirement. An absent pointer value differs from an explicitly stored null address.

![The first declaration supplies no initial address, the second supplies zero, the third the address of myModel.](figures/LMX_semantics_guide-zero.en.svg)

An **Array descriptor** describes an instance and its storage. It appears under ordinary place filling; a supplied actual skips its own default, and a computed type is evaluated in the current frame. A missing required value source is an error. An explicitly empty Array is a value with a descriptor. [Array storage](LMX_semantics.en.md#arrays).

<a id="links-and-arrays"></a>
### 1.3 Structures, pointers to them and element storage

Every LMX Structure is represented by an Array; the type `lmx` means a pointer to any Structure. Its value is that Structure's address. Suppose Model names an existing Structure:

```lmx
ptr :lmx @Model
```

ptr stores Model's address. The parent, length and storage it reaches are Model's own: nothing is copied. §6.1 explains the address of a variable and the address of a Structure.

Ordinary Arrays store their declared elements directly:

| Array requirement | Stored elements |
| --- | --- |
| `[]int` | Values of type int |
| `[]@` | Raw void-pointer addresses |
| `[]lmx` | Pointers to Structures |
| `[]` without an element type | Storage with implied element size `sizeof(unsigned char)`, one C byte |

Arbitrary flat data can be copied into untyped `[]` bytewise. Its storage unit is one C byte. Length and allocation follow the ordinary Array rules.

When does this matter? When reading a [binary message](reading/binary-messages.en.md#reading-example-binary-messages-read), the bytes arrive first. The [message format](operators/document-binary.en.md#purpose-trees) tells you which bytes make up a number and where the next field begins.

Where an array of addresses `[]@` is required, a value of type `lmx` can provide its Structure's storage. This compatibility is directional: an arbitrary `[]@` does not by itself guarantee the layout of an lmx Structure. The use of lmx in expressions follows after the source forms.

Why does the pen need a heading field? Try [the two starting moves (in Russian)](textbook/textbook.ru.md#pen-state). The arrows end up at the same point. A further move sends them in different directions.

<a id="guide-forms"></a>
<a id="source-and-execution"></a>
## 2. Writing a Structure

Field order is part of a Structure, including the order of repeated names. In a data description, this source gives Point two integer fields:

```lmx
Point:
    x :int 2
    y :int 3
```

The path [`Point\x`](LMX_grammar.en.md#field-paths-and-updates) selects x. A nested Structure also has an actual [**parent**](LMX_semantics.en.md#parent-receiver) link describing its lexical placement. Other references may reach that Structure without changing its parent. This distinction will determine the data used when a Structure is called.

![In Point, x has value 2 and precedes y with value 3.](figures/LMX_semantics_guide-point.en.svg)

### 2.1 A Structure's name and contents

In `head: contents`, the **head** names the Structure and the contents follow the colon. For example, `f(1)` is a Structure named f containing one value, 1. Grammar retains that Structure without marking it as a call or declaration. In the role of executable code (**CODE**), it calls method f; when read as data, it remains Structure f.

These three forms write one Structure named `Record`, with a single int field `count` initialized to 3.

```lmx
Record(count :int 3)
```

```lmx
Record: count :int 3
```

```lmx
Record:
    count :int 3
```

The colon after `Record` separates the head from its body. The attached form `:int` declares the type of field `count`.

An **occurrence** is one element at a particular position; two occurrences can refer to the same value. Thus Structure `f(a b)` contains two fields, a and b, while `f((a b))` contains one field: a group holding a and b. When called in CODE, the first form supplies two arguments, while the second supplies one group. Whether the group's contents are evaluated or read as data depends on the receiving method.

In a short line form `head: ...`, a semicolon ends that form. In a block or bracketed body with no open short form, `;` divides the contents into unnamed Structures. Thus `(1; 2)` and the body of `f(1; 2)` contain two groups, `(1)` and `(2)`. Ordinary argument lists can use `f(1, 2)` or `f(1 2)`.

### 2.2 Names and text

For names without backticks, the [spelling rules](LMX_grammar.en.md#identifiers) differ between data and executable code. Backtick-quoted names may contain any characters except the zero byte (NUL) in both contexts.

Backticks belong to an exact name, so `x` and `` `x` `` differ. The double quotes in `"x"` mark text.

Compare the [byte count](reading/unicode-text.en.md#reading-example-unicode-text-bytes) and [code point count](reading/unicode-text.en.md#reading-example-unicode-text-codepoints) of `"é"`. The single code point `U+00E9` takes two bytes in UTF-8. [An alternative spelling](LMX_semantics.en.md#name-bytes-example) takes three. All bytes matter for [name comparison](LMX_semantics.en.md#field-name-keys). [Unicode methods](operators/text-unicode.en.md#purpose-properties) can examine character properties separately.

In a method call, the **NAME** role requests the identifier itself, rather than its bound value. A string can supply a name when the method supports it. For example, `sys.priority("+")` finds the operation by the bytes of the string `+` and returns its priority. This governs argument use; grammar retains identifiers and strings as distinct kinds of data. [Querying priority](LMX_semantics.en.md#expression-priority)

<a id="graph-field-occurrences"></a>
Fields, Structures and numbers can repeat in the graph. `struct\(i)field` selects an occurrence of `field`. Each name has its own sequence starting at zero.

In this example `S` points to a Structure with four named fields. Two have the name `field` and two have the name `7` under the [rule for numbers](LMX_semantics.en.md#primitive-graph-values).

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

The first `field` and the first `7` each have number 0. The second `field` and the second `7` each have number 1. `S\(0)field` gives 10 and `S\(i)field` gives 20 for `i = 1`.

<a id="blocks-and-visibility"></a>
<a id="source-level-completion"></a>
### 2.3 Indentation and return

The parser places each form according to [indentation and block boundaries](LMX_grammar.en.md#levels). Returning to an established level closes every intervening block in both DATA and CODE. A closing word or fence is optional.

To see when `return` runs, compare its indentation with `if` and `else`. If all three are at the same level in a method body, they are siblings. Either branch can lead to the return.

In DATA, `return` describes a method’s result; in CODE, it returns a result from the executing method. The following example places these two uses at different levels:

```lmx
SquareData:
    x :int
    return: int
    square:
        return: x * x
```

The outer `return: int` specifies square’s result type; the inner `return: x * x` returns the square of x. A headed form in CODE calls a method. A return following that call at the same body level returns from the method containing the call.

![DATA describes an integer result. The CODE of square obtains its value from x * x.](figures/LMX_semantics_guide-return.en.svg)

`end` is an ordinary source occurrence; its optional closing meaning is handled semantically. A fence of 3–80 dashes remains an explicit boundary. Blank lines, paired delimiters and protected text retain their own structural rules. See the [complete positive example](LMX_semantics.en.md#completion-semantics) and [parser boundary](LMX_grammar.en.md#parser-semantic-boundary).

<a id="blank-line-blocks"></a>
### 2.4 A blank line closes open blocks

One [blank line](LMX_grammar.en.md#blank-line-boundary) between two line breaks closes every open ordinary block of the document, just like `---` at level 0. Its own indentation is immaterial. Inside a literal or raw comment the line remains part of the content.

Here the blank line ends both `Child` and `First`.

```lmx
First:
    Child:
        value :int 1

Second:
    value :int 2
```

First and Second are siblings. Indenting a line after the blank cannot resume Child's closed body. Keep the lines of a continuing block consecutive.

![Child belongs to First. After a blank line, Second starts at the same level as First.](figures/LMX_semantics_guide-blocks.en.svg)

A blank line only closes the written blocks; it creates no field or group. A line with a comment or level dots contains source text and is therefore not blank.

In **Mix** markup, named spans of text can overlap. The [grammar's Mix chapter](LMX_grammar.en.md#mix) explains its notation. Block boundaries within that markup are determined in its local document.

Parentheses and square brackets still require their matching closers: a blank line with an unclosed internal `(` or `[` is an error. Inside Mix it closes the local document's blocks, while the enclosing `}` retains its role. End of file also finishes the last ordinary block; no separate closing line is needed. [Structural boundaries and nesting levels](LMX_grammar.en.md#levels)

<a id="guide-consumption"></a>
<a id="graph-records-and-execution"></a>
## 3. From a written form to a computation

An expression (**Expression**) is an ordinary LMX Structure used to obtain a value or perform operations. The [grammar](LMX_grammar.en.md#expression) describes its four structural written forms.

Within an expression, parentheses, short form and block form are **fully equivalent**: they group the same contents. Square brackets hold Array operations in the same structural LMX representation; their contents recursively admit every written form, including nested square brackets.

The graph retains the Structure’s contents and boundaries; writing `2 + 3` does not by itself request execution. The receiving operation determines whether to evaluate that Structure or read it as data. The full rules appear in [expressions and operations](LMX_semantics.en.md#assignment-inside-expression).

A method assigns each argument a role: value, place to write, name, type description or body for later execution. That role determines whether the argument is evaluated or read as data.

<a id="data-receiver-execution"></a>
### 3.1 The graph and execution

The graph stores `if`, `copy`, `merge`, `import`, modifiers and groups as ordinary Structures with all their written contents. Ordinary Structure and Array operations read and change them.

Consider two calls. The graph builder keeps them in the order in which they appear.

```lmx
mark()
y :int makeValue()
```

In executable code, `mark` runs first and `y` then receives the result of `makeValue`. If `y :int makeValue()` describes a method input, the call to `makeValue` waits until the initial value of `y` is needed. Supplying an explicit argument sets `y` directly, so there is no reason to call `makeValue`.

What changes if we write `y :int (2 * 3)`? The builder computes the product and stores `{int 6}` under the name `y`. In `send(2 * 3)` the argument has value 6 and name `6`. A free literal `0x6` keeps its own spelling `0x6`. In all three cases the [common name table](LMX_semantics.en.md#primitive-graph-values) gives the name for the value address.

What matters is where the value comes from. For numbers combined by built-in operations, the graph needs only the result. If a variable, a call or a user-defined operator is needed, the graph retains [the computation itself](LMX_semantics.en.md#primitive-declaration-is-the-element).

For `copy`, `merge` and `import` the source of the fields is explicit. If a method produces the fields, it runs when they are needed during call compilation or execution. Other nested bodies remain data.

<a id="expressions-and-effects"></a>
<a id="expression-priority"></a>
### 3.2 Grouping and evaluation

Grouping determines which occurrences form each operator's operands, using its form and priority. The operation's method then obtains what it needs—for example, a number for addition or a place for assignment. Selecting an operand does not by itself require executing it. Compare ordinary operator priority with left-to-right processing:

```lmx
int:
    normal := 2 + 3 * 4, sequential := linear(2 + 3 * 4)
```

`normal` gets 14. Multiplication yields 12, then addition adds 2. The value of `sequential` is 20 because [`linear`](LMX_semantics.en.md#expression-notation) processes this level from left to right, starting by adding 2 and 3.

`linear` preserves the grouping of nested expressions, operand roles and counts, and short-circuit rules. **Short-circuit evaluation** skips the remaining operands once the result is known.

<a id="one-branch"></a>
A [conditional expression](LMX_semantics.en.md#lazy-conditional-example) uses its test to choose one of two branches. In the next example division is valid only for a nonzero divisor.

```lmx
OneBranch:
    return: int
    run:
        n :int 0
        value :int (n = 0 ? 7 : 42 / n)
        return: value
```

`OneBranch\run()` returns **7**. With `n = 0`, the division is skipped. Setting `n` to `3` selects the right branch and yields **14**.

How should familiar symbols be read? Operations shared with C retain their relative [precedence](LMX_semantics.en.md#precedence-table) and associativity. Match the symbols by what they do. Assignment is `:=` in LMX and `=` in C. Equality uses `=` and `==` respectively.

The table also covers additional LMX operations and user operators. Assignment has the lowest precedence. Exponentiation binds more tightly than multiplication and prefix minus. Both assignment and exponentiation group from the right.

| Expression | Grouping and result |
| --- | --- |
| `2 ** 3 ** 2` | `2 ** (3 ** 2)` = 512 |
| `2 * 3 ** 2` | `2 * (3 ** 2)` = 18 |
| `2 ** 3 * 4` | `(2 ** 3) * 4` = 32 |
| `-2 ** 2` | `-(2 ** 2)` = −4 |
| `2 ** -2` | `2 ** (-2)`; the numeric method determines the admitted result |

The power priority is 131. The depth form `.(depth)**` and Array form `[**]` retain the same grouping; `**=` keeps assignment priority.

<a id="window-fits"></a>
#### Will a rectangular window fit a round screen?

In [the drawing lesson (in Russian)](textbook/textbook.ru.md#window-scale), the window measures 16 by 8 cells. The centers of the window and screen coincide. All four corners are equally far from the center, so one corner suffices. Measure distances in pixels and compare the squared distance to the corner with the squared radius.

```lmx
WindowPixel:
    return: int
    run:
        halfWidth :int (8 * 24)
        halfHeight :int (4 * 24)
        return: halfWidth * halfWidth + halfHeight * halfHeight <= 256 * 256
```

On the left of `<=`, multiplication takes precedence over addition, which takes precedence over [comparison](operators/math.en.md#base-arithmetic). At 24 pixels per cell, `192 * 192 + 96 * 96` gives `46080` and `256 * 256` gives `65536`. The call `WindowPixel\run()` returns **1**.

Replace both occurrences of `24` with `32` and the sum becomes `81920`. The window is exactly as wide as the screen diameter, but the corners fall outside the circle. The method returns **0**. [Collision detection](reading/collisions.en.md#reading-content) uses the same technique.

<a id="operand-templates"></a>
<a id="operand-values"></a>
<a id="operand-raw"></a>
### 3.3 Registered forms of one operator

A user operation is registered in `sys.operators`. Registration describes a unary or two-sided form, including the attachment side for a unary form. The translator uses the registered descriptions. An `operatorPriority` field in DATA does not make a method an operator. User operations occupy the highest expression-precedence group; address, dereference, call and path attachment retain their structural rules.

Each registration in `sys.operators` has two fields. `operation :@` holds the address of an ordinary method and `template :lmx` points to the [operator template](LMX_grammar.en.md#custom-operator-example). The template has two integer flags, `left :int` and `right :int`. A one means the operator takes an operand on that side.

| `left` | `right` | Form |
| ---: | ---: | --- |
| 0 | 1 | Prefix, before the operand |
| 1 | 0 | Suffix, after the operand |
| 1 | 1 | Binary, between operands |
| 0 | 0 | No operator defined |

One method can have several registrations. Automatic type and `depth` arguments do not occupy sides. The translator obtains registration addresses before execution. Native L2 needs no string lookup.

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

A unary operator touches its operand. Spaces separate a binary operator from its operands. Once the corresponding exact names have been registered, the `acceleration` body can be called in three ways.

| Notation | Branch taken | Result |
| --- | --- | ---: |
| `` `acceleration`8 `` | The left side is absent. Divide the right operand by 2. | 4 |
| `` 8`acceleration` `` | Double the left operand. | 16 |
| `` 8 `acceleration` 3 `` | Double the left operand. This branch has no use for the right one. | 16 |

![An eight on the right of acceleration gives 4. On the left it gives 16.](figures/LMX_semantics_guide-prefix.en.svg)

The library templates `FxOperatorTemplates\prefix`, `FxOperatorTemplates\suffix` and `FxOperatorTemplates\binary` describe these forms. `FxRegisterOperator\register(operation template)` adds a registration and returns the same method. The names are library choices. See [how `T` is supplied](LMX_semantics.en.md#expression-structure-parent-guard) and [required arguments](LMX_semantics.en.md#required-receiver) when adapting the example.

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

The first groups as `1 + 2 + (2 + 3) + 4` and yields 12; the second as `10 * (2 + 3)` and yields 50. In both cases, S's contents are evaluated within their own group. If an lmx denotes a registered operator, its form and highest precedence class from §3.3 apply.

Now put two values next to each other:

```lmx
1 + 2 + S1 S2 + 4
```

Here S1 and S2 denote data. The space between them separates two expressions: `1 + 2 + S1` yields 6, and `S2 + 4` yields 9. The other spaces in this spelling remain inside those expressions. The two results become two elements of one LMX group, `(6 9)`. This boundary also determines argument supply:

```lmx
print(1 + 2 + S + 4)
print(1 + 2 + S1 S2 + 4)
```

The first call receives one argument, 12; the second receives the two elements of its argument group, 6 and 9.

During expression evaluation the grouper removes nested wrappers containing one element. Thus `(((1)))` becomes `1` and `(((1 2 3)))` becomes `(1 2 3)`. The rule applies to any atom. An empty group or a group with several fields remains a single value. Its fields do not become adjacent arguments, and the source graph stays intact.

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

The return supplies the address of S. In `10 * Producer\make()`, make runs once, then the returned reference is used as group S: `10 * (2 + 3)` gives 50. Reading the argument descriptions does not by itself call make; here the call is needed to obtain the multiplication operand.

The address can also be supplied explicitly: `@S` supplies the address of S as one argument. [§6.1](#guide-storage) explains reading and changing values through pointers.

<a id="operand-name-priority"></a>
### 3.5 Operator spelling and one selected place

Exact identifiers name the same operations as their operator spellings. Each pair below gives alternative forms:

```lmx
α + β
`+`(α, β)

items[next()]++
`var++`(items[next()])
```

An [increment](operators/math.en.md#base-updates) adds one. Postfix `var++` returns the previous value, prefix `++var` the new one. In the operation name `var` marks the argument position.

<a id="advance-index"></a>
In `values[i++]++` one increment applies to the index and the other to the chosen element. Evaluating the index twice would select the next element on the second access.

```lmx
AdvanceIndex:
    return: int
    run:
        values :[]int [2 7]
        i :int 0
        old :int values[i++]++
        return: 100 * i + 10 * old + values[0]
```

When selecting the place, `i++` yields `0` once and advances `i` to `1`. The outer increment returns `2` and leaves `3` in `values[0]`. The call `AdvanceIndex\run()` returns **123**, one digit for each of these values.

The backtick-quoted `` `++counter` `` is a single name. Address-taking uses `@` without backticks.

`sys.name(identifier)` returns the bytes of the written identifier. For the name of a pointer variable, this is the variable’s own name. `sys.priority` returns the resolved operation’s priority without calling it.

<a id="guide-calls"></a>
<a id="calls-and-data"></a>
<a id="callable-description"></a>
<a id="call-receivers"></a>
<a id="structural-call"></a>
## 4. Methods, arguments and results

A call selects an ordinary Structure as its executable body, **CODE**. Its actual parent supplies **DATA**: the declarations of its inputs and, when present, its result. Here sum is the body and SumContext is its DATA:

```lmx
SumContext:
    int: lhs rhs
    return: int
    sum:
        return: lhs + rhs
```

Here sum is a direct child of SumContext. In executable code, `SumContext\sum(2, 3)` supplies lhs and rhs and returns 5. The `return: int` in the parent describes the result; the `return: lhs + rhs` in sum produces it.

![sum uses lhs and rhs from its parent SumContext.](figures/LMX_semantics_guide-code.en.svg)

### 4.1 The target keeps its actual parent

Let C denote the Structure to execute, and A a Structure supplying arguments. `parent(C)` denotes C's actual parent. The call forms then relate as follows:

| Form | Body executed | Explicit argument material | DATA |
| --- | --- | --- | --- |
| `call(@C)` | C | None | `parent(C)` |
| `call(@A @C)` | C | A's supplied arguments | `parent(C)` |
| `C()` | C | Empty sequence | `parent(C)` |
| `C(args)` | C | Written argument sequence | `parent(C)` |

If parent is 0, the target has no DATA. In the table, `@A` and `@C` supply known Structures as whole addresses. If a pointer variable already holds the address, its value is sufficient. The call method's parameters are named args and code, so they can be supplied explicitly:

```lmx
call(code := @C)
call(args := @A, code := @C)
```

`args` supplies input values, while the input declarations still come from C's parent. Selecting the same body by name, path or pointer retains that relationship. For example, `NewContainer: ExistingCode` merely stores a reference to an existing body, ExistingCode, whose parent remains the original Structure. Changing a parent and constructing a new graph by deep copying are separate operations.

After target selection, calls by name or pointer, `test` and converters share the same execution rules. In the DATA role a form retains its name and contents without a call.

<a id="method-pointer"></a>
Call a known method by name, for example `closed()`. When the choice changes, one pointer is enough. Suppose both `closed` and `opened` take no arguments.

```lmx
state :@ @closed
state()
state := @opened
state()
```

The first `state()` calls `closed` and the second calls `opened`. Target selection precedes argument binding. Writing `state(state)` would pass one argument. A call through a pointer keeps the method’s original parent.

Here `state` is a CODE local. Assignment changes it in the current frame. If the parent structure publishes a single field `state :@ @closed` or `state :lmx @closed`, its explicit graph path is `\state`. A type-group head belongs on the path only for a grouped declaration. A graph write leaves the value already received by a frame variable of the same name unchanged.

For a pointer variable, `@state` is the address of the variable's own place, whatever its type, `lmx` included. For a link, the mention of a Structure by its name, `@Struct` is the address of the Structure. Taking an address does not extend a lifetime.

<a id="argument-sequences"></a>
<a id="whole-arguments"></a>
### 4.2 Argument order

The call resolves one target by name or reference before filling its inputs. Same-named methods require an explicit occurrence, such as `S\(1)func()`; argument types do not choose among those declarations.

Variable declarations in the selected target's DATA specify its input places and their order. An ordinary nested Structure remains a data description; it does not by itself add an argument position.

<a id="graph-data-and-call-validation"></a>
The same declarations can be selected through a graph path and used as a call's DATA places:

```lmx
Model:
    x :int 5
    x :int 8
    return: int
    read:
        return: (1)x
```

`Model\(0)int\x` reads 5, and `Model\(1)int\x` reads 8. Both `Model\read(5,8)` and `Model\read((0)x := 5, (1)x := 8)` fill both places and return 8. `Model\read(x := 5)` is ambiguous. Supplying `(0)x := …` twice targets the same place.

![The first x holds 5 and the second 8. The expression (1)x reads the second occurrence.](figures/LMX_semantics_guide-twox.en.svg)

Once the input places are determined, arguments are matched to them in source order. Several separate occurrences must be distinguished from one group:

| Written form | Supplied material |
| --- | --- |
| `f(a b)` | Two occurrences |
| `f((a b))` | One group |
| `f()` | No actuals |
| `f(())` | One empty group |
| `f(S)`, with nonoperator lmx S | One argument S, consumed according to the input's role |
| `f(@S)` | A pointer to Structure S as one argument |
| `f(makeLmx())` | One obtained lmx result, consumed according to the input's role |

When an argument is processed as an Expression, the [grouping rules](#operand-references) apply: `f((1), (2))` supplies two arguments, 1 and 2, while `f(((1 2 3)))` supplies one group, `(1 2 3)`.

Simplifying wrappers does not override TYPE, DATA or WHOLE roles: the whole description or value is read under the input's contract. A typed Array retains its type and number of axes; a one-element Array does not become a scalar. A required computation runs once for that argument supply, and adjacent expressions retain separate positions.

<a id="two-kinds-of-receivers"></a>
The role of an argument belongs to its method:

| Role | What the method receives or obtains |
| --- | --- |
| VALUE | An obtained value |
| PLACE | A selected location for reading or writing |
| NAME | A name without reading its currently bound value |
| TYPE | A type requirement or description |
| DATA | A description inspected under a data contract |
| WHOLE | One whole value, retaining the boundary of a nested group or Array |
| Retained body or expression | The written form and the context in which to execute it |

In the CODE role, `Producer()` calls method Producer; in the DATA role it remains a Structure. A signature template is inspected as DATA. A declaration supplied as an argument is also DATA until its receiving operation executes it. An anonymous group used as a standalone CODE statement executes in place; it does not create a separate call merely by being a group.

<a id="declaration-selection"></a>
### 4.3 Positional and named supply

**Argument names are optional as long as arguments follow declaration order. Once an argument breaks that order, all remaining arguments in the call must be named.**

Suppose method `f` declares input `α` first and `β` second. All three calls supply `1` to `α` and `2` to `β`.

```lmx
f(α := 1, β := 2)
f(α := 1, 2)
f(β := 2, α := 1)
```

In the second line, `α` is in its declared position, so the next argument can go unnamed. In the third line we started with `β`, skipping `α`. Omitting the name in `f(β := 2, 1)` would therefore be an error.

<a id="named-pair"></a>
To check the mapping, choose a function whose result changes if the two digits trade places.

```lmx
DecimalPair:
    tens :int
    units :int
    return: int
    encode:
        return: 10 * tens + units

Positions:
    return: int
    run:
        return: DecimalPair\encode(units := 4, tens := 7)
```

The units digit `4` is supplied first. The second argument, `7`, gives the tens digit. Thus `Positions\run()` returns **74**. The positional form `DecimalPair\encode(7 4)` gives the same result. A call [through a signature](LMX_semantics.en.md#fn-public-labels) can use different labels.

Spaces can also separate arguments, as in `f(a := 1 b := 2)`. The `:=` operator does not open a short form.

Call checking rejects an unknown name, repeated supply of one place, an excess argument or an incompatible input type. An omitted argument differs from an explicit zero. Failure retains the selected target and argument boundaries: it does not select another target or turn several arguments into one structural argument.

<a id="selection-examples"></a>
An explicit argument establishes the selected input instead of using its initializer. A computed default that is not needed therefore remains unevaluated. Requiredness, defaults and obtaining a value from context are checked for the already selected target. A call through a typed reference passes its arguments by position: the names written in the signature take no part in it ([5.2](#fn-signature)).

When existing descriptions suffice for a check, it precedes computations that can change state. If processing needs a computed lmx, its producer runs to obtain that value, after which processing continues without repeating actions already performed.

The obtained result is processed under the rules in §3.4. Selecting a native variant chooses an implementation of the same target, not a different method declaration.

<a id="return-in-data"></a>
### 4.4 Describing and producing a result

A return description belongs to DATA. It may name a scalar requirement or describe a structured result:

```lmx
PairData:
    count :int
    return:
        int: x y
```

The return branch specifies requirements for fields x and y. Each execution of a call obtains its own result when CODE executes `return: value`. Bare `return` exits without a value; reaching the end of the body likewise leaves the call without a return value. A signature without a result description specifies a **procedure**.

<a id="data-and-local-state"></a>
<a id="retained-data-frame"></a>
### 4.5 One header and two frames

An [**activation**](LMX_semantics.en.md#retained-data-frame) is one execution of a method. Its **frame** holds working places. Its [**namespace**](LMX_semantics.en.md#declaration-visibility) binds visible names to places, values and descriptions. Each call owns its declared inputs, CODE locals, control state and result.

```lmx
Shared:
    x :int 1
    return: int
    read:
        return: x
    update:
        read(8)
        return: x
```

`Shared\update()` returns **1**. The call `read(8)` passes 8 into the input of `read`. The `x` of `update` remains 1. If `update` writes `x := 5` and calls `read()`, then `read` receives 5 from the active frame. In both cases assigning to a declared input updates only that call’s place.

A reader who knows classes will recognise the work with instances here: every call gets places of its own, as an instance gets fields of its own. The difference is that LMX has no separate class. The description is itself an object in the graph, a `prototype`, the object that others are made after: the written Structure `Shared` exists and keeps its `x :int 1`. A call makes a temporary frame after it, and the prototype itself changes only through an explicit path into the graph, such as `Shared\x := 5`.

This is why a program needs its graph for as long as it runs, compiled code included. A written Structure is an ordinary object: the frame of every call is made after it, and a store through a path into the graph changes the object itself. Most often it holds what other languages would keep as static data, and LMX programs do this everywhere. To take the graph away is to take away a part of the language.

Move `change` into a separate branch with no input `x`.

```lmx
Example:
    x :int 1
    return: int
    inner1:
        return: int
        change:
            x := 10
            return: x
    outer:
        x := 5
        inner1\change()
        return: x
```

Now `x` in `change` is a free name bound to `Example`. The active frame of `outer` supplies the place. A write updates it immediately. The result of `outer` is **10** and `Example\x` in the graph is still **1**. Adding `x :int` to `inner1` would shadow the outer declaration and bring the result of `outer` back to **5**.

An explicit actual comes first, then a value from the active frame for the same lexical declaration, then a ready value or retained initializer. If still unfilled, a place can use permitted contextual lookup. Otherwise the ordinary absence state applies. `required` checks explicit supply in this call. See [checking modes](#admission-stages).

Ownership works the same way in recursion. A call constructs an Array in its own place. Assignment to an established Array copies elements after shape checks. Pointers can keep a shared target.

Access through child branches can reach a working place in an active outer DATA. A nearer own declaration of the same name shadows it. Inactive intermediate DATA are not initialized during that lookup. Working places belong to their execution context: two independent contexts do not share them merely because they reference the same source graph, and retaining a CODE reference does not prolong a completed frame's lifetime.

<a id="call-frame-20261115"></a>
### 4.6 A written initializer and its working value

For `x :int next()` in DATA, the call retains the initializer description until x is first needed. It then obtains the value and keeps it in that activation's place. Further reads use its current value. Reexecuting that same source declaration can perform the computation again; reading x alone does not.

For `fptr :@ getFuncPtr()`, an explicit `fptr("hello world")` first obtains the pointer if needed and then calls its target. Obtaining the pointer itself does not call the referent.

A direct graph path reads the source record. If D contains `field :int getValue()`, the original computation is retained at the singleton field `D\field`. Accordingly, `@(D\field)` addresses that record; a singleton declaration has no intervening int field. For the working variable x above, `@x` instead obtains its value if needed and addresses its working cell. A primitive declaration with a ready value already stores the typed value itself.

Input declarations are found according to the rules of DATA, CODE and modifiers. Lookup visits the locations prescribed by those rules, rather than traversing every nested branch and reference. If import, copy or merge supplies the needed fields, the namespace obtains them from explicit sources. The method's description remains in the source graph.

An already selected working value or initializer description is retained even if its source field is later replaced. If the working value is a reference, its target may still be shared with the graph: retaining a reference does not create a deep copy.

Writing a local of the current call changes only that place. Writing through an admissible reference to a caller place or an explicit graph path immediately changes the corresponding cell under its type and storage rules.

In executable CODE, a nested user form is applied as a call rather than declaring a new nested method. A free name in a lexically nested call may access an already reached local of the active owner without `context`. An own declaration in the callee shadows it.

Explicit values, references and retained bodies preserve the context prescribed by their contracts; no hidden snapshot of all locals is created, and a retained stack address is valid only for its place's lifetime.

<a id="working-value-example"></a>
#### Example: a working variable and its source record

Compare reading local from the current frame with reading its initial value through an explicit graph path:

```lmx
CodeGraph:
    return: int
    readSource:
        return: CodeGraph\run\(0)int\local
    run:
        local :int 5
        local := 9
        sourceValue :int readSource()
        return: local * 10 + sourceValue
```

`CodeGraph\run()` returns `95`. The assignment changes the working `local` place to `9`. The explicit path in `readSource` reads the value `5` recorded in the graph, so the calculation gives `9 * 10 + 5`. The next call to `run` starts from the initializer `5` again.

![The local variable holds 9. Reading the source graph still yields 5.](figures/LMX_semantics_guide-local.en.svg)

### 4.7 An assignment result as an argument

Assignment evaluates its entire right-hand side, performs the write and returns the written value to the enclosing expression. In the following examples, v names an input place of method f:

| Expression | Effect on v | Value supplied to f |
| --- | --- | --- |
| `f(1 + (v := 2) + 3)` | v becomes 2 | 6 |
| `f(1 + v := read_once() + 3)`, with read_once returning 4 | v becomes 7 | 8 |

Within f's argument, v selects that call's input. The assignments in the table therefore change its working place, rather than a caller local of the same name or the source DATA declaration. The outer expression remains one actual argument and uses the result of that particular assignment. In the last row, read_once is called once.

`f(v := 2 + 3, 6)` has two actuals: the comma makes the boundary after the assignment Expression explicit. This is admitted when v is the current first input position; selecting v out of order would require the next actual to be named. Ordinary `v := v + 1` reads the current v on its right side and performs one increment.

<a id="guide-contracts"></a>
<a id="callable-contracts"></a>
## 5. `satisfies`, names and control

How can we tell whether a method can handle a record supplied by another program? Start with what the method will do with it. The **Consumer** is the expression that uses the supplied value. Its accesses tell `satisfies` which fields to check at each nesting level it explicitly reaches.

The [actor’s conversion table](#message-conversion-context) determines primitive compatibility. Once fields and types have been checked, a specified [`test`](LMX_semantics.en.md#graph-tests) can call the method and examine its behavior.

A **cache** keeps the result for subsequent checks, including results obtained by the compiler. In compiled L2, only an explicit request by the program can invoke `satisfies` at run time. The interpreter and compiled L3 observe the [limit on automatic checks](LMX_semantics.en.md#automatic-check-limit). See [checks by execution mode](#admission-stages).

<a id="callable-admission"></a>
### 5.1 Checking the fields in use

Reading `x` requires a compatible `x` field. The path `x\y` also requires a `y` inside `x`. Calling `lookup` requires a method with compatible inputs and result.

In the [coordinate example](LMX_semantics.en.md#satisfies-structural-model-example), `x` comes first in the model and third in the supplied record. The call `satisfies(candidate, requirement, Consumer)` matches fields by name. Writing through `view\x` changes the third field of the supplied record.

**Checking a call.** Consider two separate implementations of `f`. One declares `(int: x y := 5)`, the other only `(x :int)`. Both accept `f(1)`, with the first taking the [default value](operators/call.en.md#operator-default) for `y`. The call `f(x := 1, y := 25)` requires the first implementation. The target is [selected before checking](LMX_semantics.en.md#named-actuals), so a failure when calling the second does not redirect the call to the first.

**Checking an Array.** A `[2][3]int` Array satisfies the flat requirement `[]int`. On that input, `length(a)` is `6`. The check preserves the actual type. [Array assignment](LMX_semantics.en.md#array-copy-reference-example) copies elements under the destination’s shape and storage rules. Passing a pointer gives a second path to the same data. This second path is an **alias**.

A **TypeRef** is a [reference to a type description](LMX_semantics.en.md#type-reference-layout). A constant type shares one description. For a computed type, the source form is retained and each frame execution obtains a local description. Equal TypeRefs identify the same type. Different TypeRefs can also meet the same requirement. The current Array length, [reserved capacity](reading/memory.en.md#reading-example-memory-capacity) and initializer row layout leave the type unchanged.

<a id="fn-signature"></a>
### 5.2 Describing a callable interface

`Name :: DATA` gives a signature a constant name. Here Name is the name being declared, and DATA is one complete description of inputs and result. Its requirements are read without executing initializers. This creates a call-interface description; the executable body is defined separately:

```lmx
SumSignature :: (int: α β; return: int)

SumContext:
    int: lhs rhs
    return: int
    sum:
        return: lhs + rhs

sumPtr :@SumSignature @(SumContext\sum)
```

In the declaration of sumPtr, `@SumSignature` checks the already selected method sum for two int inputs and an int result. The method's own data remain in SumContext. The signature matches complete requirements by position, so its names α and β can differ from lhs and rhs:

```lmx
sumPtr(2 3)
SumContext\sum(rhs := 3, lhs := 2)
```

Both calls return 5. Through sumPtr the arguments go by position: 2 to lhs, 3 to rhs. The names α and β of the signature take no part in the call, and lhs and rhs are not names for calls through sumPtr.

Order is significant even when names match:

```lmx
SelectSignature :: (count :int; text :[]char; return: int)
```

A method with an int input followed by a character array can match SelectSignature under different parameter names. Reversing those types no longer matches the signature, although a direct named call could supply values in a different order.

An optional input or a computed-type input `x :type(sample)` occupies its ordinary position. CODE locals, external bindings and internal native parameters do not become signature inputs.

A signature matches input and result types by position. Defaults, required, throws and value sources belong to the selected method. A template default is neither compared as a value nor substituted for the method's default. A structural input is checked for the named fields in use.

The distinction from a structural model is visible here:

```lmx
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
```

PrioritySignature requires one character-array input and an int result, so lookup satisfies it. In `priorityCall(name := "+")`, name denotes the query position. But if Consumer accesses a Structure field named name, query cannot replace it: that required name is checked. The method's DATA remains PriorityProvider in both cases.

`PairSignature :: @PairData` uses the description from §4.4: count becomes an input, and the return branch describes the composite result. Only PairData's immediate declarations are read; their initializers are not executed, and nested Structures do not recursively become additional inputs.

In the SumSignature declaration above, all declarations to the right of `::` are enclosed in one group. The operation receives that whole group and then reads its fields as a DATA description. A description can also be computed by an explicit call: that producer executes under ordinary CODE rules, after which the resulting template's fields are read as data with their initializers retained.

### 5.3 Type-token signatures

The arrow `->` builds a signature from a sequence of types: the last specifies the result, and the preceding types specify inputs. As a binary operation, it accepts one right argument, so several types on the right are combined in a group:

```lmx
f :: (int -> (int int))
fFlat :: int -> (int int)
f3 :: int -> (int int int)
fNested :: int -> (int -> int)
f0 :: (return: int)
```

In the first two forms, the sequence contains three int types: two inputs and a result. In f3, three inputs precede the result. fNested has one int input and returns a method with signature `int -> int`. That nested signature counts as one complete type. f0 describes only a result, so it has no inputs.

The arrow can also be called by its exact name: `` `->`(tokens := (int int int)) `` supplies one tokens sequence with two int inputs and an int result. The last type always describes the result. A signature with no inputs is therefore written `` `->`(tokens := (int)) ``; an empty sequence would not suffice.

The priority of `::` equals assignment priority, while the arrow has addition priority. The arrow signature therefore forms first in fFlat, allowing the outer parentheses to be omitted. A DATA template supplies the same kind of requirements: `x :int f()` contributes int without calling f, and an ordinary nested Structure adds no input. Names and defaults are not part of signature identity.

Both signature descriptions—DATA and type sequences—use the same positional compatibility rule. It applies to storage, argument supply, return, satisfies, signature inspection and constructing **adapters**, methods that arrange a call to another target, for example by binding some arguments in advance.

A compatible method retains its ordinary calling behavior; signature names denote its input positions. [Signature forms](LMX_semantics.en.md#fn-forms-equivalent)

<a id="removed-builtins"></a>
<a id="shadowing-levels"></a>
### 5.4 Lexical names and nested places

Without special permission, a name is resolved **lexically**, following the written nesting of declarations. A declaration is visible from its position onward in the same scope and nested scopes. An earlier bare name cannot see a later declaration. An explicit path from an already accessible Structure can still refer to a later field or form a cycle, because that path selects graph fields directly.

A nested block can declare a variable with the same name. The inner declaration is visible inside the block. On leaving it, the outer declaration becomes visible again. This is called **shadowing**.

A block may contain multiple declarations of one name. If several occurrences are visible, the reference needs `(i)` even inside a frame expression. For example, `b := (1)a` reads the second `a`. With DATA `i :float` and CODE `i :int 5`, the frame has two places named `i` with different types. `(1)i` gives 5. A bare `i` remains ambiguous even with an expected TYPE. A later loop iteration executes the same source declaration. [Two DATA inputs](#graph-data-and-call-validation).

During execution, a path starting with `\` begins in the lexical scope above the selected method. The form `\` without a field refers to the scope itself. This starting point stays fixed throughout the activation, including control bodies. The path `D\x` addresses the explicitly named graph object D. [§5.5](#context-binding) describes access to the caller's context.

`const` protects the declaration's established binding in the working frame; its written wrapper remains a separate physical graph node. `immutable` restricts changes to the selected object itself. Obtaining the value through another binding retains these restrictions.

<a id="inline-declaration-control"></a>
A new own place with no available source—for example, `missing :int` when missing has no applicable lexical DATA or permitted contextual source—retains the distinct `uninit:int` type. Ordinary type admission rejects its consumption as int.

An omitted source-graph initializer does not itself cancel binding to an initialized active lexical place: the [frame-value example](../docs/spec/examples/dynamic_binding/008_frame_value_binding.lm3) is called without an explicit actual.

<a id="nested-local-example"></a>
#### Example: a separate value in a nested block

A nested declaration of x allows it to change inside if while preserving the outer x:

```lmx
Worker:
    return: int
    work:
        x :int 5
        if: x = 5
            x :int 9
            x := x + 1
        end: if
        return: x
```

`Worker\work()` returns `5`. The condition reads the outer `x`. The declaration inside `if` creates a separate place initialized to `9`, and the next line changes it to `10`. After `end: if`, the outer `x` is visible again and still holds `5`.

<a id="binding-places"></a>
<a id="dynamic-binding"></a>
<a id="context-binding"></a>
### 5.5 Accessing the caller's context

Use `context` to accept a value from the caller. Each declaration specifies a type.

```lmx
T :lmx
context: count :int
context: x :T
```

The type of `count` is always `int`. The type of `x` comes from `T`. In DATA these are separate inputs. In CODE the declarations introduce locals. For a computed type alone, write `x :T`.

In the graph `S\context\count` goes through both heads. Reading requires `context` on the receiving declaration. Writing directly into the caller’s place also requires `context` on the source and ordinary write permission. Filling an input keeps that place in the receiving frame.

<a id="binding-autofill"></a>
#### Own input or local

A free name can refer to the active lexical owner’s place even when the graph record is empty. A declared input has its own place. An explicit actual takes precedence over an outer frame value and the default.

Only when there is no such source can `context` take a value from the caller. A deferred initializer still counts as a source. If no source exists, the place stays empty or the name remains unresolved.

After filling, the place belongs to the receiver. Subsequent writes modify that place. A caller variable of the same name does not replace an explicit argument or established source. The `required` and `satisfies` rules still apply according to the [execution mode](#admission-stages). Reading from an active lexical DATA frame needs no modifier. The `context` modifier permits an additional search in the caller’s namespace.

A caller variable initially declared without a value may acquire one in its working frame and then pass it explicitly or through admitted binding. Its original source record remains uninitialized; that source payload has not been created by the local assignment.

<a id="required-explicit-actual"></a>
#### An explicit argument on every call

`required` demands explicit supply in this call. A value from another frame, an initializer, a binding or an assignment does not count as supply.

DATA checks this before CODE. If execution reaches `required: x` in CODE, it checks explicit supply of that same input in the current call. A local variable belonging to CODE is not an input: an initializer alone does not let it pass this check.

An input without required can still obtain its value from an initializer or through binding. The value’s readiness and admissibility are checked separately from explicit supply. [Full rule and examples](LMX_semantics.en.md#required-receiver).

<a id="binding-caller-place"></a>
#### External place

Place ownership depends on where the declaration is located. If a visible `context` declaration belongs to a more distant lexical ancestor, outside the call's own DATA and CODE, an access may select the caller's actual place. An admissible write then changes that cell immediately, and `@x` gives its address. If `context: x :int` is declared in the current CODE, it is a local variable of that call. An explicit or computed type does not change this distinction.

<a id="binding-fallback"></a>
<a id="binding-chain"></a>
#### A chain of callers

For an external name with contextual lookup enabled, the search can continue through the available caller chain if no immediate caller place is selected. Lexical sources are considered next. An active outer DATA owner supplies its existing working place. If no such owner exists and only the source graph record remains, it supplies the call with its own working value. When that value is a reference, its target remains shared.

Suppose `A` calls `B` and `B` calls `C`. The receiver `C` must enable lookup along the [call chain](LMX_semantics.en.md#binding-chain) with `context`. The intermediary `B` need not declare the name just to pass it through.

Where does a write from `C` go? If `C` gets its own fallback value, `A` stays unchanged. If `B` keeps a copy, `C` can address that copy. If `B` is already bound to a place in `A`, `C` can reach the same cell.

Reading requires no marking at the source. A direct dynamic write requires [permission from the source declaration](LMX_semantics.en.md#context-write-permission).

<a id="private-binding"></a>
<a id="private-examples"></a>
This lookup selects a place while retaining separate namespaces and physical parent links. A write follows type, const/immutable, initialization and lifetime requirements. If the write is forbidden, the operation fails without selecting a different place to write.

Given a sample, `type(sample)` also supplies a computed type. Translation diagnoses known incompatibilities. [Native L2](LMX_semantics.en.md#native-l2-addresses) uses the bound places directly.

<a id="dynamic-fallback"></a>
<a id="context-fallback"></a>
For example, suppose the lexical graph stores x = 10, and an external receiving declaration permits contextual lookup. If the caller supplies a place containing 25, a dynamic read obtains 25; explicit `\x` still reads the source value 10. Another caller containing 40 supplies 40. When no dynamic source is selected, active lexical DATA supplies its current place. Only in the absence of such an active owner does the fallback source record provide the call with its own working value from 10.

<a id="declaration-arguments"></a>
### 5.6 Passing an iteration and a body

A declaration can itself be supplied as DATA for another method to execute. Passing it does not execute the declaration or its initializer. With inputs a then b, `g(b :int producer())` supplies the entire declaration to a. Its internal name b does not select g's input b. `g(b := item :int producer())` selects that input through the outer name and still supplies a declaration named item.

The selected input must admit that Structure. A failure does not retry another input or substitute producer's result. `Producer()` executes as a call when the receiving contract requires its evaluation as CODE; in the DATA role it remains the written Structure.

In the next example, the iteration step signals the end of the sequence with a named [failure](LMX_semantics.en.md#exceptions). The author of the iterator chooses the name. We use `Stop`.

`catch` groups handlers for named failures. Handlers can share DATA and have several child CODE bodies with their own inputs and results. An explicit handler call returns to its call site. After a delivered failure is handled, execution resumes beyond the entire `catch` in the scope that caught it.

This iterator takes a step and a body. The step obtains the next number; the body doubles it and adds it to a total:

```lmx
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
```

`while` repeats its body while its condition is true. `next` declares the Stop failure with throws, and throws it when position has reached 3. The covering Stop handler in catch ends that loop with break. These control operations consume ordinary conditions and bodies.

`cycles` is declared before numbers, so its bare name is visible in demo. The call supplies two Structures positionally: `item :int numbers\next()` becomes iteration, and the following body becomes body. Sending these arguments makes no extra call to next.

Each execution of `iteration()` executes the retained declaration again: it calls next once and establishes or updates the working place item for that receiving execution. The following body thus receives the next value. The source CODE is retained: no graph field is added, parent is unchanged, and the initializer remains the written call to numbers\next().

The supplied body uses the obtained item and the working place total from its original numbers\demo context. Addition changes that call's actual live total. The body's physical parent remains the written argument Structure: access to working variables does not move the body in the graph.

| Step | Iteration result | Body effect | Total |
| --- | --- | --- | ---: |
| 1 | position and item become 1 | item becomes 2 | 2 |
| 2 | position and item become 2 | item becomes 4 | 6 |
| 3 | position and item become 3 | item becomes 6 | 12 |
| 4 | next throws Stop before incrementing | the loop exits; body is skipped | 12 |

The call `numbers\demo()` therefore returns 12, with graph position still 3. `next` ran four times and body three times. Reexecution of that one declaration is permitted by the declaration rule.

The same active context can supply the arguments by name:

```lmx
cycles\iterate(
    iteration := (item :int numbers\next()),
    body := (
        item *= 2
        total += item
    )
)
```

The outer names select iteration and body; item remains the name inside the supplied declaration. Positional and named arguments follow [§4.3](#declaration-selection). An explicit empty body `()` is passed as one Structure.

**What if the body is just one assignment?** Replace the call in `demo` and add the original numbers without doubling them.

```lmx
cycles\iterate: item :int numbers\next()
    [total := total + item]
```

Now `total` takes the values 1, 3 and 6. The brackets pass the expression as a whole. Remove them and an [ordinary method](LMX_semantics.en.md#declaration-arguments) reads `total := …` as a named argument. There is no `total` input on `iterate`. [Control forms](LMX_semantics.en.md#control-form-body) such as `while` have a different contract. After the condition they take the body fields straight from the graph.

![Doubling each element gives totals of 2, 6 and 12. The single bracketed assignment gives 1, 3 and 6.](figures/LMX_semantics_guide-iter.en.svg)

A supplied declaration and body retain the context needed to execute them. This does not prolong a completed activation: references to its working places must remain valid under ordinary lifetime rules. Each independent receiving execution has its own context, and nested declarations shadow outer ones in the usual way.

#### Repeated evaluation of a condition

Each condition check starts a fresh read. In `(c := getchar()) != EOF`, `getchar` reads a character, the assignment stores it in `c`, and the comparison checks the result against the end-of-input marker `EOF`.

Supply `A` and `B`. The third read returns `EOF`. The body runs twice and `c` ends up holding `EOF`. Remove the parentheses and `c := getchar() != EOF` stores the comparison result. The parentheses determine what gets saved.

![A and B each reach the loop body. EOF reaches the condition and stops the loop.](figures/LMX_semantics_guide-eof.en.svg)

<a id="guide-storage"></a>
## 6. Addresses, Arrays and graph fields

[An address](LMX_semantics.en.md#lmx-link) points to an existing place or object. The operation determines what to do with it: pass the address, read the value or write a new one.

### 6.1 Reading and assigning pointers

Structural data are non-primitive values: methods, Structures and Arrays. A typed pointer can be used to call a method, select a Structure field or access an Array element when its target admits that operation.

<a id="pointer-retarget"></a>
Compare writing through an address with changing the address itself. Both `p` and `q` initially point to `x`. A separate place `y` holds the same number.

```lmx
PointRefs:
    return: int
    run:
        x :int 3
        y :int 3
        p :@int @x
        q :@int @x
        p@ := 8
        p := @y
        p@ := 5
        return: q@ * 10 + p@
```

1. Writing `p@ := 8` changes `x`. Reading through `q` now gives eight too.
2. Writing `p := @y` [changes the address](LMX_semantics.en.md#pointer-assignment) held in `p`. The address in `q` still points to `x`.
3. Writing `p@ := 5` changes `y`. Now `q@` is `8` and `p@` is `5`. The call `PointRefs\run()` returns **85**.

Try a similar experiment [with the cells of a structure](#field-streams).

In assignment, an ordinary pointer on the right supplies its stored address; a number supplies an address candidate:

```lmx
p :@int
p := 16384
p := 0
```

For a typed pointer, `satisfies` checks address 16384 and the type of the value at that address. The number denotes an address, not an int value to store. Zero is valid under the ordinary address rule. Bare `@` also accepts numeric addresses. Automatic checks depend on the [execution mode](#admission-stages).

The right side is obtained once. If `satisfies` rejects the address, assignment fails; it does not attempt to write a value through that address. To write a scalar target, explicitly select its dereferenced place. An Array right side through a pointer-to-Array instead copies elements into that existing target's storage under the Array assignment contract.

Variables follow one address-taking rule: `@ptr`, where `ptr :lmx @Struct`, and `@p` denote their respective variable places. `@Struct` denotes a directly named Structure itself. Postfix `@` dereferences: `@ptr@` returns ptr’s value and `@p@` returns p’s value. An already prepared pointer is passed by value under the ordinary contract.

For a graph field `x :int 1` write `@(\x)` for its address. In a declaration `ptr :@` introduces a pointer variable. In an expression `@(expression)` can give the address of a computed result.

In the type `@(depth)Model` the base `Model` follows the parentheses. Here `depth` specifies the [number of pointer levels](LMX_grammar.en.md#dynamic-type-postfix). When `depth = 2` the result is `@@Model`.

Typed paths and dereferences can also select pointer and function-pointer places.

Compare `(s\p[1])@` and `((s\p)@)[1]`. The first selects element 1 and then dereferences it; the second dereferences the selected field p and then indexes the result. Parentheses preserve the order, and each needed result is obtained once.

A write through a pointer selects its dereferenced place: `(s\p\q)@ := 0`. `s\p\q := 0` assigns field q itself. [Paths](LMX_grammar.en.md#field-paths-and-updates).

Storage for any returned local value is provided automatically. This covers the address of a local variable and the address of a computed result.

```lmx
Half:
    right :@int
    return: @int
    half:
        return: @(right@ / 2)
```

Here `right@ / 2` is evaluated once. After `half` returns, the address still refers to the result. This requires neither `new` nor a graph write. References to the same returned place retain their shared target. The rule does not prolong the lifetime of arbitrary external memory.

<a id="sized-array-declarations"></a>
### 6.2 The complete Array requirement

[**Rank**](LMX_grammar.en.md#array-rank-and-values) is an Array’s number of logical axes. [**Extent**](LMX_semantics.en.md#sized-array-requirements) is an axis’s size. The full declaration head supplies both the element requirement and any written dimensions. The following are independent declarations; Model denotes an existing admissible value:

```lmx
p :@Model
left :@int
arr :[]Model
values :[]int
arr :[]Model [@Model @Model]
[]Model: [@Model @Model]
values :[]int [1 2 3]
[]int: [1 2 3]
```

An anonymous form creates an Array value; a named form also gives it a variable name. References to Model retain the same target. An element of a Structure type that is given nothing, as in `arr :[2]Model`, is a [new instance](LMX_semantics.en.md#structure-instance) of Model: a deep copy such as `merge` makes; a write into it changes neither Model nor the other elements. `[]@int` means an array of pointers to int, `@[]int` a pointer to an int array, `[][]int` an array with two axes, and `@@int` two pointer levels. In the following table, T denotes an element or target type, and N a number:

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
var :[][3]int [1 2 3    4 5 6]
var :[][]int [1 2 3;    4 5 6]
var :[][]int [[1 2 3]  [4 5 6]]
var :[][3]int [1 2 3
              4 5 6]
```

All variants retain element order but specify different type requirements. In `[][3]int`, the width is 3, so the other dimension is inferred as 6 / 3. In `[][]int`, both dimensions remain unspecified: even two explicit rows of three elements do not change the type to `[2][3]int`. Rows are only checked for rectangularity and laid into flat storage. An ordinary newline inside the brackets serves as whitespace, not a row boundary.

To retain shape [2, 3], write `[2][3]int`. It differs from `[3][2]int` despite the equal element count. `[][]int` and `[](2)int` normalize to the same type.

Thus `[][]int: [1 2 3 4 5 6]` is admissible without choosing shape [2, 3] or [3, 2]. Flat operations remain available; for example, length gives 6. A coordinate operation must obtain the dimensions it needs, and fails at that access if they cannot be determined. One unknown dimension is inferred by exactly dividing the element count by the positive product of the other dimensions.

In `[][3]int: [1 2 3 4 5]`, the element count is not divisible by 3, so construction fails its Array contract. Contradictory rows, violated written extents and negative or noninteger extent results also fail; padding and truncation do not repair them. `[0][]int: []` and `[][0]int: []` are valid incomplete zero shapes without a guessed remaining extent. `[2][0]int: []` is fully specified.

The same construction works for other element requirements:

```lmx
[][N]int: [1 2 3 4 5 6]
[2][5]int: [[1 2 3 4 5] [1 2 3 4 5]]
[2][5]Struct: [[a b c d e] [e d c b a]]
[2]Struct: [a b]
var :[2]Struct [a b]
var :[]Struct [a b]
```

Here Struct is an element requirement, and a through e are existing admitted values. Named and anonymous length-two forms construct values with the same requirement. `var :[2]Struct` may describe a formal with no own default, filled under the ordinary argument rules. The materialized fixed Array has two elements and no capacity.

Three similar forms determine the length at different times.

| Type | How the length is determined |
| --- | --- |
| `[2 * 3]int` | The builder obtains 6 immediately and keeps the written head. |
| `[width + 1]int` | With a `width` of 5, execution produces a fixed array of six elements. |
| `[]int` | The size is unspecified. The length can change. |

In the second case a [type description](LMX_semantics.en.md#get-type-descriptor) is created in the current frame on each execution. Equal extents in the first two cases do not imply a shared descriptor address.

An extent can also come from an Array element or a method call. In `[][sizes[axis]]int` the second extent comes from `sizes`. In `[][length(row)]int` it comes from the call `length(row)`. The first extent remains unspecified in both cases.

When the program needs the concrete type `[rows()][cols()]int`, it calls `rows` once and then `cols` once. Each call must return a nonnegative integer. A missing result, a fractional extent or a negative extent is an error.

An index after the name of an existing value selects its element. The following statement assigns an Array to that element:

```lmx
Struct[2] := [a b]
```

Here Struct denotes an existing indexable value: the statement changes its third element. The binary token `:=` requires spaces on both sides. A single declaration uses `name :TYPE value`; the declaration colon adjoins TYPE.

<a id="length-and-storage"></a>
### 6.3 Storage, length and indexing

A constructed Array has its own descriptor, a record describing its storage. If all dimensions are specified, including zero dimensions, storage is allocated immediately and remains fixed. With at least one unspecified axis, the Array is dynamic and can be resized within its written constraints.

**Length** counts the elements currently in the array. **Capacity** counts how many elements the dynamic array has [reserved memory for](reading/memory.en.md#reading-example-memory-capacity). Capacity is at least the length. The method `sys.capacity` returns it. Fixed arrays have no such property.

Here S denotes the supplied Array or an already obtained reference to it. `sys.resize(S,n)` changes a dynamic Array's size under its original type and written axis constraints. `sys.reserve(S,n)` changes reserve. Storage may move while descriptor identity and TypeRef remain. A saved raw L2 storage address is not repaired by that move; an L3 element reference retains the Array descriptor and index instead.

The first array passed into an input establishes a receiving place. Later writes to active Array DATA follow the [array assignment rules](LMX_semantics.en.md#pointer-assignment).

Assignment between typed arrays checks the written extents. A fixed length must match the source length. An unfixed length takes the source length. The descriptor, `parent` and TypeRef stay the same. The values needed on the right are saved before writing to the destination storage. This matters especially for [overlapping slices](#overlapping-slices-example).

The elements of `[]@` store raw addresses; an address alone does not guarantee that it points to a typed value record. The Array's type is determined by its complete declaration head. The variable name, initializer rows and reserved storage are not part of type identity. `satisfies` preserves the source's actual type. Checking length does not add a fixed extent to its type description.

An index selects one element. A [slice](LMX_semantics.en.md#array-operations) selects a sequence of elements. Its start and stop follow the direction of traversal. For example, a step of `-1` takes us from right to left.

Suppose `nums` contains `[0 1 2 3 4 5 6]`. The slice `nums[5:2:-1]` starts at `5` and stops before `2`, giving `[5 4 3]`. Omitting both bounds gives `nums[::-1]`, which visits the entire array from `6` to `0`.

The negative bound `-1` denotes the last element of the array in either direction. That is why `nums[:-1:-1]` in the [example with omitted bounds](../docs/spec/examples/expression_slices/002_slice_omission.lm3) is empty. Traversal must stop before the very first element it would visit.

Indexing uses the selected Array and its element requirement. A negative scalar index is invalid. To move backward from a raw address, use a pointer.

Adjacent coordinate indices are reduced to a linear index: L3 and interpreted L2 check the final element, while native L2 adds no automatic check. Required dimensions come from TYPE plus current length where uniquely derivable, not from remembered initializer rows.

<a id="linear-index-example"></a>
Follow the coordinates to an element in a [rectangular array](reading/scientific-arrays.en.md#reading-content).

```lmx
grid :[2][3]int [10 11 12 20 21 22]
```

Start at zero. Three numbers precede the first element of row 1. So `grid[1][0]` gives `20`. For `grid[1][2]` the linear index is 1 × 3 + 2 = 5, and we read `22`. The same arithmetic locates a [pixel](reading/pixels.en.md#reading-content) in a tightly packed image.

There is an important consequence of [LMX coordinate access](LMX_semantics.en.md#structure-index). Both `grid[0][3]` and `grid[1][0]` lead to linear index 3. If the application needs to stay within one row, check the column separately.

![At width 3, both (0, 3) and (1, 0) give offset 3 and value 20.](figures/LMX_semantics_guide-stride.en.svg)

[**Map**](operators/seq.en.md#purpose-arrays) applies a chosen method to cells at a specified Array depth. Rank counts axes. A rectangular table has rank 2. At depth 1 the method receives one row at a time, at depth 2 one element at a time. See this in [the multiplication examples](LMX_semantics.en.md#matrix-depth-example).

Depth is an optional signed integer. Standard Map treats both an omitted depth and zero as the maximum. A positive `N` counts `N` outer axes up to the rank. At the chosen level the base method receives the cell directly, without another automatic Map.

The expression keeps omission distinct from zero. Omitting depth selects the operation’s own default. A user method can define different depth rules or dispense with Map entirely. Standard Map’s sign and rank checks belong to that particular method.

The [two ways of writing an Array](operators/seq.en.md#base-array-access) serve different purposes. `:=` assigns point by point. The slice assignment operator `.:` supports **broadcasting**, where one source value supplies several destination positions.

Align the axes from the right. Each source extent must match its destination extent or be one. The destination shape stays fixed. Changing depth preserves the distinction. See the [slice rules](../docs/spec/TERNARY_AND_SLICES.en.md#slice-values) and [Array rules](LMX_semantics.en.md#arrays).

<a id="overlapping-slices-example"></a>
#### Example: shifting through overlapping slices

Shift the Array’s first four values one position to the right, leaving the first element in place:

```lmx
OverlapShift:
    return: @
    run:
        throws: copy(@(slice\throws)) copy(@`.:`\throws)
        values :[]int [0 1 2 3 4]
        values[1:] .: values[:-1]
        return: values
```

`OverlapShift\run()` returns `[0 0 1 2 3]`. The right slice takes the **original** values at positions `0…3` before the write to positions `1…4`.

![Four values from the original array are written to positions 1 through 4.](figures/LMX_semantics_guide-overlap.en.svg)

The first write replaces the one at position `1` with zero. Position `2` receives the original one. Without the saved values, the zero would propagate to the end of the array.

In the method header, `throws` combines the [declared failures](operators/result.en.md#base-failures) of `slice` and `.:`.

<a id="slice-broadcasting-example"></a>
#### Example: filling a slice with broadcasting

Fill the whole Array with one value, then change only its second element:

```lmx
ScalarFill:
    return: @
    run:
        throws: copy(@`.:`\throws) copy(@(slice\throws)) copy(@`:=`\throws)
        values :[]int [3 4 5]
        values[:] .: [7]
        values[1] := 8
        return: values
```

First `values[:] .: [7]` writes `7` to all three cells. Then `values[1] := 8` changes just the middle cell. Thus `ScalarFill\run()` returns `[7 8 7]`.

![The value 7 fills three positions. A second write changes only the middle value to 8.](figures/LMX_semantics_guide-fill.en.svg)

The Array length stays three throughout. Indices [start at zero](reading/arrays-lists.en.md#reading-content). In L3 and in interpreted L2 an index out of range is an [implicit failure](LMX_semantics.en.md#admission-failure-name): the language raises it itself under the name `interpreter`, so `throws` needs no line for it and catching it is optional.

<a id="reflection-examples"></a>
<a id="header-receivers"></a>
### 6.4 Inspecting a value

The header of an Array or lmx Structure contains **parent**, its parent; **length**, its element count; and **storage**, the address of its element storage. The following methods read these properties and query the native implementation and capacity. Here S is a supplied Array or a Structure reference.

| Method | Result |
| --- | --- |
| `parent(S)` | Actual parent |
| `length(S)` | Current element count |
| `sys.storage(S)` | Storage address |
| `sys.native(S)` | Registered native implementation descriptor, or 0 |
| `sys.capacity(S)` | Dynamic Array capacity |

All five no-argument forms select the current call’s DATA, including inside control bodies. To query CODE, supply it explicitly. These queries neither compile nor invoke native code.

`D\length` selects the user field named length in D, while `length()` returns the current DATA’s element count. All pointers of type `lmx` to one Structure point to the same header.

<a id="get-descriptor"></a>
For an Array or Structure S, `sys.descriptor(S)` returns a Structure containing the addresses of parent, length and storage, in that order. Omitting S selects current DATA. These are the actual header fields’ addresses, through which their values can be read or changed. [Full contract](LMX_semantics.en.md#get-descriptor)

Let d hold that result, n be a new length, and p another address of a length field. Then `(d\length)@ := n` follows the stored address and changes S's length. In `d\length := p`, the pointer in d itself changes. Writing the length directly allocates no memory: it must preserve type, fixed-size or dynamic-capacity constraints. `sys.resize` provides a coordinated change to dynamic storage.

<a id="header-versus-field-example"></a>
#### Example: a length field and the element count

Compare the published field `length` with the number of immediate elements of the entire Structure `Data`.

```lmx
Data:
    length :int 40
    width :int 7

HeaderProbe:
    return: size_t
    count:
        return: length(@Data)
```

`Data\length` reads `40` from one of the fields. The call `HeaderProbe\count()` returns `2` because `length(@Data)` counts the fields themselves, `length` and `width`. Changing `Data\length` from `40` to `41` still leaves two fields.

<a id="get-type-descriptor"></a>
### 6.5 Inspecting a type

[`type(x)`](operators/graph.en.md) returns the `lmx` value from the `type` field of the `{type value}` record. For a frame variable this is its declared type, even after a [structural check](LMX_semantics.en.md#satisfies-structural-model-example). The ordinary rules for obtaining arguments apply.

Constant primitive, pointer and array types have shared descriptions. Each execution of a computed form creates a description in the current frame’s local type descriptor. A user structure is its own type and needs no additional descriptor.

In `type@(p)` the `@` touches `type`. The operation follows the entire pointer chain to the final target and returns its type. A null pointer at any step yields `nil`. For example, `type(@double)` gives `@double` and `type@(@double)` gives `double`. To name the known type simply write `double`.

Given `point` declared as `Point` and `T :lmx type(point)`, compare three independent declarations for a compatible `ColoredPoint`.

| Form | Outcome |
| --- | --- |
| `v :T @ColoredPoint` | `type(v)` gives `Point`, `type@(v)` gives `ColoredPoint` |
| `p :@Point @ColoredPoint` | The structural requirement is satisfied |
| `p :@T @ColoredPoint` | Rejected because a pointer to the variable `T` is required |

For Structures, `satisfies` applies the common structural admission algorithm. Primitives and Arrays each follow their respective rules.

For an Array or Structure, `sys.descriptor` gives header field addresses. For a shared type descriptor it returns that descriptor itself.

```lmx
obj :[]int [1 2 3]
savedType :lmx type(obj)
@:
    valueFields := sys.descriptor(obj)
    typeInfo := sys.descriptor(savedType)
    currentTypeInfo := sys.descriptor(type(obj))
    primitiveTypeInfo := sys.descriptor(int)
```

Here `valueFields` contains the addresses of obj’s header fields. `savedType` points to the Array’s canonical type description; `typeInfo` and `currentTypeInfo` give that same immutable description. It contains element storage information, rank, axis constraints and type-compatibility information. The last line obtains the description of the primitive type int.

An ordinary user Structure remains a value even when its fields resemble a type description. The query preserves the written constraints: unspecified axes remain unspecified.

For `[n]int`, the source head retains the expression n and its lexical context; no `[n0]int` template is created. Each frame evaluation creates a local result description. When n is 4, it contains extent 4 but need not share the address of static `[4]int`. The local description is itself a Structure checked through `satisfies`. [Computed types](LMX_semantics.en.md#array-capacity).

A type description is also available without an Array instance. For example, the pointer type `@[]int` specifies the kind of Array the pointer can refer to. Reading this description neither creates the Array nor runs its initializer.

Reserve and admitted resizing preserve an Array’s type. `type(savedType)` gives `lmx`. See [type description](LMX_semantics.en.md#get-type-descriptor).

**One algorithm and implementation selection.**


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
        α
        β
        γ
    return: T
    calculate:
        return: α * β + γ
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

<a id="system-indexof"></a>
### 6.6 An index, an occurrence and a name

In `sys.indexof(field parent)`, field is the reference to find, and parent is the container to search. The method returns the physical position of its sole immediate occurrence. No occurrence or several occurrences make that request invalid. The form `sys.indexof(field index parent)` additionally specifies which occurrence to select, counting from zero.

If one reference appears at physical positions 2 and 5, occurrence 1 gives physical index 5. Both forms require an explicit parent. Lookup compares the references themselves among the immediate elements of a Structure or pointer Array; names, values and nested fields do not participate in that comparison.

A name is queried from the kernel by its known address. Reverse lookup needs a scope and, for repeated names, an occurrence number; §9.5 describes the search catalogue. `sys.name(NAME)` serves a different purpose: it returns the written identifier token.

<a id="reference-occurrence-example"></a>
#### Example: the second occurrence of one reference

Place the reference to Item in an Array twice, with a reference to a different Structure holding the same contents between them:

```lmx
Item:
    value :int 7

Other:
    value :int 7

OccurrenceProbe:
    return: size_t
    find:
        fields :[]@ [@Item @Other @Item]
        return: sys.indexof(@Item, 1, fields)
```

Find all positions holding `@Item`. There are two, `0` and `2`. Now select occurrence `1` from that pair. Numbering starts at zero, so `OccurrenceProbe\find()` returns the second position, **2**.

![Positions 0 and 2 refer to Item. Position 1 refers to Other. Both fields hold 7.](figures/LMX_semantics_guide-occurrence.en.svg)

All three positions lead to the value `7`. [Structure identity](LMX_semantics.en.md#identity) is determined by address. The call `sys.indexof(@Other, fields)` would return `1`. Omitting the occurrence number in `sys.indexof(@Item, fields)` would cause an error because there are two matches.

#### Changing a reference and a parent

Suppose `newField` already exists. Writing `struct[5] := @newField` puts a reference into the sixth cell of `struct`. The parent of `newField` stays the same.

Use `sys.changeParent(@Struct, @Parent)` to change the parent alone. To move the field and update its parent together, use `moveField`. The field keeps its name.

<a id="data-name-and-explicit-path"></a>
### 6.7 Visibility does not replace a parent

A modifier can keep a declaration visible while remaining a physical node. This fragment illustrates why finding a name and choosing the target's DATA are separate steps:

```lmx
D :@ (
    return: int
    const:
        Inner(return: 7)
    end: const
    Call(return: Inner())
)
a :int 0
a := D\Call()
```

Call's DATA is D, whose return description is int. Inner's actual parent is the const record, which has no result description. Consequently the result-consuming `Inner()` is rejected before Inner executes. Bare-name visibility does not make D its parent.

Replace only D's declaration:

```lmx
D :@ (
    return: int
    Inner(return: 7)
    Call(return: Inner())
)
```

Now Inner is a direct child of D. With the same subsequent declaration and assignment, it returns 7 and a becomes 7. The difference is the actual parent and its result description.

For the const version, with D resolving to the original Structure:

| Selection inside Call | Outcome |
| --- | --- |
| `Inner()` | Finds Inner, but its parent const has no return description |
| `D\Inner()` | Field selection fails: D has no direct Inner field |
| `D\const\Inner()` | Finds the same Inner whose parent has no return description |
| A pointer to that Inner, or `call(@(D\const\Inner))` | Keeps the same parent and the same failed result contract |

The same rules apply to a result consumed at the program root. Two pointers to `Inner` lead to one DATA description. Each call owns its input places. A two-argument call preserves the actual parent.

A declared Structure's name retains its established frame binding. An explicit path such as `D\const\Inner`, however, follows physical graph fields, so working-frame modifiers do not apply to those steps. The selected value's own immutable protection remains in force.

<a id="guide-composition"></a>
<a id="composition-examples"></a>
## 7. Composing values and methods

When [copying a Structure](operators/graph.en.md#base-graph-composition), distinguish a cell from the value at the address it holds. The [`copy`](LMX_semantics.en.md#explicit-copy) operation copies the cells and keeps their targets shared. The [`merge`](LMX_semantics.en.md#merge-two-forms) operation copies the graph in use.

First we replace the address in a cell, then we write a value through the new address. We check how each operation affects the original Structure.

<a id="field-streams"></a>
### 7.1 Copying slots

`copy` receives one whole source, conventionally through `@Source`. It contributes the stored addresses to distinct receiving slots without duplicating the addressed records or changing their parents. Create a new group, destination, whose slots retain the addresses of Source’s fields:

```lmx
Source:
    x :int 5
    y :int 8

destination :@ (copy(@Source))

@[]@:
    sourceSlots := @Source
    destinationSlots := destination
```

![Immediately after copy, Source and destination hold the same addresses in separate slots.](figures/LMX_semantics_guide-shared.en.svg)

Both `@[]@` variables point to existing slots. Corresponding slots initially hold the same addresses. Writing `destinationSlots[0] := sourceSlots[1]` replaces the address in destination slot 0. Code compiled before this store keeps going to that slot until an [explicit compilation](LMX_semantics.en.md#explicit-compilation) at `endturn`: there `destination\x := 9` changes the record `Source\y`. The value at `Source\x` stays 5.

The name belongs to the record: a lookup by name in the graph now finds `y` in both slots. In the example, `destination :@ (copy(@Source))` obtains a new group of slots with shared target values. Storing `Destination: copy(@Source)` as data would retain copy as a written Structure: reading the graph directly does not compute its result.

The example uses two kinds of write: `destination\x := 9` preserves the selected place’s type, while writing a destinationSlots cell replaces an address. Address replacement follows the current execution mode’s Array rules; the previous target record’s type is not imposed on the new target.

<a id="stream-grouping"></a>
`@Source` supplies the source Structure’s address as one argument. If the lmx source is computed, the method reads the resulting Structure’s fields as data. A raw `[]@` does not automatically become lmx. `copy` requires one source, merge at least two and import at least one; grouping does not change those counts.

<a id="import-selection"></a>
With `import`, the source's root constants keep their targets and parents. Same-name declarations retain distinct occurrences and require explicit selection in a reference.

In the graph, select a named occurrence with `struct\(i)field`. The task of `merge` is to replace a compatible model field.

<a id="copy-relations"></a>
A copied method pointer still calls the original target with its actual DATA owner. Putting it in another container does not reparent it or capture its activation. An explicit `sys.changeParent` changes the one existing target observed through all its aliases.

<a id="factory-result"></a>
### 7.2 Building independent results

`merge` creates an independent copy of the used graph, including the required lexical owners. Shared references and cycles are preserved: two references to one source node lead to one copy of it. Model fields keep their order; a later compatible source can replace a value in a model field. The source graph remains unchanged.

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

Demo\run returns 30: first reads its own 10, and second its own 20. The later source write of 99 changes neither result. A shallow copy would retain the shared source records.

In each result, the copied read uses its own copied DATA owner, whose payload is 10 or 20. The outer result group only holds references in its own cells. It neither repeats the deep copy nor becomes those methods' parent.

Why copy something that nobody can change? An `independent: immutable` branch has no external parent and cannot change. After validation both results may refer to it at the same address.

Mutable methods and the parents they need are copied. References to suitable native code can be retained. Both `copy` and `merge` operate on the graph. They do not capture a call frame, extend the lifetime of its addresses or trigger compilation.

A returned lmx is consumed according to its receiving role: as an Expression, with the grouping rules in §3.4; as data, under the reading method's contract. If the result is a pointer, its use follows the pointer rules and the receiving operation's contract. `@pointerVariable` addresses that variable's cell; it does not read the target already stored there.

<a id="library-examples"></a>
<a id="general-receiver-guide"></a>
### 7.3 Working with returned values and methods

The kernel itself is written in LMX. Its standard methods are available through ordinary graph paths in the kernel’s constant namespace. Word names use lowerCamelCase; symbolic names use exact identifiers in explicit method calls. Each method uses its parent's DATA and follows its execution mode's checking and failure-handling rules.

A Structure provides a reference sequence through `length(S)` and `S[i]`. It can therefore represent a list (**List**) or hold initial arguments of a future call for partial. Dense primitive Arrays retain their own physical element layout.

[**Maybe**](operators/maybe.en.md) holds either a present value or absence. [**Result**](operators/result.en.md) holds a successful value or failure data. An Array instead holds a sequence of elements. Sharing a structural representation does not change each type's meaning. Capturing a whole value retains a nested Array as one value and preserves the target of a reference result.

`apply` calls a method with a supplied argument sequence and returns a reference to a typed result record—the value together with its type information. The caller reads it according to its actual type.

Other methods construct new callable Structures:

| Method | What it constructs |
| --- | --- |
| partial | A method with initial arguments already supplied and its remaining inputs retained |
| curry | A chain of methods accepting arguments one at a time |
| flip | A method with its first two inputs swapped |
| Composition | A method that passes the result of one call to the next |

The method constructing a callable Structure returns a reference to it. The new Structure's DATA retains the exact result requirement. For example, a pointer to an int-returning method still calls a method with an int result; the pointer's own type does not replace the result type.

A **Bounce** describes one deferred computation step: `done(value)` holds a completed result, and `more(thunk)` holds the next method, which takes no arguments. `trampoline` executes these steps until done and returns a reference to the final value's typed record. Suppose first is the initial Bounce and the final value is an integer. The following variants then read the result in the same way:

```lmx
result :@ trampoline(first)
answer :int result@
```

```lmx
answer :int trampoline(first)@
```

Trampoline first obtains its result, then the attached postfix `@` reads the returned typed record. A leading `\` selects lexical scope and does not dereference.

Handle a declared failure with `catch` or propagate it to the caller through `throws`. The form `throws: copy(@(Steps\throws))` copies a list of possible failures. Catching one still takes a handler.

A method that preserves the contract of a single target keeps its failure names. For several targets one common name, `FxCallFailure`, can carry the original name and data. See the [chapter on methods](LMX_semantics.en.md#functional-receivers).

The [functional examples](../docs/spec/patterns/09_functional_computation/README.md) show Maybe/bind, trampoline, bracket and partial application in larger programs, including comparisons with solutions in other languages.

<a id="unified-20261122"></a>
### 7.4 Selecting and combining a sequence

Select Array elements by a mask, concatenate two sequences and find a position by a predicate. Assume Positive\run is an admitted predicate that accepts positive integers:

```lmx
values :[]int [1 2 3]
@:
    selected := compress(source := values, mask := values > 1)
    joined := concat(parts := (values, values))
    found := index(items := values, accepts := @(Positive\run))
```

The mask `values > 1` selects 2 and 3. `concat` places the two values sequences end to end, producing `[1 2 3 1 2 3]`. `index` finds the first position whose value Positive\run accepts: on success, Maybe holds the index; with no match, it represents absence. Element selection preserves the original dense int storage.

An absent matching position and an empty sequence are different results. In the first case, index returns a Maybe without a value; in the second, the Array itself exists and contains zero elements. For example, `pending :[]` creates a dynamic untyped Array descriptor with element size `sizeof(unsigned char)`, while `[]int: []` is an empty Array of int elements.

Array transport retains the distinction from [§6.2](#sized-array-declarations): `[]@int` specifies pointer elements, whereas `@[]int` specifies a pointer to an Array. In the first case, the elements themselves are addresses; in the second, one address supplies the whole existing Array.

### 7.5 Composing a Pattern

A [**Pattern**](reading/patterns-parsing.en.md#reading-content) is a value describing a match. Ordinary operands can combine smaller patterns:

```lmx
wholeMatch(utf8Text("AB-09"), ((within("A", "Z") times 2) then "-" then (asciiDigit times 2)))
```

This Pattern requires two letters from A to Z, a literal hyphen and two ASCII digits. `utf8Text` reads input as Unicode scalar values, each of which may occupy several UTF-8 bytes. `wholeMatch` checks the entire input. AB-09 matches all three parts of the description.

Test the limits of this [pattern](operators/pattern.en.md#base-match). In `AB-9` the second digit is missing. The string `XAB-09` contains a matching fragment but has an extra initial letter. A [text search](reading/patterns-parsing.en.md#reading-example-patterns-parsing-search) could find that fragment. Both inputs fail the whole-string check with `wholeMatch`.

Building a Pattern and matching text are separate operations. The string supplies literal input for matching. An ordinary Expression builds the Pattern: operators combine its parts according to their priorities. [Sequences and Patterns](../docs/spec/CORE_SEQUENCES_REGEX.en.md)

<a id="guide-messages"></a>
<a id="message-examples"></a>
## 8. Messages and program execution

So far methods have worked with data available to them. How can data pass to another owner? A [**Message**](LMX_semantics.en.md#messages) is a separate graph with its own data. A letter or a template can simply be stored.

A Message with its own execution is an **actor** (Thread or L3Thread). An actor receives letters and handles them in sequence. Receiving a letter does not create another actor.

One step of an actor’s work is a **turn**. Its next turn begins when the previous one finishes. An actor does not end when its code comes to its end: the next turn starts the code again. It ends when its own code sets `success := 1`. Turns of different actors can run in parallel. See [how work is scheduled](LMX_semantics.en.md#one-owner-one-active-turn).

The sender can wait for a reply while the recipient processes the request. Follow both sides [from dispatch to delivery of the result](#post-transport).

An [event loop](reading/events-async.en.md#reading-example-events-async-turn) is also easier to study one step at a time. When several [OS threads](operators/os-thread.en.md#purpose-threads) change shared data, a different question arises. How can they coordinate access? Compare the [mutex example](reading/threads-locks.en.md#reading-example-threads-locks-mutex), which lets one thread at a time enter a protected region.

In [the drawing lesson (in Russian)](textbook/textbook.ru.md#paint-once), a window paints the same frame twice. Should the pen advance twice? The first repaint clears `awaitingPaint`. The second restores the same lines without requesting another step.

<a id="root-entry"></a>
### 8.1 Starting the program

A launched program is not an actor: its text is a Message to the interpreter, which runs it once from the beginning. The root of the text, denoted R0, is a procedure without DATA or user arguments. Local variables and calls inside root CODE follow the rules already described. A program that needs an actor creates one.

Launch parameters configure the runtime. To pass values to a running program, a supervising parent sends an ordinary Message to the actor that runs it. This supervision relationship is separate from a Structure's lexical parent.

Running root code or a handler can call `Example\run()`; that method's DATA remains its actual parent, Example.

Accessing the root graph itself requires a reference. If child already holds a reference to an immediate child of the root, `parent(child)` returns a reference to the root. The designation R0 does not introduce a universal source name for the root; lexical paths and no-argument DATA queries do not provide that reference.

The successful version of the Inner example in [§6.7](#data-name-and-explicit-path) can report its result from root code with:

```lmx
send: exit(exit_code: a; stdout: ""; stderr: "")
return
```

Here a is 7, so the message carries exit_code 7. In the version with Inner below const, the result-consuming call fails before reaching these lines. Sending a result does not alter the earlier call's DATA or result requirement. [Root entry](LMX_semantics.en.md#source-entry-profiles)

<a id="message-conversion-context"></a>
### 8.2 An actor's conversion table

Each actor has its own primitive compatibility and conversion table. A child actor inherits the table and can set its own. Sending a Message to another actor does not transfer the sender's table: the recipient's checks use its own table.

Input and result conversions have independent directions. Passing int to a double input requires `int → double`; obtaining int from a double result requires `double → int`. The first entry does not establish the second.

<a id="post-transport"></a>
### 8.3 One request and several deliveries

[`post`](operators/message.en.md#base-message-operations) has two sides. Write the request in `ask` and its reply destinations in `answer`. The original Message keeps the link between them.

First select the targets and [bind the arguments](LMX_semantics.en.md#named-actuals) for the entire `post`. Ordinary call rules suffice. All `answer` entries must be ready before `ask` goes out.

Suppose `getPixel` reads the color of one pixel. One request with three `answer` destinations needs one read. Asking for three pixels with the same three destinations gives three reads, three original replies and nine deliveries. Whatever the arrival order, each reply stays associated with [its own request](LMX_semantics.en.md#thread-message-observations).

An [HTTP exchange](LMX_semantics.en.md#transport) can acknowledge receipt immediately and supply the result later. Track [data transfer](reading/http.en.md#reading-example-http-transfer), processing and reply delivery separately.

Consider three distinct events.

- If the request cannot be delivered, [`undelivered`](LMX_semantics.en.md#delivery) receives the original recipient and the arguments already prepared. Even if the sender has selected another pixel in the meantime, the handler still receives the original coordinates.
- If the called method reports a [declared failure](operators/result.en.md#base-failures), the matching `catch` receives its name and data. Independent requests can proceed.
- When the specified interval from dispatch elapses, the wait expires and `unanswered` handles the event. With a [timeout](reading/events-async.en.md#reading-example-events-async-timeout) of 500 ms a reply can still arrive after 512 ms. Expiry alone leaves the delivery route intact.

[Full `post` contract](LMX_semantics.en.md#thread-message-api).

<a id="guide-live-program"></a>
## 9. Editing, persistence and external interfaces

A running program exposes three kinds of information. The [program graph](LMX_semantics.en.md#program-representation) holds the written structures. [Call frames](#data-and-local-state) contain working values and bindings. Compiled methods also have machine code.

Edit an initializer in the graph and direct reads and interpretation immediately see the new record. A running method retains the value already in its frame. The [local variable example](#working-value-example) shows the reverse case, a change to a working value that leaves the source intact.

Guaranteeing [selection of a new machine implementation](#native-merge) requires explicit compilation followed by a turn boundary.

<a id="native-structures"></a>
<a id="binding-executors"></a>
### 9.1 One call model for the interpreter and the native code of each Thread

During **native execution** the processor runs compiled machine code. During **interpretation** the interpreter reads records from the graph. The interpreter can call native methods while preserving the chosen places and observable effects. Native code cannot call back into the interpreter. Entry to a method requires no copy of its body or environment.

Transparent binding gives direct access to the caller’s place. A free name can access its active lexical owner’s place. A declared input receives a value in its own place. Interpreted and native execution of each Thread agree.

A transparent reference is valid only for its selected place's lifetime. Suspension through yield retains that binding; resumption does not select a same-named place in another caller. Writes to own locals remain local, while an admissible transparent write changes the caller's place immediately.

<a id="flush-receiver-contract"></a>
<a id="direct-access-cache"></a>

Working values and name bindings belong to the execution context. Returning from a method or ending a turn leaves locals out of the graph. A graph write requires an [explicit operation](LMX_semantics.en.md#frame-and-graph-assignment).

The next pass through the expression obtains values afresh as needed. The [result of checking `satisfies`](#admission-stages) is cached separately. A changed graph can be [compiled explicitly](#compile-changed-graph).

The complete program consists of the clean graph and its compiled binary. Native execution and interpretation use this graph and preserve the R0 root-entry contract described in §8.1.

<a id="admission-stages"></a>
### 9.2 Checks during compilation and execution

`satisfies` first checks the used fields at every nesting level explicitly accessed by Consumer and primitive compatibility under the actor's table, then runs the specified `test`. It caches the result; checks completed during compilation populate that same cache.

| Mode | When `satisfies` runs |
| --- | --- |
| Compilation | Checks the calls in use and caches the results |
| Compiled L2 | Only when explicitly called by user code; no automatic repeat checks |
| Interpreted L2 or L3 | Check when an operation is reached, within the [limit of automatic checks](LMX_semantics.en.md#automatic-check-limit) |
| Compiled L3 | Check once at compilation what is known there, and the rest when the operation runs, within the same limit |

A zero result means the value failed the check. The first failing `test` ends it; remaining tests do not run. An explicit `satisfies` remains an ordinary predicate in every mode. Value conversion follows the actor's table whether the check uses a cached result or a fresh one.

<a id="compile-changed-graph"></a>
### 9.3 Compiling a changed graph

`sys.check`, `sys.checkL3` and `sys.translate` can check or translate a program without running application code or `test`. For compilation, choose a program structure `S` and call `sys.compile(@S)`. The compiler performs four steps in order.

1. Use the selected clean graph and check the calls affected by the compilation.
2. Translate it to L1/C, the intermediate representation used for native compilation.
3. Run the required build/test phase by interpretation on the graph being accepted.
4. After success, compile and link machine code, register the result and return diagnostics.

In step three the interpreter follows the ordinary call rules for the methods reached by the check. A checking expression can call the candidate. This phase skips the application entry of `S` and does not recursively run every `test` in nested DATA.

A failed check stops machine compilation. The effects of earlier actions persist. A test that needs isolation must explicitly request [its own copy](#factory-result).

<a id="native-merge"></a>
### 9.4 Selecting the new implementation

A native implementation is associated with a particular Structure and can be queried through `sys.native`. Declaring a signature describes an interface but does not create an executable implementation.

Compiling code while a program runs is called **just-in-time compilation** (JIT). Once the code is compiled, you can measure its [size](reading/jit-executables.en.md#reading-example-jit-executables-code-size) and examine [individual instructions](operators/code-jit.en.md#purpose-instructions). When a running program changes its graph, it also matters which call will first use the new implementation.

[`copy` and `merge`](#guide-composition) can retain references to reusable machine code. Neither operation compiles a new implementation. Explicit compilation or restoration establishes a new binding. Even with shared machine code, each callable occurrence retains its own lexical links and DATA owner.

A graph write leaves the existing native implementation in place, without automatic invalidation or change tracking. For example, suppose compiled method A directly calls compiled method B. To guarantee an updated call, compile a unit containing the relevant code of both methods. Recompiling B alone does not guarantee a change to the direct call already emitted in A.

`sys.endturn()` runs the registered [`finally` blocks](LMX_semantics.en.md#exits) and transfers control to the normal turn boundary. A `catch` cannot intercept this end of a turn. Execution does not return to the call site. The operation itself does not finish the Message or Thread, compile code or publish local variables.

Successful explicit compilation followed by the boundary guarantees the updated implementation at the next entry. Before that boundary, the point at which updated machine code becomes active is unspecified. Direct graph reads and interpretation observe graph changes immediately. [Compilation and turn boundary](LMX_semantics.en.md#explicit-compilation)

### 9.5 Saving state and finding source fields

If S names the selected Thread, [`sys.toLmx(@S)`](LMX_semantics.en.md#source-codec) saves its graph and the serializable data in its arena, including native-implementation information. A restart on the same platform can reuse the saved binary without translating it again. Any selected Thread can be saved this way, including the root R0.

Names can repeat, so a text query needs a scope and, when necessary, an occurrence choice. Compilation catalogues graph occurrences in the database; a name search can return every matching occurrence. A known address instead permits a direct name query, as described in [§6.6](#system-indexof). The catalogue does not turn names into globally unique addresses.

<a id="tables-and-registries"></a>
### 9.6 Mapping tables

A **Table** is data read by a selected method. For example, the illustrative entry `u8 → "uint8_t"` specifies a type's C spelling, while `plus[decimal][int] → decimal_int_add` selects the addition implementation for decimal and int. The arrows here show table mappings. The reading method's rules determine source priority, conflicting-entry handling and the marker for a missing cell.

For comparison, a row in a [spreadsheet](reading/spreadsheets.en.md#reading-example-spreadsheets-next-row) might record a measurement. [Reading the table](operators/document-table.en.md#purpose-reading) yields fields. The method consuming the row determines which field supplies the time and which the temperature.

### 9.7 Shared source-processing rules

Interpretation and native execution use the same parsing and grouping rules: expressions and argument boundaries keep the same meaning. [Expression grouping](LMX_semantics.en.md#assignment-inside-expression)

### 9.8 Calling another language

[`c.*`](LMX_semantics.en.md#c-boundary) and [`py.*`](LMX_semantics.en.md#python-gateway) are gateways to C and Python. For example, `c.sqrt` is passed to the C environment, while `py.math.sqrt` selects `sqrt` from a Python module. The parser and graph builder treat each name as one **atom**, an indivisible part of the notation. Gateway arguments use the common LMX parser and translator.

The same principle preserves the shared meaning of types and operators. The graph builder knows primitive types so it can store finished values and arrays. The parser recognizes every grammar-defined compound operator, such as `:=` and `**`, as a whole. Their spellings do not split into independent signs. [Gateway forms](LMX_grammar.en.md#foreign).

For the full language contracts, continue with [semantics](LMX_semantics.en.md). The [grammar](LMX_grammar.en.md) gives the source forms, and the [comparative pattern examples](patterns.en.md) apply them in larger programs.

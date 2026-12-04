# Lingvamyxa (LMX): semantics through examples

LMX uses one notation for data and programs. A **Structure** is an ordered set of fields; a field stores a value or a reference to another part of the program. A Structure can describe a configuration, an expression or a **method**—an operation on supplied arguments. The method's rules are its **contract**: they specify which arguments are admissible, what to do with them and what result to return. The meaning of a written Structure therefore depends on the method that receives it.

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

A **place** is a location from which an operation can read a value or to which it can write one. A declaration names the place and specifies a **requirement** for admissible values. For example, `int` requires an integer. The following are two independent declaration variants:

```lmx
int: x
int: x 5
```

The first variant declares x without an initial value; the second gives it 5. When these declarations execute, `int` before the colon selects the integer declaration method, and the name x is supplied to that method as an argument.

An existing place is updated with `:=`:

```lmx
int: x 5
x := 8
```

Here the declaration introduces one place and the assignment changes its value to 8. In code being compiled or executed, another distinct `int: x` at the same lexical level would declare a duplicate variable; the clean graph itself may store repeated forms. Executing the same source declaration again in a loop or a later call is ordinary repeated execution.

The order of the parts matters. In `x: int: 5`, x appears before the first colon: as data, this describes a Structure named x; in executable code, it calls the resolved method x. An integer variable is declared in the order shown above, `int: x 5`.

### 1.2 Presence, absence and zero

We will write a value's internal record as `{type value}`. Here `type` is a **TypeRef**, a reference to a type description, and `value` is the value's bytes. The braces show the record layout, not source syntax.

A ready primitive value needs only its type, bytes and field name. Compare these two forms within Structure S:

| Source form | Graph representation |
| --- | --- |
| `int: value 5` | A primitive record `{int 5}` under the name value |
| `int: value other` | A full Structure int containing value and other |

In the first case, `S\value` reaches the value directly, but int has not disappeared: it is retained in the type part before the number's bytes. The type, value and name reconstruct the source form `int: value 5`. That form can again be read as data and interpreted by the selected operation. In the second case, the name other appears in place of a ready int value, so the entire int Structure is retained.

Suppose Structure S contains `int: x` without an initial value. In the clean graph, `type` refers to a separate description of an uninitialized int, and `value` has size 0: no cell is reserved for the number. A call can establish its own working value for x, but the path `S\x` selects the source record. Consequently, `S\x := 5` has nowhere to store the number: that record contains no value bytes.

If S instead contains `int: x -1`, the number's bytes are already present in `value`. An admissible `S\x := 0` writes zero there while retaining the declared type. An omitted initial value and an explicit zero therefore produce different graph records.

Pointers make the same distinction. These are independent declarations:

```lmx
@: ptr
@: ptr 0
@: ptr @myModel
@Model: ptr @myModel
```

The first has no initial address. The second has an explicit null address. The third points to the existing Structure myModel; the last uses the same target with the additional Model requirement. An absent pointer value differs from an explicitly stored null address.

An **Array descriptor** is the record describing an Array instance and its storage. Executing an Array declaration always creates its descriptor, even when no initializer is supplied. Individual primitive elements may still remain uninitialized. For example, `[]int: values` creates an empty dynamic Array of elements of type `int`. [Values and absence](LMX_semantics.en.md#uninit-zero-payload)

<a id="links-and-arrays"></a>
### 1.3 Structures, links and element storage

Every LMX Structure is represented by an Array; the type `lmx` is a link to that Array. Its value is that Structure's address. Suppose Model names an existing Structure:

```lmx
lmx: link @Model
```

If the value satisfies the lmx requirement, link stores the address of the same Model. No new Structure is created: the parent, length and field storage belong to one shared target. An ordinary pointer can also refer to Model, but pointers and lmx references follow different rules, described in §6.1.

Ordinary Arrays store their declared elements directly:

| Array requirement | Stored elements |
| --- | --- |
| `[]int` | Values of type int |
| `[]@` | Raw void-pointer addresses |
| `[]lmx` | lmx link values |
| `[]` without an element type | Storage with implied element size `sizeof(unsigned char)`, one C byte |

Arbitrary flat data can be copied into untyped `[]` bytewise. Its storage unit is one C byte. Length and allocation follow the ordinary Array rules.

Where an array of addresses `[]@` is required, an lmx reference can provide its Structure's storage. This compatibility is directional: an arbitrary `[]@` does not by itself guarantee the layout of an lmx Structure. The use of lmx in expressions follows after the source forms.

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

### 2.1 A Structure's name and contents

In `head: contents`, the **head** names the Structure and the contents follow the colon. For example, `f(1)` is a Structure named f containing one atom, 1. Grammar retains that Structure without marking it as a call or declaration. In the role of executable code (**CODE**), it calls method f; when read as data, it remains Structure f.

Compact, short and vertical forms can describe the same Structure. These three spellings have the head int and the contents count, 3:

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

When the Structure is used as a declaration, method int receives the name count and initial value 3. For execution, choose one of the three alternatives.

Structural parsing retains names, fields, group boundaries and source order. When these data are used, the receiving method determines the fields' roles: for example, a value, a name or a body to execute.

An **occurrence** is one element at a particular position; two occurrences can refer to the same value. Thus Structure `f(a b)` contains two fields, a and b, while `f((a b))` contains one field: a group holding a and b. When the form is used as a call in CODE, those fields serve as arguments; the receiving method determines how to use the retained group's contents.

In a short line form `head: ...`, a semicolon ends that form. In a block or bracketed body with no open short form, `;` divides the contents into unnamed Structures. Thus `(1; 2)` and the body of `f(1; 2)` contain two groups, `(1)` and `(2)`. Ordinary argument lists can use `f(1, 2)` or `f(1 2)`.

### 2.2 Names and text

An ordinary identifier can name a field, declaration or method. Backticks specify an exact identifier: its name retains the entire written token, so ordinary `x` and exact `` `x` `` are different names. A string literal specifies a text value.

In a method call, the **NAME** role requests the identifier itself, rather than its bound value. A string can supply a name when the method supports it. For example, `sys\priority("+")` finds the operation by the bytes of the string `+` and returns its priority. This governs argument use; grammar retains identifiers and strings as distinct kinds of data. [Querying priority](LMX_semantics.en.md#expression-priority)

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
### 2.3 A blank line closes open blocks

A blank physical line, between two newline characters, closes all open ordinary blocks in the current document and resets the nesting level to 0. Its indentation does not matter. It has the same closing effect as `---` at level 0. Inside a literal or raw comment, a blank line remains part of the content.

```lmx
First:
    Child:
        int: value 1

Second:
    int: value 2
```

First and Second are siblings. Indenting a line after the blank cannot resume Child's closed body. Keep the lines of a continuing block consecutive.

A blank line only closes the written blocks; it creates no field or group. A line with a comment or level dots contains source text and is therefore not blank.

Parentheses and square brackets still require their matching closers: a blank line with an unclosed internal `(` or `[` is an error. Inside Mix it closes the local document's blocks, while the enclosing `}` retains its role. End of file finishes the last ordinary block without an additional trailer. [Trailers and nesting levels](LMX_grammar.en.md#levels)

<a id="guide-consumption"></a>
<a id="graph-records-and-execution"></a>
## 3. From a written form to a computation

An expression (**Expression**) is an ordinary LMX Structure used to obtain a value or perform operations. The [grammar](LMX_grammar.en.md#expression) describes its four structural written forms.

Within an expression, parentheses, short form and block form are **fully equivalent**: they group the same contents. Square brackets hold Array operations in the same structural LMX representation; their contents recursively admit every written form, including nested square brackets.

The graph retains the Structure’s contents and boundaries; writing `2 + 3` does not by itself request execution. The receiving operation determines whether to evaluate that Structure or read it as data. The full rules appear in [expressions and operations](LMX_semantics.en.md#assignment-inside-expression).

Each method defines what it needs from its arguments. One argument may supply a value, another a place to write, a name, a type description or a body retained for later execution. The receiving role determines what happens to the written form.

<a id="data-receiver-execution"></a>
### 3.1 Preparation preserves the program

The source graph retains forms that may be used as methods, modifiers or operators, as well as written groups. For example, `if`, `copy`, `merge` and `import` with their contents are stored as ordinary Structures. Explicit graph operations can inspect or replace them under the Structure and Array rules.

Constructing the clean graph retains its initializers and methods as data:

```lmx
mark()
int: y makeValue()
```

In executable code, mark is called first; the declaration of y then obtains the result of makeValue. Graph construction retains that order. If `int: y makeValue()` instead describes data, the call to makeValue is deferred until the receiving method needs y. An explicitly supplied argument establishes y directly, so that initializer is no longer needed.

A primitive declaration with a ready value stores it directly, as shown in chapter 1. A declaration with a computed initializer stores the computation description. If copy, merge or import provides fields needed by a call, processing visits that method's explicit sources. A call required to obtain such a source may run during compilation or call processing; other nested bodies remain data until they are used.

<a id="expressions-and-effects"></a>
<a id="expression-priority"></a>
### 3.2 Expressions group before they consume

Grouping determines which occurrences form each operator's operands, using its form and priority. The operation's method then obtains what it needs—for example, a number for addition or a place for assignment. Selecting an operand does not by itself require executing it.

```lmx
int: normal 2 + 3 * 4
int: sequential linear(2 + 3 * 4)
```

`normal` receives 14: multiplication first produces 12, and addition then adds 2. `sequential` receives 20: linear processes this level from left to right, so it first adds 2 and 3. Linear still retains nested group boundaries, operand roles and count, and short-circuit rules.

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

A binary operation is written between two operands: **left** on its left and **right** on its right. A unary operation has one operand, to the right of a prefix or to the left of a suffix. A separate optional parameter, **depth**, specifies how deeply to operate on nested values:

| Form | Inputs |
| --- | --- |
| Binary infix | left, depth, right |
| Unary prefix | depth, right |
| Unary suffix | left, depth |

To use an lmx as an operator, its method's structure is checked against the bilateral form first, then the unilateral forms. The predefined constant `PRIORITY` specifies priority. Each side accepts exactly one argument, which may be a whole group or Array.

For example, `(a b c) op (d e f)` supplies method op with two whole groups. In `(a b c) := (a c b)`, the left group has the **PLACE** role, selecting locations to write, while the right group supplies the values to store. Several right-hand groups must first be combined if they are to form one argument of the operation. Each group is itself an LMX Array. The **VALUE** role obtains a value; a name or type role reads the corresponding description. A **retained expression** keeps the written form for execution when the method needs it.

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

The return supplies the address of S. In `10 * Producer\make()`, make runs once, after which its result is grouped as S: `10 * (2 + 3)` gives 50. The reference is needed first, then the numeric value of its group. That demand runs the producer; when its result is unused, determining future argument roles does not by itself call it.

Structural data are non-primitive values: functions, Structures and Arrays. A typed pointer supports its target's operations: it can be used to call a function, select a Structure field or access an Array element. Pointer assignment has the separate rules in [§6.1](#guide-storage). Explicit `@S` supplies the address of Structure S as one argument. An explicit group remains one occurrence until the method requests its contents; an ordinary Array is likewise processed as required by the receiving operation.

<a id="operand-name-priority"></a>
### 3.5 Operator spelling and one selected place

Exact identifiers name the same operations as their operator spellings. Each pair below gives alternative forms:

```lmx
a + b
`+`(a, b)

items[next()]++
`var++`(items[next()])
```

The increment determines its indexed place once, updates it and returns the previous value. Prefix `++var` returns the new value. Here var marks the sole argument position in the operation name. The exact name `` `++counter` `` is one identifier; it is not split into an increment of counter. Address-taking uses `@` without backticks.

`sys\name(identifier)` reads the written identifier itself in the NAME role and returns its bytes. Supplying the name of a pointer variable therefore yields the variable's name, not its target's name. `sys\priority` reads the ready priority of the resolved operation without calling it. Both queries use existing descriptions.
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
call(args := @A; code := @C)
```

`args` supplies input values, while the input declarations still come from C's parent. Selecting the same body by name, path or pointer retains that relationship. For example, `NewContainer: ExistingCode` merely stores a reference to an existing body, ExistingCode, whose parent remains the original Structure. Changing a parent and constructing a new graph by deep copying are separate operations.

In CODE, a form with a head resolves and applies the indicated method. In a data role, the same user form represents a Structure with that name. A receiving operation that needs variable declarations, modifiers or a signature reads the corresponding forms under their contracts. Once the target is selected, an ordinary call, call, a pointer call, a test and a converter use the same execution mechanism.

<a id="method-pointer"></a>
A reference to a method is also a value. The method runs when it is called:

```lmx
@: ptr @myFunc
ptr()
ptr := @otherFunc
```

The first line stores myFunc's address in ptr. The second calls its target. The assignment selects another admitted target. `@ptr` would address the pointer variable's place; it is not a way to read the stored method address. Taking or grouping an address extends no lifetime.

<a id="argument-sequences"></a>
<a id="whole-arguments"></a>
### 4.2 One target receives one sequence

The call resolves one target by name or reference before filling its inputs. Same-named methods require an explicit occurrence, such as `S\[selectIndex()]func()` with a size_t-valued selectIndex; argument types do not choose among those declarations.

Variable declarations in the selected target's DATA specify its input places and their order. An ordinary nested Structure remains a data description; it does not by itself add an argument position.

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

Once the input places are determined, arguments are matched to them in source order. Several separate occurrences must be distinguished from one group:

| Written form | Supplied material |
| --- | --- |
| `f(a b)` | Two occurrences |
| `f((a b))` | One group |
| `f()` | No actuals |
| `f(())` | One empty group |
| `f(S)`, with nonoperator lmx S | S's contents as one group, consumed under the input's contract |
| `f(@S)` | A pointer to Structure S as one argument |
| `f(makeLmx())` | The producer's obtained lmx result, with its group boundary preserved |

Empty and multi-field groups retain their boundaries even when supplied as the sole argument. The grouper can simplify wrappers around one atom, such as `(((1)))` to `1`, but this does not change the number of axes of a typed Array. The argument's role, listed below, determines how to obtain it. A required computation runs once for that argument supply; adjacent expressions retain separate positions.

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

Positional arguments fill the selected target's inputs in order. A named argument can select the next input, allowing the following positional argument to use the next position. If the name selects a different input, all remaining arguments in that call must also be named:

```lmx
f(a := 1; b := 2)
f(a := 1; 2)
```

Here the semicolon closes the short right side of `:=`; it is not a plain separator between values.

If f has inputs a followed by b, both forms supply them with 1 and 2. In `f(b := 2; 1)`, the second input is selected first, so the unnamed 1 is inadmissible: the remaining input must be named explicitly. Positional supply cannot resume after that jump.

An unknown name, repeated supply of one place, an excess argument or failure to meet an input requirement causes the call to fail. An omitted argument differs from an explicit zero. Failure retains the selected target and argument boundaries: it does not select another target or turn several arguments into one structural argument.

<a id="selection-examples"></a>
An explicit argument establishes the selected input instead of using its initializer. A computed default that is not needed therefore remains unevaluated. Requiredness, defaults and obtaining a value from context are checked for the already selected target. In a call through a typed reference, the signature's public names denote known positions in that target; chapter 5 shows this mapping.

When existing descriptions suffice for a check, it precedes computations that can change state. If processing needs a computed lmx, its producer runs to obtain that value, after which processing continues without repeating actions already performed. The result group retains the boundaries described in §3.4. Selecting a native variant chooses an implementation of the same target, not a different method declaration.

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

The return branch specifies requirements for fields x and y. Each execution of a call obtains its own result when CODE executes `return: value`. Bare `return` exits without a value; reaching the end of the body likewise leaves the call without a return value. A signature without a result description specifies a **procedure**.

`catch` groups handlers for failures—named outcomes that transfer ordinary execution to a handler. A catch can contain shared DATA and several child CODE bodies with inputs and results. An explicit call to such a handler returns to its call site like an ordinary method. When a failure is delivered to catch, execution resumes after the whole catch block in the scope where the failure was handled.

<a id="data-and-local-state"></a>
<a id="retained-data-frame"></a>
### 4.5 Active DATA and call-local state

An **activation** is one executing invocation of a method. Its **execution frame** stores working places, and its **namespace** associates visible names with places, values and descriptions. Each invoked CODE has its own local variables, control state and result. Its parent DATA's working places may already exist in an applicable active frame; a nested call then reuses them.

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

The same rule applies at greater call depth and in recursion: after return, the caller sees changes that a nested call made to shared DATA. To retain an earlier value, it can save it in its own CODE local. Nested calls use the active contexts available to them while retaining a separate local part for each invoked CODE.

Reusing DATA retains ordinary argument and requiredness checks. An omitted argument leaves the place's current value or already retained computation description intact. A default, caller lookup or absence is considered only where no source has been established. Shared active DATA therefore does not make optional inputs required.

If a typed Array already exists in DATA, supplying a new Array first checks that their shapes match and saves the required source values, then copies them into the existing storage. Descriptor, parent, declared type, length and storage pointer remain unchanged; initial construction of the Array is a separate operation. A pointer formal receives an admitted reference and can retain a shared target.

Access through child branches can reach a working place in an active outer DATA. A nearer own declaration of the same name shadows it. Inactive intermediate DATA are not initialized during that lookup. Working places belong to their execution context: two independent contexts do not share them merely because they reference the same source graph, and retaining a CODE reference does not prolong a completed frame's lifetime.

<a id="call-frame-20261115"></a>
### 4.6 A written initializer and its working value

For `int: x next()` in DATA, the call retains the initializer description until x is first needed. It then obtains the value and keeps it in that activation's place. Further reads use its current value. Reexecuting that same source declaration can perform the computation again; reading x alone does not.

For `@: fptr getFuncPtr()`, an explicit `fptr("hello world")` first obtains the pointer if needed and then calls its target. Obtaining the pointer itself does not call the referent.

A direct graph path reads the source record. If D contains `int: field getValue()`, it is still a computation description: an int Structure accessible as `D\int`. Accordingly, `@D\int` addresses the declaration. For the working variable x above, `@x` instead obtains its value if needed and addresses its working cell. A primitive declaration with a ready value already stores the typed value itself.

Input declarations are found according to the rules of DATA, CODE and modifiers. Lookup visits the locations prescribed by those rules, rather than traversing every nested branch and reference. If import, copy or merge supplies the needed fields, the namespace obtains them from explicit sources. The method's description remains in the source graph.

An already selected working value or initializer description is retained even if its source field is later replaced. If the working value is a reference, its target may still be shared with the graph: retaining a reference does not create a deep copy. Writing a local of the current call changes only that place. Writing through an admissible reference to a caller place or an explicit graph path immediately changes the corresponding cell under its type and storage rules.

In executable CODE, a nested user form is applied as a call rather than declaring a new nested method. Passing state to another call requires explicit values, references or retained bodies. They retain the context prescribed by their contracts; there is no automatic capture of all locals, and a retained stack address is valid only for its place's lifetime.

### 4.7 An assignment can supply an argument value

Assignment can participate in an expression as a value. It processes its entire right-hand side and returns the value written by that particular assignment. In the following examples, v names an input place of method f:

| Expression | Effect on v | Value supplied to f |
| --- | --- | --- |
| `f(1 + v := 2 + 3)` | v becomes 5 | 6 |
| `f(10 * v := 2 + 3)` | v becomes 5 | 50 |
| `f(1 + (v := 2) + 3)` | v becomes 2 | 6 |
| `f(1 + v := read_once() + 3)`, with read_once returning 4 | v becomes 7 | 8 |

Within f's argument, v selects that call's input. The assignments in the table therefore change its working place, rather than a caller local of the same name or the source DATA declaration. The outer expression remains one actual argument and uses the result of that particular assignment. In the last row, read_once is called once.

`f(v := 2 + 3; 6)` has two actuals: the semicolon ends the assignment's short right side. This is admitted when v is the current first input position; selecting v out of order would require the next actual to be named. Ordinary `v := v + 1` reads the current v on its right side and performs one increment.

<a id="guide-contracts"></a>
<a id="callable-contracts"></a>
## 5. Requirements, names and control

A receiving place specifies a requirement, and **admission** checks whether the supplied value satisfies it. The check is directed from the actual value to the requirement: a more specific type may fit a general input, but that does not establish admission in the reverse direction.

The predicate **satisfies** performs this check. When a value is checked for a particular use, **Consumer** denotes the receiving operations: the fields and actions they actually access are required. An explicit **structural model** requires the entire tree it describes. A method's **signature** specifies another kind of requirement: ordered input types and a result. In each case, admission checks the chosen requirement.

<a id="callable-admission"></a>
### 5.1 A used interface and an explicit model

A model with fields x and y also requires the subtrees it explicitly describes. A candidate must contain every required branch; additional fields are allowed. Adding a lookup method to an input/result model makes that method another required part of the model.

Compare two separate implementations of f: one has inputs `(int: x; int: y 5)`, and the other only `(int: x)`. Once either target has been selected, `f(1)` can pass admission. A call that also supplies `y := 25` needs a target with a y input. This checks a particular call; when an explicit model supplies the requirement, its whole tree is checked. Behavioral `test` checks specified by the contract also participate in admission.

As an Array type example, `[2][3]int` meets the compatible flat requirement `[]int`; the admitted flat input's `length(a)` is 6. Admission preserves the existing value's actual type. A subsequent Array copy has separate destination-shape and storage rules, while pointer transport can retain the original object as an alias.

The complete type description referenced by a TypeRef is shared and immutable. Normalization maps equivalent type notations to the same description and reference. Equal TypeRefs establish type identity; distinct types can also be compatible. An Array's current length, reserved storage and initializer row layout do not by themselves change its type.

<a id="fn-signature"></a>
### 5.2 Describing a callable interface

`Name :: DATA` gives a signature a constant name. Here Name is the name being declared, and DATA is one complete description of inputs and result. Its requirements are read without executing initializers. This creates a call-interface description; the executable body is defined separately:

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

In the declaration of sumPtr, `@SumSignature` checks the already selected method sum for two int inputs and an int result. The method's own data remain in SumContext. The signature matches complete requirements by position, so its names a and b can differ from lhs and rhs:

```lmx
sumPtr(b := 3; a := 2)
SumContext\sum(rhs := 3; lhs := 2)
```

Both calls return 5. Through sumPtr, public name b selects the second position, rhs, and a selects the first, lhs. Right-hand sides are evaluated once each in source order: first for b, then for a. This matters when computations with side effects replace the numbers. This name mapping does not rename sum itself or make lhs and rhs additional names for calls through sumPtr.

Order is significant even when names match:

```lmx
SelectSignature :: (int: count; []char: text; return: int)
```

A method with an int input followed by a character array can match SelectSignature under different parameter names. Reversing those types no longer matches the signature, although a direct named call could supply values in a different order. An optional input or a computed-type input `dynamic: x` occupies its ordinary position. CODE locals, external bindings and internal native parameters do not become signature inputs.

Signature compatibility compares inputs and result, rather than executable body trees. Defaults, requiredness, declared failures and obtaining values from context remain rules of the selected method. A default in the signature template is neither compared as a value nor substituted for the method's default. If an input type is specified by a structural model, that model's named fields remain required.

The distinction from a structural model is visible here:

```lmx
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
```

PrioritySignature requires one character-array input and an int result, so lookup satisfies it. In `priorityCall(name := "+")`, name denotes the query position. A structural model requiring a field named name would check that exact name and would not accept query instead. An additional method or subtree in such a model would also be required. Under either kind of check, PriorityProvider remains the method's actual DATA.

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

The priority of `::` equals assignment priority, while the arrow has addition priority. The arrow signature therefore forms first in fFlat, allowing the outer parentheses to be omitted. A DATA template supplies the same kind of requirements: `int: x f()` contributes int without calling f, and an ordinary nested Structure adds no input. Names and defaults are not part of signature identity.

Both signature descriptions—DATA and type sequences—use the same positional compatibility rule. It applies to storage, argument supply, return, satisfies, signature inspection and constructing adapter methods. A compatible method retains its ordinary calling behavior. Signature names, when present, denote input positions; automatically generated labels such as p0 serve only as a representation. [Signature forms](LMX_semantics.en.md#fn-forms-equivalent)

<a id="removed-builtins"></a>
<a id="shadowing-levels"></a>
### 5.4 Lexical names and nested places

Without special permission, a name is resolved **lexically**, following the written nesting of declarations. A declaration is visible from its position onward in the same scope and nested scopes. An earlier bare name cannot see a later declaration. An explicit path from an already accessible Structure can still refer to a later field or form a cycle, because that path selects graph fields directly.

A distinct declaration at a nested lexical level creates its own place and shadows an outer one. Leaving the nested level reveals the outer place again. When a call is compiled or executed, its frame cannot have two distinct declarations of one variable at the same lexical level, even when their types agree or the later declaration has no initializer. This includes preparing the selected call's DATA, as the [paired example](#graph-data-and-call-validation) shows. The clean graph admits repeated fields of any kind. Reexecuting one source declaration remains ordinary execution.

During execution, the operator `node` supplies the start of a path in the lexical space above the selected method. This starting point stays fixed throughout the activation, including control bodies. The path `D\x` addresses the explicitly named graph object D. [§5.5](#dynamic-binding) describes access to the caller's context.

`const` protects the declaration's established binding in the working frame; its written wrapper remains a separate physical graph node. `immutable` restricts changes to the selected object itself. Obtaining the value through another binding retains these restrictions.

<a id="inline-declaration-control"></a>
Suppose an outer working x contains 5, and a control body declares its own `int: x` without a value. If the actual caller also supplies no x, the inner place remains without a value: a new lexical scope in the same call does not become a separate caller from which to copy the outer 5. Demanding a numeric value detects the absence. Leaving the scope exposes the outer x, still equal to 5.

<a id="binding-places"></a>
<a id="dynamic-binding"></a>
### 5.5 Accessing the caller's context

A visible receiving declaration marked `dynamic` permits caller-namespace lookup ahead of a same-named lexical source:

```lmx
dynamic: int: x
dynamic: x
```

The first form fixes the int requirement. The second is a complete declaration whose type is computed under the rules for an admitted actual or source. In actual DATA, both forms occupy an argument position; in CODE, both create a local variable owned by that call.

In an explicitly typed declaration, the type expression and initial value may also be computed. Such a declaration retains its position, type-computation description and original context during signature matching, **reflection**—inspection of program descriptions—and **partial application**, which supplies some arguments of a future call in advance. Retaining the description does not itself compute the type.

The modifier remains part of the physical graph: a path to the nested x has the form `S\dynamic\x`. Dynamic on the receiving declaration suffices to read a caller value or fill a place belonging to the receiver. To modify the caller's place directly, the selected source declaration must also have dynamic, together with ordinary permission for lexical writes. An explicit path or explicitly supplied reference follows its ordinary access rules.

<a id="binding-autofill"></a>
#### Own input or local

For an input or local belonging to the receiver, sources are considered in order: an explicit argument, then an established value or written initializer. Only when no such source exists may a receiving dynamic declaration be filled from the caller. If that also fails, the value remains absent or the name unresolved. A computed initializer already counts as a source even before it runs.

After filling, the place belongs to the receiver, and subsequent writes modify that place. A caller variable of the same name does not replace an explicit argument or established source. Requiredness and admission still apply. An applicable active lexical DATA place is accessible without dynamic; permission is needed for the additional search in another caller's namespace.

A caller variable initially declared without a value may acquire one in its working frame and then pass it explicitly or through admitted binding. Its original source record remains uninitialized; that source payload has not been created by the local assignment.

<a id="binding-caller-place"></a>
#### External place

Place ownership depends on where the declaration is located. If a visible dynamic declaration belongs to a more distant lexical ancestor, outside the call's own DATA and CODE, an access may select the caller's actual place. An admissible write then changes that cell immediately, and `@x` gives its address. If `dynamic: x` is declared in the current CODE, it is a local variable of that call. An explicit or computed type does not change this distinction.

<a id="binding-fallback"></a>
<a id="binding-chain"></a>
#### A chain of callers

For an external name with dynamic lookup enabled, the search can continue through the available caller chain if no immediate caller place is selected. Lexical sources are considered next. An active outer DATA owner supplies its existing working place. If no such owner exists and only the source graph record remains, it supplies the call with its own working value. When that value is a reference, its target remains shared.

Suppose A calls B, and B calls C. For C to look up a name along that chain, its receiving use must have an applicable dynamic declaration; B need not declare the name merely to forward it. If C obtains its own fallback value, writing it does not change A. If B holds its own copy, C may address that copy; if B is already bound to A's place, C may obtain the same cell. Reading needs no separate source annotation, while a direct dynamic write requires permission from the selected source declaration.

<a id="private-binding"></a>
<a id="private-examples"></a>
This lookup selects a place while retaining separate namespaces and physical parent links. If writing the selected place is forbidden, the operation fails rather than searching for another place or deferring a copy until return. Type, const/immutable, initialization and lifetime rules apply. Internal locals in a native transition do not form another language-level caller.

For computed-type `dynamic: x`, the received typed record carries its actual type. A statically known incompatible use is rejected. The interpreter checks reached operations; native L3 checks outstanding requirements before use. Native L2 uses the actual type information needed by its method core without a mandatory check at every operation. The explicit satisfies predicate remains an ordinary executable check.

<a id="dynamic-fallback"></a>
For example, suppose the lexical graph stores x = 10, and an external receiving declaration permits dynamic lookup. If the caller supplies a place containing 25, a dynamic read obtains 25; explicit `node\x` still reads the source value 10. Another caller containing 40 supplies 40. When no dynamic source is selected, active lexical DATA supplies its current place. Only in the absence of such an active owner does the fallback source record provide the call with its own working value from 10.

<a id="declaration-arguments"></a>
### 5.6 Passing an iteration and a body

A declaration can itself be supplied as DATA for another method to execute. Passing it does not execute the declaration or its initializer. With inputs a then b, `g(int: b producer())` supplies the entire declaration to a. Its internal name b does not select g's input b. `g(b := int: item producer())` selects that input through the outer name and still supplies a declaration named item.

The selected input must admit that Structure. A failure does not retry another input or substitute producer's result. `Producer()` executes as a call when the receiving contract requires its evaluation as CODE; in the DATA role it remains the written Structure.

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

`while` repeats its body while its condition is true. `next` declares the Stop failure with throws, and throws it when position has reached 3. The covering Stop handler in catch ends that loop with break. These control operations consume ordinary conditions and bodies.

`cycles` is declared before numbers, so its bare name is visible in demo. The call supplies two Structures positionally: `int: item numbers\next()` becomes iteration, and the following body becomes body. Sending these arguments makes no extra call to next.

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
    iteration := int(item numbers\next());
    body := (
        item *= 2
        total += item
    )
)
```

The outer names select iteration and body; item remains the name inside the supplied declaration. Positional and named arguments follow [§4.3](#declaration-selection), including when a signature's public names denote the method's input positions. An explicit empty body `()` is passed as one Structure.

A supplied declaration and body retain the context needed to execute them. This does not prolong a completed activation: references to its working places must remain valid under ordinary lifetime rules. Each independent receiving execution has its own context, and nested declarations shadow outer ones in the usual way.

A loop's condition is evaluated at every check. In `(c := getchar()) != EOF`, getchar reads the next character, assignment stores it in c, and the result is compared. With A, B and the end-of-input marker EOF, there are three reads and two body executions; c ends with EOF. Grouping differs in `c := getchar() != EOF`: c receives the comparison's Boolean result. In a method argument, that form must also obey named-assignment rules.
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

Address-taking differs for an lmx reference and an ordinary pointer variable. `@link` gives an ordinary pointer to the same Structure as link; the result has pointer type and pointer translation. For a pointer variable p, by contrast, `@p` gives the address of p's cell, while reading p obtains the target address stored there. Thus `p := @link` assigns the Structure's address without copying its header or adding another pointer level.

To take a graph field's address, write `@node\x`. Parentheses immediately after `@` give the contents of a Structure named `@`: for example, `@(ptr)` and `@: ptr` write the same Structure. Executed as CODE, that form declares pointer ptr. Thus `@(node\x)` is not parenthesized address-taking for the field.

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

These are independent variants. An anonymous form creates an Array value; a named form also gives it a variable name. In the examples, Model denotes an existing admissible value, and references to it retain the same target. `[]@int` means an array of pointers to int, `@[]int` a pointer to an int array, `[][]int` an array with two axes, and `@@int` two pointer levels. In the following table, T denotes an element or target type, and N a number:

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
[2]Struct: var [a b]
[]Struct: var [a b]
```

Here Struct is an element requirement and a through e are existing admitted values. The named and anonymous length-two forms construct values with the same written requirement. `[2]Struct: var` without an initializer immediately allocates the fixed descriptor and storage for two elements, whose primitive values need not be initialized.

A dimension may be an expression: `[][width + 1]int`, `[rows()][cols()]int`, `[][sizes[axis]]int` or `[][length(row)]int`. When that TYPE requirement is used, the dimension expression has the VALUE role: a number must be obtained. Calls to rows and cols or indexing sizes perform that task without adding axes. Each result is obtained once in source order; an absent, negative or non-integral dimension is erroneous.

The similar-looking write has a different receiving role:

```lmx
Struct[2]:= [a b]
```

Here Struct denotes an existing indexable value: the statement changes its third element. The single token `:=` selects assignment, whereas a sized-type declaration would use the colon form. The TYPE or VALUE/PLACE role is therefore known before evaluation; no trial indexing is needed to determine it.

### 6.3 Storage, length and indexing

A constructed Array has its own descriptor, a record describing its storage. If all dimensions are specified, including zero dimensions, storage is allocated immediately and remains fixed; it has no separate capacity. With at least one unspecified axis, the Array is dynamic. Its storage reserve is proportional to the written axes, but the language does not prescribe a numeric multiplier.

**Capacity** is the number of elements for which a dynamic Array already has reserved storage. When it equals the length, the separate reserve record may be absent and `sys\capacity` returns length. A larger reserve uses an optional capacity record. The query does not apply to a fixed Array.

Here S denotes the supplied Array or an already obtained reference to it. `sys\resize(S,n)` changes a dynamic Array's size under its original type and written axis constraints. `sys\reserve(S,n)` changes reserve. Storage may move while descriptor identity and TypeRef remain. A saved raw L2 storage address is not repaired by that move; an L3 element reference retains the Array descriptor and index instead.

Typed Array assignment copies admitted elements into existing destination storage. It checks exact shape and saves demanded right-side values before writing. Descriptor, parent, TypeRef, length and storage pointer remain unchanged; resize is explicit. Passing an Array as an input for the first time constructs its receiving place, while later writes into active Array DATA use this copying rule.

The elements of `[]@` store raw addresses; an address alone does not guarantee that it points to a typed value record. The Array's type is determined by its complete declaration head. The variable name, initializer rows and reserved storage are not part of type identity. Admission retains the source's actual type; checking its current length does not by itself turn it into a type with a stricter dimension requirement.

Indexing uses the selected Array and its element requirement. A negative scalar index is invalid; negative slice bounds count from the end under their slice contract. Backward raw address offsets use pointers. Adjacent coordinate indices are reduced to a linear index: L3 and interpreted L2 check the final element, while native L2 adds no automatic check. Required dimensions come from TYPE plus current length where uniquely derivable, not from remembered initializer rows.

**Map** applies the selected method element by element at a specified Array depth. Depth is an optional signed integer. For ordinary Map, an omitted or explicitly zero depth selects the maximum; a positive N covers N outer logical axes and must not exceed the rank. At the chosen level, the base method receives the cell directly, without another automatic Map.

For an operation as a whole, omitted depth means that operation's own default, so absence is retained separately from the number 0. A user method may define other depth rules or use no Map at all. The signed parameter form allows such contracts; standard Map's nonnegative and rank limits are not universal syntax restrictions.

Pointwise assignment `:=` and **slice assignment with broadcasting**, `.:`, remain distinct methods. Broadcasting aligns RHS axes with the destination from the right: each extent must match or be 1, while the destination shape stays fixed. Changing depth does not turn one method into the other. See the [detailed slice contract](../docs/spec/TERNARY_AND_SLICES.en.md#slice-values) and [Array and depth contracts](LMX_semantics.en.md#arrays).

<a id="reflection-examples"></a>
<a id="header-receivers"></a>
### 6.4 Inspecting a value

An Lmx Array or Structure has a primary header: **parent** stores its parent, **length** its element count, and **storage** the address of its element storage. The methods below read these properties. Native implementation data and an optional dynamic Array reserve are stored in separate tables. In the forms below, S denotes a supplied Array value or an already obtained Structure reference.

| Method | Result |
| --- | --- |
| `parent(S)` | Actual parent |
| `length(S)` | Current element count |
| `sys\storage(S)` | Storage address |
| `sys\native(S)` | Registered native implementation descriptor, or 0 |
| `sys\capacity(S)` | Dynamic capacity, or length when its reserve entry is absent |

All five no-argument forms select the current call's DATA, including inside control bodies. CODE needs an explicit argument. These resolved methods keep their contracts in DATA and CODE; simply storing their source forms does not execute them. Reading metadata neither compiles nor invokes native code.

`D\length` selects the user field named length in D, while `length()` returns the element count stored in the current DATA header. The method reads that stored length field directly. All lmx links to one target refer to the same header.

<a id="get-descriptor"></a>
For an ordinary Array or Structure S, `sys\descriptor(S)` returns a Structure containing the addresses of the three header fields. In C terms, their types are `Lmx **`, `size_t *` and `void **`: the addresses of parent, length and storage respectively. Omitting S selects current DATA. The result refers to S's actual header; type, shape, native implementation and reserve information remain in their separate descriptions.

Let d hold that result, n be a new length, and p another address of a length field. Then `\(d\length) := n` follows the stored address and changes S's length. In `d\length := p`, the pointer in d itself changes. Writing the length directly allocates no memory: it must preserve type, fixed-size or dynamic-capacity constraints. `sys\resize` provides a coordinated change to dynamic storage.

<a id="get-type-descriptor"></a>
### 6.5 Inspecting a type

`typeof` and `sys\typeof` return a TypeRef, a reference to the value's type description. For an ordinary Array or Structure, `sys\descriptor` exposes header fields; for a system TYPE description, it returns that immutable description itself. In the following example, obj is a typed Array.

```lmx
[]int: obj [1 2 3]
@: savedType sys\typeof(obj)
@: valueFields sys\descriptor(obj)
@: typeInfo sys\descriptor(savedType)
@: currentTypeInfo sys\descriptor(sys\typeof(obj))
@: primitiveTypeInfo sys\descriptor(int)
```

Here `valueFields` contains addresses of the ordinary obj's header fields. `savedType` already points to its canonical type description, so `typeInfo` and `currentTypeInfo` denote that same description. It provides primitive or element storage information, Array rank, declared axis constraints and type compatibility.

The type-description branch of `sys\descriptor` is selected for a system TYPE object. A similar name, capitalization or set of fields does not turn a user Structure into such a description, and an arbitrary integer is not a TypeRef. The query retains the type's declared constraints: unspecified axes remain unspecified.

When an Array requirement is used as TYPE during compilation or execution of an affected call, normalization obtains its canonical description. This includes a pointer's target type, as in `@[]int`. The pure graph can simply store such a requirement; writing it does not run normalization or dimension expressions. Obtaining a pointer type description also neither constructs the target Array nor runs its initializer. Admissible finite rank and pointer depth are retained in full.

Admissible reserve and resize operations retain the Array's type, so a saved TypeRef agrees with a fresh query. Rebinding a pointer or replacing a graph value may select another value for a new query; the old type description remains unchanged. Address and reference-place queries follow their own rules without automatically following an entire pointer chain. System TYPE objects have a finite description of their own type: `typeof(typeof(obj))` uses those ordinary links and permitted graph cycles rather than creating an endless chain of new descriptions.

<a id="system-indexof"></a>
### 6.6 An index, an occurrence and a name

In `sys\indexof(field parent)`, field is the reference to find, and parent is the container to search. The method returns the physical position of its sole immediate occurrence. No occurrence or several occurrences make that request invalid. The form `sys\indexof(field index parent)` additionally specifies which occurrence to select, counting from zero.

If one reference appears at physical positions 2 and 5, occurrence 1 gives physical index 5. Both forms require parent explicitly; there is no zero-argument form. Lookup uses reference identity, not equal names or primitive values, and follows no nested links. Structure and a raw pointer Array use the same immediate-element access; no additional reverse-index table is required.

A system method can obtain a name from a known address. Reverse lookup needs a scope and, for repeated names, an occurrence choice. During compilation, the graph's occurrences are catalogued in a database, where name search returns all matches. `sys\name(NAME)` remains the separate operation that returns the written identifier token.

Let newField be an existing named Structure. `struct[5] := @newField` places a reference to it in struct's sixth cell while retaining newField's existing parent. To change only the parent, use `sys\changeParent(@Struct, @Parent)`, where Struct names the Structure being changed and Parent names its new parent. `moveField` moves the field, updating its placement and parent while retaining its existing name. Moving an already named Structure therefore needs no new name registration; associating an address with a new name is a separate core operation.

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

A declared Structure's name retains its established frame binding. An explicit path such as `D\const\Inner`, however, follows physical graph fields, so working-frame modifiers do not apply to those steps. The selected value's own immutable protection remains in force.

Two kinds of write also differ. A named write to a graph field preserves the selected place's type. A direct write to a storage cell replaces the address held there under the current execution mode's Array rules; the previous target record's type is not imposed on the new target. Inner being visible from Call does not by itself make Inner an immediate child of D.

<a id="guide-composition"></a>
<a id="composition-examples"></a>
## 7. Composing values and methods

A Structure's slots hold addresses. Copying those slots shares their targets; copying the used graph can create independent state. The choice becomes visible when one of the values changes.

<a id="field-streams"></a>
### 7.1 Copying slots

`copy` receives one whole source, conventionally through `@Source`. It contributes the stored addresses to distinct receiving slots without duplicating the addressed records or changing their parents. Here the pointer declaration explicitly consumes the copy result into a new group:

```lmx
Source:
    int: x 5
    int: y 8

@: destination (copy(@Source))

[]@: sourceSlots @Source
[]@: destinationSlots destination
```

Initially the corresponding slots hold the same addresses. `destinationSlots[0] := sourceSlots[1]` changes destination slot 0 to address Source's y record. Its slot name remains x, while Source slot 0 is unchanged. A later named write `destination\x := 9` therefore changes the shared record also read as Source's y.

The names belong to the owning slots, rather than their shared primitive record. In the example, `@: destination (copy(@Source))` obtains a new group of slots with shared target values. Storing `Destination: copy(@Source)` as data would retain copy as a written Structure: reading the graph directly does not compute its result.

<a id="stream-grouping"></a>
A source argument follows the ordinary grouping contract. `@Source` supplies the source Structure's address as one argument; a nonoperator lmx preserves its group boundary, including after computation. The method determines how to read the source's fields. A raw `[]@` is not implicitly narrowed to lmx. `copy` requires one source, merge at least two and import at least one; grouping does not change those counts.

<a id="import-selection"></a>
`import` selects original root constant declarations and retains their targets and parents. Preparing or executing a call rejects a second distinct declaration of one variable at the same lexical level in its DATA or CODE, including declarations consumed from import or another received field sequence. The clean graph itself can store repeated Structures, literals and other fields; `struct\[index]field` selects an occurrence with any size_t-valued expression as index. This differs from compatible replacement of one model slot during merge.

<a id="copy-relations"></a>
A copied method pointer still calls the original target with its actual DATA owner. Putting it in another container does not reparent it or capture its activation. An explicit `sys\changeParent` changes the one existing target observed through all its aliases.

<a id="factory-result"></a>
### 7.2 Building independent results

`merge` creates an independent copy of the used graph while retaining its relationships. One shared map records the copied node corresponding to each source node. Two references to the same target therefore lead to one copy in the result, and a cycle remains a cycle. Required lexical owners are copied through the same map. Model fields retain their order; a later compatible source can replace a value in a model field. The source graph is preserved.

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

In each result, the copied read uses its own copied DATA owner, whose payload is 10 or 20. The outer result group only holds references in its own cells. It neither repeats the deep copy nor becomes those methods' parent.

An already qualified `independent: immutable` branch may share its original address: that branch is immutable and has no external lexical parent. Reuse is subject to the required preliminary checks. Mutable methods and required lexical owners are copied; reusable native implementations can remain machine references. `copy` and merge operate on the graph: they do not capture a stack frame, prolong stack-address lifetimes or start compilation.

A returned lmx retains its group boundary; the caller obtains its value or reads its fields under the selected receiving contract. If the result is a pointer, its use follows the pointer rules and the receiving operation's contract. `@pointerVariable` addresses that variable's cell; it does not read the target already stored there.

<a id="library-examples"></a>
<a id="general-receiver-guide"></a>
### 7.3 Working with returned values and methods

Standard methods are available through the kernel's ordinary constant namespace. Word names use lowerCamelCase; symbolic names use exact identifiers in explicit method calls. Each method receives its target's actual parent DATA and follows ordinary admission and failure handling.

A Structure provides a reference sequence through `length(S)` and `S[i]`. It can therefore represent a list (**List**) or hold initial arguments of a future call for partial. Dense primitive Arrays retain their own physical element layout.

**Maybe** holds either a present value or absence. **Result** holds a successful value or failure data. An Array instead holds a sequence of elements. These families can share a structural representation but follow different processing rules. Capturing a whole value retains a nested Array as one value and preserves the target of a reference result.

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
@: result trampoline(first)
int: answer \result
```

```lmx
int: answer \trampoline(first)
```

The call binds more tightly than prefix dereference: trampoline first obtains its result, then the leading backslash reads the returned typed record.

A declared failure must either be handled by an applicable catch or propagated through the caller's throws. `throws: copy(@Steps\throws)` reuses a ready finite failure list from Steps without installing a handler. A generic method that calls different targets under one static failure list transports their failures through **FxCallFailure**, whose wrapper retains the original failure name and data. A constructed method that retains one target's exact contract also retains its original declared failures. Details are in the [methods chapter](LMX_semantics.en.md#functional-receivers).

The [functional examples](../docs/spec/patterns/09_functional_computation/README.md) show Maybe/bind, trampoline, bracket and partial application in larger programs, including comparisons with solutions in other languages.

<a id="unified-20261122"></a>
### 7.4 Selecting and combining a sequence

Assume Positive\run is an admitted predicate that accepts positive integers:

```lmx
[]int: values [1 2 3]
@: selected compress(source := values; mask := values > 1)
@: joined concat(parts := (values, values))
@: found index(items := values; accepts := @Positive\run)
```

The mask `values > 1` selects 2 and 3. `concat` places the two values sequences end to end. `index` finds the first position whose value Positive\run accepts: on success, Maybe holds the index; with no match, it represents absence. Element selection preserves the original dense int storage.

An absent matching position and an empty sequence are different results. In the first case, index returns a Maybe without a value; in the second, the Array itself exists and contains zero elements. For example, `[]: pending` creates a dynamic untyped Array descriptor with element size `sizeof(unsigned char)`, while `[]int: []` is an empty Array of int elements.

Array transport retains the distinction from [§6.2](#sized-array-declarations): `[]@int` specifies pointer elements, whereas `@[]int` specifies a pointer to an Array. In the first case, the elements themselves are addresses; in the second, one address supplies the whole existing Array.

### 7.5 Composing a Pattern

A **Pattern** is a value describing a match. Ordinary operands can combine smaller patterns:

```lmx
wholeMatch(utf8Text("AB-09"), ((within("A", "Z") times 2) then "-" then (asciiDigit times 2)))
```

This Pattern requires two letters from A to Z, a literal hyphen and two ASCII digits. `utf8Text` reads input as Unicode scalar values, each of which may occupy several UTF-8 bytes. `wholeMatch` checks the entire input. AB-09 matches all three parts of the description.

Building a Pattern and matching text are separate operations. The string supplies literal input for matching. The Pattern is built with the same expression, grouping and consumption mechanisms as the earlier arithmetic and method examples. [Sequences and Patterns](../docs/spec/CORE_SEQUENCES_REGEX.en.md)

<a id="guide-messages"></a>
<a id="message-examples"></a>
## 8. Messages and program execution

A **Message** is an isolated graph with its own data and ownership rules. It may be non-executable, such as a letter or template. An executable Message is created as a **Thread**, also called **L3Thread** in the runtime: an actor with sequential execution. A letter it receives remains data and does not by itself create another actor.

Records owned by a Thread reside in its **arena**, a storage region. Execution is divided into **turns**: at most one such segment of work is active for an owner at a time. Different owners can run in parallel. A logical Thread need not have a dedicated operating-system thread; the platform can schedule turns while retaining their sequence. [Ownership and scheduling](LMX_semantics.en.md#messages)

<a id="root-entry"></a>
### 8.1 Starting the program

The program root, denoted R0, starts as an ordinary L3Thread. Its entry is a procedure without DATA or user arguments. Local variables and calls inside root CODE follow the rules already described.

Launch parameters configure the runtime. To pass values to a running root, a supervising parent sends it an ordinary Message. This supervision relationship is separate from a Structure's lexical parent.

Running root code or a handler can call `Example\run()`; that method's DATA remains its actual parent, Example. Accessing the root graph itself requires a reference. If child already holds a reference to an immediate child of the root, `parent(child)` returns a reference to the root. The designation R0 does not introduce a universal source name for the root; neither `node` nor no-argument DATA queries provide that reference.

The successful version of the Inner example in [§6.7](#data-name-and-explicit-path) can report its result from root code with:

```lmx
send: exit(exit_code: a; stdout: ""; stderr: "")
return
```

Here a is 7, so the message carries exit_code 7. In the version with Inner below const, the result-consuming call fails before reaching these lines. Sending a result does not alter the earlier call's DATA or result requirement. [Root entry](LMX_semantics.en.md#source-entry-profiles)

<a id="message-conversion-context"></a>
### 8.2 Conversions belong to a Message

A receiving requirement can use the conversions available in its current Message. Delivery does not automatically import the sender's conversion context.

For illustration, let a denote a user requirement. Message A may provide a route `a → int`, while Message B provides `a → String`, where String denotes the application's string type. These arrows schematically show conversions: the available route depends on the current Message. Likewise, converting Foot values to Meter values—feet to metres—does not by itself establish satisfies between two arbitrary Structures.

Input and output conversion are separate. A call that supplies int to a double input and consumes the result as int may require both `int → double` and `double → int` in the current Message. One route does not imply the other.

<a id="post-transport"></a>
### 8.3 One request and several deliveries

The `post` method connects a request to the recipients of its reply. `ask` specifies the request and `answer` specifies reply recipients; the originating Message retains the relationship between request and reply. Before publication, targets must be selected and arguments bound for the whole post under ordinary call rules. All answer recipients are prepared before ask is sent.

Suppose three getPixel requests are sent and each result has three answer destinations. The target executes three requests, produces three original replies and delivers those replies nine times. A failed delivery of one request does not stop the others.

On delivery failure, **undelivered** receives the original request's already prepared arguments. A declared failure is sent to the applicable catch. Timeout is measured from the original send: with a threshold of 500 ms, a reply may be observed at 512 ms, but the threshold remains 500. Such a late reply is not automatically discarded. [Post contract](LMX_semantics.en.md#thread-message-api)

<a id="guide-live-program"></a>
## 9. Editing, persistence and external interfaces

A running program contains a source graph, active execution frames and compiled implementations. Each has a distinct role. The graph retains the written structures. A frame holds the current working values and bindings of a call. A native implementation executes compiled behavior for a selected callable occurrence.

An explicit graph write changes the addressed record immediately. A subsequent direct read sees that change under the ordinary alias and execution-order rules; subsequent interpretation reads the changed graph too. The write does not automatically replace values already established in an active frame. Updating compiled behavior has its own explicit compilation and turn boundary.

<a id="native-structures"></a>
<a id="binding-executors"></a>
### 9.1 One call model across execution paths

**Native execution** runs compiled machine code; **interpretation** reads the graph. Calls can cross between them in any direction: native → native, native → interpreter, interpreter → native or interpreter → interpreter. Each path retains the selected places and observable actions. Entering a call does not require copying its body or environment.

A call's own value can be passed as an ordinary machine parameter of the required type. **Transparent binding**, meaning direct access to the caller's place, passes the address of its actual cell. A fallback source without an active owner instead creates a separate working place for the call, while applicable active DATA supplies an existing one.

Native code retains these distinctions. Machine locals do not need an arena record `{type value}` for this purpose. Different input and binding contracts can produce different C signatures, and known native methods can call one another directly in C.

A transparent reference is valid only for its selected place's lifetime. Suspension through yield retains that binding; resumption does not select a same-named place in another caller. Writes to own locals remain local, while an admissible transparent write changes the caller's place immediately.

<a id="flush-receiver-contract"></a>
<a id="direct-access-cache"></a>

Explicit operations change the source graph. Working values and namespace bindings belong to their execution context, so return and the end of a turn do not copy locals into the graph. A later pass over the same expression obtains values again on demand. Previously established admission results apply only while their checking conditions remain valid, as described next. A changed graph is compiled by the explicit call in §9.3.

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

For operations on dynamic values, the interpreter in either profile and native L3 use a checked sys method: its wrapper performs the required satisfies checks and propagates specified failures through throws. Native L2 calls the method's core without that wrapper, using the value's actual type information. Mandatory conversions remain in both cases. Established interface compatibility does not replace requirements on a particular value; checks concern the values and operations to which the requirement applies.

The core can retain a completed type-pair check in a table: “this actual TYPE satisfies this receiving TYPE.” Direction matters; the reverse check is a different pair. A result for stable complete requirements can be reused, including across calls, while the same type and conversion context remains applicable. It neither stores a concrete field map nor replaces range, value, lifetime or access checks. A recursive pair check that is still in progress cannot yet count as successful.

### 9.3 Compiling a changed graph

`sys\check`, `sys\checkL3` and `sys\translate` execute neither application code nor test. If S names the selected program Structure, compiling it through `sys\compile(@S)` includes these steps:

1. Build the clean graph by grammar and check the calls affected by the compilation.
2. Translate it to L1/C, the intermediate representation used for native compilation.
3. Run the required build/test phase by interpretation on the graph being accepted.
4. After success, compile and link machine code, register the result and return diagnostics.

The interpreted build/test phase follows the ordinary contracts of its reached methods. A checker can call a candidate. This phase neither starts S's application entry nor recursively runs every test found in nested DATA. If a check fails, machine compilation stops; effects of code already executed are not rolled back. A test needing isolation must request its own copy.

<a id="native-merge"></a>
### 9.4 Selecting the new implementation

Native implementation descriptors live in an arena table keyed by Structure address. Compilation adds no native field to the Structure. A named signature description creates no entry in that table.

`copy` and merge may retain permitted reusable machine references, but do not implicitly compile an implementation or register a new call-table binding. Explicit compilation or restoration supplies that binding. A shared machine address also does not replace a callable occurrence's own lexical links and DATA owner.

A graph write leaves the existing native implementation in place, without automatic invalidation or change tracking. For example, suppose compiled method A directly calls compiled method B. To guarantee an updated call, compile a unit containing the relevant code of both methods. Recompiling B alone does not guarantee a change to the direct call already emitted in A.

`sys\endturn()` runs the registered finally blocks of cleanup actions and exits to the normal turn boundary. `catch` does not intercept it, and execution does not return to that call site. It does not itself finish the Message or Thread, compile code or publish locals.

Successful explicit compilation followed by the boundary guarantees the updated implementation at the next entry. Before that boundary, the point at which updated machine code becomes active is unspecified. This qualification concerns executable implementation selection; explicit graph reads and subsequent interpretation already observe graph writes. [Compilation and turn boundary](LMX_semantics.en.md#explicit-compilation)

### 9.5 Saving state and finding source fields

If S names the selected Thread, `sys\toLmx(@S)` saves it and the serializable contents of its arena tables, including native and call tables. On a same-platform restart, saved module and entry identifiers allow ready binaries to be reused without translation. The operation does not silently add those tables to an arbitrary Structure. R0 is one possible saved Thread, not the only persistent root.

Names can repeat, so a text query needs a scope and, when necessary, an occurrence choice. Compilation catalogues graph occurrences in the database; a name search can return every matching occurrence. A known address instead permits a direct name query, as described in [§6.6](#system-indexof). The catalogue does not turn names into globally unique addresses.

The kernel itself is written in LMX. Its methods are available through ordinary graph paths. The isolation boundary is the Message: access to another owner's mutable graph follows the message-exchange rules.

<a id="tables-and-registries"></a>
### 9.6 Mapping tables

A **Table** is data read by a selected method. For example, `u8 → "uint8_t"` may specify a type's C spelling, while `plus[decimal][int] → decimal_int_add` may select an addition implementation for the decimal/int type pair. The arrows here show table mappings. The reading method's rules determine source priority, conflicting-entry handling and the marker for a missing cell.

### 9.7 Shared source-processing rules

Every execution path uses the same parsing of the source form. The main LMX parser contains a square-bracket subparser, which delegates expressions and `{...}` regions to the main parser and resumes at its returned position. After parsing, one shared semantic grouper determines how expressions are composed. Machine-code generation and call-argument preparation both use its result, preserving the same grouping and argument boundaries. [Parser and grouper](../docs/spec/EXPRESSION_ALGORITHM.md#single-parser-and-grouper)

For the full language contracts, continue with [semantics](LMX_semantics.en.md). The [grammar](LMX_grammar.en.md) gives the source forms, and the [comparative pattern examples](patterns.en.md) apply them in larger programs.

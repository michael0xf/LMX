# Basic operators

[All operator groups](../operators.en.md)

This page lists symbolic operations, common methods and structural forms in Lingvamyxa (LMX). The graph retains them as data. Their effect follows from consuming that form as an Expression, CODE, TYPE or another method input.

## 1. Expressions and numeric operations

A binary operator receives one left and one right operand. Either may be a whole group or Array. Operators with C counterparts retain the same relative precedence and associativity; additional and user-defined operations extend that table.

| Form | Action |
| --- | --- |
| `a + b`, `a - b` | Addition and subtraction. |
| `+a`, `-a` | Unary plus and negation. |
| `a * b`, `a / b` | Multiplication and division under the operands' numeric contract. |
| `a % b` | Remainder. |
| `a ** b` | Power; a chain groups to the right: `2 ** 3 ** 2` is 512. |
| `a = b`, `a != b` | Equality and inequality. |
| `a < b`, `a <= b`, `a > b`, `a >= b` | Ordering comparisons. |
| `a & b`, `a \| b`, `a ^ b` | Bitwise AND, OR and XOR. |
| `~a` | Bitwise inversion. |
| `a << n`, `a >> n` | Bit shifts. |
| `!a` | Logical negation. |
| `a && b` | Logical AND; the right side is needed when the left side is true. |
| `a \|\| b` | Logical OR; the right side is needed when the left side is false. |
| `condition ? yes : no` | Evaluate the branch selected by the condition. |
| `linear(expression)` | Evaluate operations from left to right at the current grouping level. |

Power binds more tightly than a unary sign on its left and accepts one on its right: `-2 ** 2` means `-(2 ** 2)`, while `2 ** -2` means `2 ** (-2)`. Ordinary operations on Arrays work elementwise.

```lmx
int: normal 2 + 3 * 4
int: sequential linear(2 + 3 * 4)
```

Here `normal = 14` and `sequential = 20`. Nested groups retain their own boundaries in both cases.

[Expression and precedence](../LMX_semantics.en.md#assignment-inside-expression) · [Operation-form contracts](../../docs/spec/OPERATION_FORMS.md)

## 2. Addresses, places and assignment

| Form | Action |
| --- | --- |
| `@value` | Obtain the address of the selected place; for an `lmx` link, obtain a pointer to its target Structure. |
| `\pointer` | Access the place addressed by the pointer. |
| `object\field` | Select a graph field by name. |
| `object\[n]field` | Select zero-based occurrence `n` of the name `field`. |
| `array[i]`, `array[i][j]` | Select an element by Array indices. |
| `array[start:stop:step]` | Select a slice with an exclusive stop boundary. |
| `place := value` | Write to the selected place and return the written value. |
| `places := values` | Match a group of places to a group of values; obtain all values and check the count before the first write. |
| `+=`, `-=`, `*=`, `/=`, `%=`, `**=` | Apply the corresponding numeric operation and write the result to the left place. |
| `<<=`, `>>=`, `&=`, `^=`, `\|=` | Apply a shift or bitwise operation and write to the left place. |
| `++place`, `--place` | Change the place by one and return its new value. |
| `place++`, `place--` | Change the place by one and return its previous value. |
| `slice .: values` | Assign to a slice with broadcasting. |

Compound assignment and increment select their place once. In `destination := source`, an Array retains its descriptor while elements are copied into its storage. Broadcasting aligns right-hand axes from the right: each corresponding extent must equal the destination extent or be 1.

```lmx
ScalarFill:
    return: @
    run:
        throws: copy(@`.:`\throws) copy(@slice\throws) copy(@`:=`\throws) ReceiverIndex
        []int: values [3 4 5]
        values[:] .: [7]
        values[1] := 8
        return: values
```

`ScalarFill\run()` returns `[7 8 7]`. [Source example](../../docs/spec/examples/assignment_forms/005_scalar_fill.lm3).

[Addresses and assignment](../LMX_semantics.en.md#lmx-link) · [Paths](../LMX_semantics.en.md#references) · [Slices](../../docs/spec/TERNARY_AND_SLICES.en.md#slice-values)

## 3. Array and matrix forms

| Form | Action |
| --- | --- |
| `A [+] B`, `A [-] B` | Add or subtract whole matrices. |
| `[-] A` | Negate a matrix. |
| `A [*] B` | Vector, matrix or batch product. |
| `A [\] B` | Solve `A X = B` for X. |
| `A [/] B` | Solve `X B = A` for X. |
| `A [**] p` | Integer power of a square matrix. |
| `A [=] B`, `A [!=] B` | Compare whole matrices and return one Boolean value. |
| `A [* ()] B` | Outer product: the linked-axis list is explicitly empty. |
| `A [* i:j] B` | Link axes i and j and sum over their shared coordinate. |
| `A [op i=j] B` | Retain the linked axes' shared coordinate in the result. |
| `A [op i*j] B` | Combine two independent coordinates into one axis. |
| `[+ axis:] A`, `[* axis:] A` | Sum or product along the selected axis. |
| `[+ :] A` | Sum over all axes. |
| `[+ i:j] A`, `[* i:j] A` | Sum or product along the diagonal of the selected axes. |
| `[* i=j] A` | Select a diagonal without reduction. |
| `[* -> axes] A` | Permute axes. |
| `A .(d)op B` | Pass the `depth` parameter to the operation. |
| `fuse(expression)` | Execute the expression through a selected supported fused-evaluation plan. |

Here `op` is the selected method and `axes` is a list of axis numbers. For standard Map, positive depth d traverses d outer axes; explicit 0 selects maximum depth. An absent modifier preserves the operation's default: `A * B` multiplies elements, while `A [*] B` multiplies matrices.

Axis indices start at zero. `[\]` requires A to be square and nonsingular; `[/]` requires that of B. Factorization, inverse-matrix and matrix-function methods belong to `math\linear`.

[Array operations](../LMX_semantics.en.md#array-operations) · [Full matrix contracts](../../docs/spec/TENSOR_EXPRESSIONS.md#matrix-contracts) · [Depth](../../docs/spec/OPERATOR_DEPTH.en.md)

## 4. Types, signatures and calls

| Form | Action |
| --- | --- |
| `T: name value` | Describe a place requiring T and its initializer; in CODE, execute the declaration. |
| `T: name` | Describe a place requiring T without an initial value. |
| `@: name value`, `@T: name value` | Declare an ordinary or typed pointer. |
| `[]: name`, `[]T: name`, `[N]T: name` | Declare an Array without an explicit element type, a dynamic typed Array or a fixed typed Array. |
| `@T`, `[]T`, `[N]T` in TYPE role | Construct a pointer or Array type description. |
| `nil: T` | Represent absence of a value of primitive type T. |
| `Name :: description` | Create a named positional signature from one description of inputs and result. |
| `A -> (... R)` | Construct a signature description from input types followed by the result type. |
| `method(args)`, `method: args` | Call a method with the supplied arguments when consumed as CODE. |
| `call(@Code)` | Call the specified body without explicit arguments. |
| `call(@Arguments @Code)` | Call the specified body with arguments from the supplied container. |
| `return: T` in DATA | Describe the result type of a child method. |
| `return: value` in CODE | Finish the current call with a result; bare `return` finishes without a value. |

A method's DATA is its actual parent. A terminal primitive field retains its type together with its value; executing an Array declaration creates its descriptor even without an initializer.

```lmx
SumData:
    int: a
    int: b
    return: int

SumSignature :: @SumData
```

`SumSignature` describes two `int` inputs and an `int` result. The structural description `SumData` is supplied whole through `@SumData`.

[Declarations](../LMX_semantics.en.md#receiver-args-only) · [Signatures](../LMX_semantics.en.md#fn-signature) · [Calls](../LMX_semantics.en.md#structural-call)

## 5. Conditions, loops and exits

| Method or form | Action |
| --- | --- |
| `if` | Evaluate a condition and execute the body when true. |
| `else` | Execute the alternative body of the immediately preceding `if`. |
| `match` | Select a branch under the chosen Pattern family's contract. |
| `while` | Test the condition before each iteration. |
| A body closed by `until` | Execute the body, then repeat while the final condition is false. |
| `for` | Run initialization, then repeat the condition, body and step. |
| `each` | Obtain successive elements from a container or iterator. |
| `break` | Leave the nearest loop or an explicitly specified valid region. |
| `continue` | Proceed to the next condition check, step or element according to the loop kind. |
| `redo` | Repeat the body without advancing the loop. |
| `yield` | Produce a value and suspend the activation until resumed. |
| `retryable` | Establish a region that can be restarted. |
| `retry` | Restart the nearest or explicitly named `retryable` region. |
| `finally` | Register an action to run when leaving the region. |
| `throws` | Describe the method's finite set of named recoverable failures. |
| `throw` | Finish the call with a named failure and its supplied data. |
| `catch` | Group named handlers under shared DATA. |

Registered `finally` actions run in reverse order on exit. `retry` retains the current working values and effects already performed.

[Control methods](../LMX_semantics.en.md#branches) · [Exits](../LMX_semantics.en.md#exits) · [Failures](../LMX_semantics.en.md#exceptions) · [Retry and suspension](../LMX_semantics.en.md#suspension)

## 6. Requirements and qualifiers

| Method | Action |
| --- | --- |
| `satisfies(candidate, requirement, Consumer)` | Check Consumer's used fields at every explicitly used nesting level and primitive compatibility under the actor's table, then run the specified `test`; cache the result. |
| `test` | Define an analytical check of a value or behavior to run during `satisfies`. |
| `required` | Check that the required place has a value. |
| `dynamic` | Permit contract-defined binding to the caller's context; `dynamic: name` declares a place with a computed type. |
| `const` | Protect a binding against assignment. |
| `immutable` | Protect a value through every reference to it. |
| `independent` | Construct an independent structural root with `parent = 0`. |

Each actor has a conversion table inherited by child actors. Compiled L2 calls `satisfies` explicitly; the interpreter and L3 perform the specified automatic checks.

[Requirements and complete T01](../LMX_semantics.en.md#three-argument-satisfies) · [Qualifiers](../LMX_semantics.en.md#qualification) · [Dynamic](../LMX_semantics.en.md#dynamic-binding)

## 7. Graphs, composition and inspection

| Method | Action |
| --- | --- |
| `copy(@Source)` | Obtain new slots retaining the stored target addresses and their parents. |
| `merge(@Model @Values)` | Deeply compose at least two sources through one copy map, preserving shared references and cycles. |
| `import(@Source)` | Open the source's root constant declarations while retaining the original objects and their parents. |
| `parent(value)` | Obtain the structural parent, or 0 for a root. |
| `length(value)` | Obtain the number of immediate Structure fields or Array elements. |
| `typeof(value)` | Obtain a TypeRef to the canonical system description of the actual type. |
| `moveField` | Move an existing field, updating placement and parent while retaining its name. |
| `print` | Output the supplied values under the output contract. |
| `log`, `error` | Record an observation or diagnostic under the selected contract. |

Without an explicit argument, `parent()` and `length()` use the current call's DATA. The explicit path `S\length` selects a user field with that name.

```lmx
Original:
    int: x 5
    int: y 8

Copied:
    copy(@Original)
```

`Copied` has new slots containing the addresses of `Original`'s records. Their target objects remain shared.

[Copy, merge and import](../LMX_semantics.en.md#composition) · [Instance header](../LMX_semantics.en.md#header-receivers) · [Type description](../LMX_semantics.en.md#get-type-descriptor)

## 8. Messages

A Message owns an isolated graph; an executing Message is called a Thread. Postal forms describe calls and how their outcomes are handled.

| Method or exchange component | Action |
| --- | --- |
| `post` | Prepare and publish a message-exchange description. |
| `ask` | Specify an addressed ordinary call. |
| `answer` | Specify destinations for the call's result. |
| `timeout` | Set the waiting time. |
| `undelivered` | Handle inability to deliver the request before execution. |
| `unanswered` | Handle expiration of the reply wait. |
| `send` | Send a message through the common postal mechanism. |
| `receive` | Receive messages as data under the selected filter. |
| `adopt: msg newParent` | Change a Message's supervising parent after checking ownership of its used branches. |
| `independent: msg newParent` | Prepare a Message transfer by copying used branches whose owners would leave the new ancestor chain. |

[Post and exchange outcomes](../LMX_semantics.en.md#thread-message-api) · [Ownership and transfer](../LMX_semantics.en.md#eternal)

## 9. The L2 machine interface

| Form | Action |
| --- | --- |
| `L2: body` | Establish an L2 code region. |
| `c.name(args)` | Call an external C symbol through its adapter. |
| `c.sizeof(expression)` | Apply C99 `sizeof` rules to the operand. |
| `C: text` | Supply explicitly written C text. |
| `cast: (T) value` | Perform a machine cast to T. |
| `include`, `predef` | Include explicitly listed dependencies in the written order. |
| `os` | Select the target-platform branch before semantic processing of its contents. |
| `synchronized: lock code` | Execute a mutual-exclusion region and release the monitor on exit. |

L2 machine types retain the representation of their corresponding C99 types on the target platform. A C adapter has its own parameter, result and ownership contract.

[C interface](../LMX_semantics.en.md#c-boundary) · [L2 machine contracts](../../docs/spec/L2_spec_en.md#lowlevel-abi) · [Synchronized](../../docs/spec/L2_spec_en.md#lowlevel-sync)

## 10. Structural notation

These forms describe the graph's structure. In Expression, parentheses, short forms and block forms provide the same grouping; square forms retain Array operations.

| Form | Grammatical role |
| --- | --- |
| `head(...)`, `head: values`, `head:` with a nested body | Parenthesized, short and block forms of a Structure. |
| `[...]` | A square structural form containing the common LMX forms. |
| `(...)` | An anonymous round group. |
| `,` | An element boundary in the current structural sequence. |
| `;` | Close a short form; in block and parenthesized forms, form anonymous Structures. |
| `---` | Close blocks down to the specified level. |
| An empty physical line | Close all blocks and return the level to zero. |
| `end: head` | Named closure by the Structure's head, for example `end: dataset` or `end: []`. |
| `#` | A line comment. |
| `%` at the start of an element | Disable the element and its nested body while retaining them in the graph. |

Data retains repeated names and every written group. During Expression evaluation, single-element wrappers simplify: `(((1)))` becomes `1`, while `(((1 2 3)))` becomes `(1 2 3)`.

[Grammar](../LMX_grammar.en.md) · [Expression](../LMX_grammar.en.md#expression) · [All operator groups](../operators.en.md)

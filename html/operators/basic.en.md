# Basic operators

[All operator groups](../operators.en.md)

A form can describe data or specify an action. For instance, `int: x := 5` creates a place for a number, `x := 7` changes its contents, and `f(x)` passes the value to a method expecting a number.

Look up a sign in the tables. The links below them lead to its rules and examples.

## 1. Expressions and numeric operations

[Expressions and numeric operations](math.en.md#base-arithmetic)

## 2. Addresses, places and assignment

| Form | Action |
| --- | --- |
| `@value` | Obtain the address of the selected place; for an `lmx` link, obtain a pointer to its target Structure. |
| `\pointer` | Access the place addressed by the pointer. |
| `place := value` | Write to the selected place and return the written value. |
| `places := values` | Match a group of places to a group of values; obtain all values and check the count before the first write. |

- [Field paths](graph.en.md#base-field-paths)
- [Indexing, slices and broadcasting](seq.en.md#base-array-access)
- [Compound assignment, increment and decrement](math.en.md#base-updates)

[Addresses and assignment](../LMX_semantics.en.md#lmx-link)

## 3. Array and matrix forms

[Array and matrix forms](math.en.md#base-array-operations)

## 4. Types, signatures and calls

[Types and implementations](types.en.md) — exact native types, library-backed numbers and their implementation code.

| Form | Action |
| --- | --- |
| `T: name := value` | In Structure `T` declare an unknown name with an initial value. |
| `T: name` | Describe a place requiring T without an initial value. |
| `@: name := value`, `@T: name := value` | Declare and initialize a pointer. |
| `[]: name`, `[]T: name`, `[N]T: name` | Declare an Array without an explicit element type, a dynamic typed Array or a fixed typed Array. |
| `@T`, `[]T`, `[N]T` in TYPE role | Construct a pointer or Array type description. |
| `nil: T` | Represent absence of a value of primitive type T. |

Array construction also takes place without an initializer. A graph path retains the type, as in `S\int\x`. The call namespace sees the short name `x`. The pair `lmx: T` and `T: x` specifies a type by reference. A head such as `type(sample): x` can compute it directly.

Storage for returned locals and computed results is provided automatically, including `return: @(\right / 2)`.

**User operator.** A single first input `lmx: T` receives the common operation type. The marker `operatorPriority: "*"` sets precedence and separates the left and right inputs, one per side. Each use determines the form. An absent side receives `nil` and counts as unsupplied. Explicit 0 counts as supplied. Only a supplied depth adds `depth := n` last. See the [example and grouping rules](../LMX_semantics.en.md#operand-receiver).

[Signatures and calls](call.en.md#base-call-forms)

[Declarations](../LMX_semantics.en.md#receiver-args-only)

## 5. Conditions, loops and exits

| Form | Action |
| --- | --- |
| `condition ? yes : no` | Evaluate the branch selected by the condition. |
| `if` | Evaluate a condition and execute the body when true. |
| `else` | Execute the alternative body of the immediately preceding `if`. |
| `while` | Test the condition before each iteration. |
| A body closed by `until` | Execute the body, then repeat while the final condition is false. |
| `for` | Run initialization, then repeat the condition, body and step. |
| `each` | Obtain successive elements from a container or iterator. |
| `break` | Leave the loop or another explicitly named region that permits such an exit. |
| `continue` | Skip to the end of the current iteration body and let the loop proceed. |
| `redo` | Restart the current iteration body. |
| `retryable` | Mark a block for possible repetition. |
| `retry` | Restart the `retryable` block. |
| `yield` | Produce a value and suspend the activation until resumed. |
| `finally` | Register an action to run when leaving the region. |

[match: selecting a branch with Pattern](pattern.en.md#base-match) · [throws, throw and catch](result.en.md#base-failures)

An unlabelled transfer selects the nearest eligible region. A label can select an outer region. Each scope being left runs its `finally` actions in reverse order of registration. A restart preserves changes already made.

[Control methods](../LMX_semantics.en.md#branches) · [Exits](../LMX_semantics.en.md#exits) · [Retry and suspension](../LMX_semantics.en.md#suspension)

## 6. Requirements and qualifiers

| Method | Action |
| --- | --- |
| `satisfies(candidate, requirement, Consumer)` | Check Consumer's used fields at every explicitly used nesting level and primitive compatibility under the actor's table, then run the specified `test`; cache the result. |
| `test` | Define an analytical check of a value or behavior to run during `satisfies`. |
| `required` | Check explicit supply of an input in this call. DATA checks before CODE begins, CODE checks when the line is reached. |
| `dynamic` | Permit contract-defined binding to the caller's context; `dynamic: name` declares a place with a computed type. |
| `const` | Protect a binding against assignment. |
| `immutable` | Protect a value through every reference to it. |
| `independent` | Construct an independent structural root with `parent = 0`. |

Each actor has a conversion table inherited by child actors. Compiled L2 calls `satisfies` explicitly; the interpreter and L3 perform the specified automatic checks.

[Requirements and complete T01](../LMX_semantics.en.md#three-argument-satisfies) · [Qualifiers](../LMX_semantics.en.md#qualification) · [Dynamic](../LMX_semantics.en.md#dynamic-binding)

## 7. Graphs, composition and inspection

[Graph operations and composition](graph.en.md#base-graph-operations) · [Output and diagnostics](io.en.md#base-output)

## 8. Messages

[Message exchange and ownership](message.en.md#base-message-operations)

## 9. The L2 machine interface

| Form | Action |
| --- | --- |
| `L2: body` | Establish an L2 code region. |
| `c.name(args)` | Call a native function through its adapter. |
| `C: text` | Supply explicitly written C text. |
| `cast: (T) value` | Perform a machine cast to T. |
| `include`, `predef` | Include explicitly listed dependencies in the written order. |
| `os` | Select the target-platform branch before semantic processing of its contents. |

L2 machine types retain the representation of their corresponding C99 types on the target platform. A C adapter has its own parameter, result and ownership contract.

[C interface](../LMX_semantics.en.md#c-boundary) · [L2 machine contracts](../../docs/spec/L2_spec_en.md#lowlevel-abi) · [synchronized](os-thread.en.md#base-synchronized)

## 10. Structural notation

These forms describe the graph's structure. In Expression, parentheses, short forms and block forms provide the same grouping; square forms retain Array operations.

| Form | Grammatical role |
| --- | --- |
| `head(...)`, `head: values`, `head:` with a nested body | Parenthesized, short and block forms of a Structure. |
| `[...]` | A square structural form containing the common LMX forms. |
| `(...)` | An anonymous round group. |
| `,` | Ends the current expression. Multiple fields in that expression form one Structure. |
| `;` | Close a short form; in block and parenthesized forms, form anonymous Structures. |
| `---` | Close blocks down to the specified level. |
| An empty physical line | Close all blocks and return the level to zero. |
| `end: head` | Named closure by the Structure's head, for example `end: dataset` or `end: []`. |
| `# ` (`#` and a space) | A line comment. |
| `#` written immediately before a structure (`#name:`, `#(…)`) | Disable the structure and its nested body while retaining them in the graph; the `#` joins its name. |

Data retains repeated names and every written group. During Expression evaluation, single-element wrappers simplify: `(((1)))` becomes `1`, while `(((1 2 3)))` becomes `(1 2 3)`.

[Grammar](../LMX_grammar.en.md) · [Expression](../LMX_grammar.en.md#expression) · [All operator groups](../operators.en.md)

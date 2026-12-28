# Basic operators

[All operator groups](../operators.en.md)

A form can describe data or specify an action. For instance, `x :int 5` creates a place for a number, `x := 7` changes its contents, and `f(x)` passes the value to a method expecting a number.

Look up a sign in the tables. The links below them lead to its rules and examples.

## 1. Expressions and numeric operations

Compare [two ways to group powers](math.en.md#operator-power). In `2 ** 3 ** 2` the first calculation is `3 ** 2`. In `(2 ** 3) ** 2` the parentheses make `2 ** 3` the first step. The results are 512 and 64.

[Expressions and numeric operations](math.en.md#base-arithmetic)

## 2. Addresses, places and assignment

| Form | Action |
| --- | --- |
| `@value` | Obtain the address of the selected variable place, or the named Structure itself. |
| `pointer@` | Dereference the pointer; the postfix sign adjoins its operand. |
| `place := value` | Write to the selected place and return the written value. |
| `places := values` | Match a group of places to a group of values; obtain all values and check the count before the first write. |

<a id="operator-swap"></a>
### Swapping two numbers

Suppose `α` is 3 and `β` is 7. After the [two assignments](../LMX_semantics.en.md#assignment-inside-expression) `α := β` and `β := α`, both variables hold 7. To swap the values without a temporary variable, assign both at once.

```lmx
Swap:
    return: int
    run:
        α :int 3
        β :int 7
        (α β) := (β α)
        return: 10 * α + β
```

The Greek letters here are ordinary names: code admits those that have no Latin look-alike ([grammar, 1.2](../LMX_grammar.en.md#identifiers)).

In a [group assignment](../LMX_semantics.en.md#group-assign), LMX evaluates and checks the entire right-hand side before the first write. Here `(β α)` produces the pair `(7 3)`. The original value of `α` is still available for `β` after the write to `α`.

![Sequential writes leave two sevens. A simultaneous swap leaves 7 and 3.](../figures/basic-swap.en.svg)

`Swap\run()` returns 73. The tens digit is the new value of `α` and the units digit is the new value of `β`.

The same technique orders two adjacent [array elements](seq.en.md#operator-index).

```lmx
Order:
    return: int
    run:
        keys :[]int [8 4 5]
        if: keys[1] < keys[0]
            (keys[0] keys[1]) := (keys[1] keys[0])
        return: 10 * keys[0] + keys[1]
```

After the swap the array contains `[4 8 5]`. The method returns 48. Sorting the whole array requires further comparisons.

### Changing a number through a pointer

A leading `@` takes the address of a variable. A trailing `@` dereferences a pointer. If `p` holds the address `@x`, then `p@` refers to `x` itself.

```lmx
Write:
    return: int
    run:
        x :int 5
        p :@int @x
        p@ := 7
        return: x
```

The assignment `p@ := 7` changes the value of `x`. The address in `p` stays the same. `Write\run()` returns 7.

![Writing 7 to the address of x changes x itself.](../figures/basic-store.en.svg)

The same technique lets a method change individual elements of an [array passed by address](../LMX_semantics.en.md#array-copy-reference-example).

- [Field paths](graph.en.md#base-field-paths)
- [Indexing, slices and broadcasting](seq.en.md#base-array-access)
- [Compound assignment, increment and decrement](math.en.md#base-updates)

[Addresses and assignment](../LMX_semantics.en.md#lmx-link)

## 3. Array and matrix forms

Use an [index](seq.en.md#operator-index) for one element or a slice for part of an array. For a whole-array operation, check which axes it combines. Given two matrices, `A * B` multiplies corresponding elements and `A [*] B` performs [matrix multiplication](../LMX_semantics.en.md#matrix-operations). For a geometric application, see [coordinate transforms](../reading/vectors-transforms.en.md#reading-content).

[Array and matrix forms](math.en.md#base-array-operations)

## 4. Types, signatures and calls

[Types and implementations](types.en.md) — exact native types, library-backed numbers and their implementation code.

| Form | Action |
| --- | --- |
| `name :T value` | Declare one named place using descriptor variable T. |
| `name :int value` | Declare one named primitive leaf; reach it as `S\name`. |
| `name :T` | Declare an input filled by the [call rules](../LMX_semantics.en.md#selection-examples). |
| `int: a := 1, b := 2` | Declare a named dense `[2]int` group; reach fields through `S\int\a`. |
| `p :@T value` | Declare and initialize a typed pointer. |
| `values :[]T source` | Declare an Array under its complete requirement. |
| `@T`, `[]T`, `[N]T` in TYPE | Describe a pointer or Array type. |
| `case: int: fields` | Declare an ordinary branch named int, not int variables. |
| `nil: T` | Represent absence under the receiving contract. |

### Filling a method input

`factor :int 2` has an initial value. Passing `factor := 0` gives the method zero. The [complete call example](call.en.md#operator-default) shows what happens when the argument is omitted. An unfilled required place is an error. An empty array is a value with its own descriptor.

A [typed form](../LMX_semantics.en.md#colon-declares) declares a variable. Ordinary user Structures do not declare variables by themselves. Compare the paths in the table. A single declaration gives `S\name`. A group retains the `int` step in `S\int\a`.

Calls share a [constant type descriptor](../LMX_semantics.en.md#get-type-descriptor). A computed type gets a descriptor in the current call frame. Use single declarations for published storage.

Returned local values and computed results receive storage automatically, for example `return: @(right / 2)`.

### How a method becomes an operator

Registration in `sys.operators` specifies the side on which a method expects an operand. One method can have several registrations. In the [library example](../../docs/spec/patterns/LMX_Fn_Receivers/src/operator_registration.lmx), `FxOperatorRegistration` stores the method `operation :@` and its template `template :lmx`. Read the two template fields as answers to “Is there an operand on the left?” and “On the right?”

| Template in `FxOperatorTemplates` | `left` | `right` | Sign position |
| --- | --- | --- | --- |
| `prefix` | 0 | 1 | Before the operand |
| `suffix` | 1 | 0 | After the operand |
| `binary` | 1 | 1 | Between operands |

At least one operand is required. Type and depth do not count as operands. Generic `T` is supplied automatically as in an [ordinary call](call.en.md#base-call-forms). An explicit depth modifier adds `depth := n`. A permitted absent side receives `nil`, while explicit zero retains its value. [`required`](../LMX_semantics.en.md#required-receiver) checks whether an input was supplied.

User operators have [the highest precedence](../LMX_semantics.en.md#operand-receiver). A field called `operatorPriority` in the [DATA description of inputs](../LMX_semantics.en.md#receiver-args-only) does not register an operator on its own. Both example methods, `FxRegisterOperator\register(operation template)` and `FxAsOperand\asOperand(operation template)`, return the original method.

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

<a id="operator-price"></a>
### Choosing a price

Members pay 2 and guests pay 10. In `Price\run()`, the condition `member = 1` determines which price to return.

```lmx
Price:
    return: int
    run:
        member :int 1
        return: (member = 1) ? 2 : 10
```

![With member = 1 the result is 2. With member = 0 it is 10.](../figures/basic-price.en.svg)

LMX evaluates only the selected branch. With `member = 1`, the method returns 2 and skips the expression after the colon, even if that expression is [a call that could fail](../LMX_semantics.en.md#lazy-conditional-example). With `member = 0`, the method returns 10. The same operator can select a [fallback value for a counter](sys.en.md#operator-read).

<a id="operator-guard"></a>
### Checking before division

`Guard.accepts` tests whether 12 divided by `d` is greater than 2. If `d` is zero, the method must return 0 without dividing.

```lmx
Guard:
    d :int
    return: int
    accepts:
        return: d != 0 && 12 / d > 2
```

The `&&` operator tests `d != 0` first. If the test fails, the whole expression is false and `Guard\accepts(0)` returns 0 immediately. This [evaluation rule](../LMX_semantics.en.md#grouping-and-evaluation) is called short-circuiting.

![A zero divisor skips division. For 3 and 6 the quotients are 4 and 2.](../figures/basic-guard.en.svg)

For a nonzero `d`, LMX evaluates the right side of `&&`. `Guard\accepts(3)` returns 1 because 4 is greater than 2. In `Guard\accepts(6)` the quotient is exactly 2, so the comparison yields 0.

<a id="operator-loop"></a>
### Adding up the elements

On each iteration, `each` assigns the next element of the [sequence](seq.en.md#base-array-access) to `item`. The loop body adds that value to `total`.

```lmx
Total:
    return: int
    run:
        numbers :[]int [3 5 7]
        total :int 0
        each: (item :int) numbers
            total := total + item
        return: total
```

The control method `each` reads `total := total + item` as an action in the loop body. In a call to a [user-defined iterator](../LMX_semantics.en.md#declaration-arguments), a lone assignment in that position looks like an argument named `total`. To pass the action itself, use brackets as in `[total := total + item]`.

![Starting from 0, adding 3, 5 and 7 gives 3, 8 and 15.](../figures/basic-sum.en.svg)

The running totals are 3, 8 and 15. If the array is empty, the loop body never runs and `Total\run()` returns the initial value of `total`, which is 0. To sum part of the array, [specify the bounds](seq.en.md#operator-index).

## 6. Requirements and qualifiers

| Method | Action |
| --- | --- |
| `satisfies(candidate, requirement, Consumer)` | Check Consumer's used fields at every explicitly used nesting level and primitive compatibility under the actor's table, then run the specified `test`; cache the result. |
| `test` | Define an analytical check of a value or behavior to run during `satisfies`. |
| `required` | Check explicit supply of an input in this call. DATA checks before CODE begins, CODE checks when the line is reached. |
| `context` | Accept a value from the caller. Supply a type, e.g. `context: x :int` or `context: x :T` after `T :lmx`. |
| `const` | Prevent assignment through this binding. |
| `immutable` | Protect a value through every reference to it. |
| `independent` | Construct an independent structural root with `parent = 0`. |

Each actor has a [conversion table](../LMX_semantics.en.md#conversion-context) inherited by its children. Compiled L2 calls `satisfies` explicitly. The interpreter and L3 perform some [checks automatically](../LMX_semantics.en.md#automatic-check-limit).

[Requirements and complete T01](../LMX_semantics.en.md#three-argument-satisfies) · [Qualifiers](../LMX_semantics.en.md#qualification) · [`context`](../LMX_semantics.en.md#context-binding)

## 7. Graphs, composition and inspection

[Graph operations and composition](graph.en.md#base-graph-operations) · [Output and diagnostics](io.en.md#base-output)

## 8. Messages

[Message exchange and ownership](message.en.md#base-message-operations)

<a id="system-endpoints"></a>
### System HTTP interfaces

An application can expose two interfaces, each with its own permissions. A `GET` request describes the selected interface. A `POST` to the same address carries one [LMX message](message.en.md#base-message-operations) with the content type `application/lmx`.

| Path | Purpose |
| --- | --- |
| [`/mcp`](#mcp-api) | Discover application features, retrieve data and call a tool |
| [`/wwm`](#wwm-api) | Open a Mix document and read or edit it with other participants |

<a id="door-api"></a>
Inside the application, [the `door` package](../../lmx-dev/libraries/door/README.md) parses `message` and passes its `expression` field to the handler for the selected interface. The package itself opens no network connections and defines no HTTP paths.

**Local client.** In the [counter example](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/door/examples/counter.lm2), `door.answered()` accepts complete LMX documents from standard input. The owner executes them on its turn. Within a document, `door.tell(x)` sends the value of `x` to the caller. This input is for trusted programs allowed to execute code. The HTTP handler at `/mcp` checks each request against the permitted operations.

<a id="wwm-api"></a>
### The `wwm` package. Editing a shared Mix document

The application calls `wwm.start\run()` to start the [World Wide Mix service](../../docs/com.mtk.map/http/shared/README.md). The service keeps the document and the readers’ cursors in memory. A cursor marks a gap between cells and moves as the document changes.

Suppose the first cell of the root contains a document with two lines. The editor sends an `open` request to `/wwm`. The `path` field selects the document by cell index. The `position` field selects the insertion point within that document. Both count from zero.

```lmx
message:
    id: "anna-1"
    expression:
        wwm:
            op: "open"
            path: "0"
            position: 1
            bias: "left"
```

The editor reads `cursor` and `revision` from the JSON string in the reply’s `expression.result.json` field. Suppose their values are `"c1"` and `0`. The next message inserts a line between the two existing lines. Setting `remove` to zero keeps both original lines.

```lmx
message:
    id: "anna-2"
    expression:
        wwm:
            op: "edit"
            cursor: "c1"
            baseRevision: 0
            remove: 0
            cells: ["Today"]
```

With `bias: "left"` the cursor stays before the inserted line. With `"right"` it moves past that line. If another participant has already changed the document, the service returns `staleRevision`. Use `snapshot` with the same cursor to read the current version and check the insertion point.

**When to use a path.** Each number in `path` is a current index in an array of cells. Inserting a cell before the document in the root changes its path from `"0"` to `"1"`. The open cursor still refers to the same document. The `edit`, `move` and `close` operations need no path. Pass the cursor to `address` to compute the current path.

To navigate within a [Mix branch](../../lmx-dev/libraries/wwm/README.md), pass the parent document’s cursor in `from`. An `open` request with the relative path `path: "2"` then opens the document in the parent’s third cell.

<a id="mcp-api"></a>
### The `mcp` package. A text interface to an application

The client starts with the address of the running application. Commander serves its LMX text interface at `/mcp`. A `GET` request returns a description of the available data, operations and message formats. A `POST` to the same address carries one LMX [message](message.en.md#base-message-operations) in UTF-8 with the content type `application/lmx`.

For instance, ask the [Commander keyboard reference](../agents.en.md#chat) which article is selected.

```lmx
message:
    id: "read-1"
    expression:
        current:
```

The reply repeats the request identifier in `correlation`. Its `expression` contains either a `result` or a `failure`. At startup the selected key is `copy` and its row is `"2"`. Calling `select` with the key `view` moves the cursor. A new `current` request with a fresh identifier returns `view` and `"1"`.

**Retrieving data.** These addresses come from the [description returned by the reference application](../../docs/com.mtk.map/lmx_commander/examples/endpoint.md). Each application defines its own commands and graph roots.

| Task | Reference application request |
| --- | --- |
| Look up articles in SQLite | `POST /mcp` with a `catalogue` expression. An optional `key` restricts the lookup to a single article. |
| Download the article database or the build's method catalogue | `GET /mcp/catalogue` or `GET /mcp/build`. Run SQL on the downloaded copy. |
| Export the current document, one article or the panel state | `GET /mcp/graph`, `GET /mcp/graph?key=view` or `GET /mcp/graph?root=panel`. To resume a download, send `Range` and supply the previous `ETag` in `If-Match`. |
| Discover or call tools | `POST /mcp` with an `invoke` expression. Take `method` from the description. For `tools/call`, put `name` and `arguments` inside `params`. |

**Calling an MCP tool.** In an L3 session `tools/list` returns tool descriptions as a JSON string in `result.json`. Choose a name from `tools` and prepare `arguments` according to its `inputSchema`. Send `tools/call` as in the [catalogue example](../../docs/com.mtk.map/lmx_commander/examples/endpoint.md). The application contacts the provider.

For a long operation add `background: true` beside `method`. On receiving `pending`, call `receipt/read` with the original ID in `params.requestId`. Give the receipt request a new `id`. Call `events/read` to receive notifications and [requests from the provider](https://github.com/michael0xf/LMX/blob/main/docs/runtime_server/native/README.md).

**Build recipe.** The build tool is called as `lmx recipe.lm2 SRC program.lm2 OUT`. `SRC` is the folder of sources and `OUT` the folder for the result. The smallest recipe is a `product` and an empty `checks`:

```lmx
recipe:
    product: "lmx.c"
    checks:
```

The whole program can stand in `program.lm2`:

```lmx
Hello:
    return: int
    run:
        return: 7
Hello\run()
```

The tool writes `OUT/lmx.c` and `OUT/lmx.lmx` beside it. Compile the program under the same name without the ending (`lmx.c` → `lmx`) and keep `lmx.lmx` beside it: the program reads that text when it starts. On Linux:

```sh
cc -O1 -o OUT/lmx OUT/lmx.c -pthread -D_GNU_SOURCE -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -latomic -lm
```

This program ends with code 7.

| Word | What it says | Without it |
| --- | --- | --- |
| `product` | The name of the C file the tool writes. | Required: the recipe is refused. |
| `checks` | The checks of the build; the body may be empty. | Required: the recipe is refused. |
| `program` | The folders inside `SRC` with the modules of the program. | The whole program is taken from `program.lm2`. |
| `packages` | The kernel packages the program needs, such as `door mcp`. | No package is connected. |
| `components` | The folders of the kernel's own sources: this is how a kernel is built. | The program is translated on top of the kernel that the tool holds. |
| `catalogue` | The name of the file of catalogue rows beside the product; `whole` after the name adds the kernel's methods. | No catalogue is written. |
| `targets` | Compiler switches and libraries per branch of `os:`; they go to `lmx.build` beside the product. | The product is written for every platform, and there is no `lmx.build`. |
| `start` | The start mode: `full` or `compact`. | The tool decides whether the program needs the kernel's graph. |

**Start mode.** With `start: full` the product holds the kernel's whole graph and reads its whole text; the release of LMX Commander is built this way. With `start: compact` the product starts by its own text, and the tool refuses by words a program that needs the kernel's graph, naming the method where it is asked. With no word a program that does not need the kernel's graph starts by its own text, and the others hold it whole.

**Using the package.** Set `packages: door mcp` in the recipe. Qualified names work without an import. Use `import: mcp.*` to bring the package names into scope. The [request handler](https://github.com/michael0xf/LMX/blob/main/docs/runtime_server/native/server.lm2) calls `door.message\send(req\body, req\size, raw, @(mcp_dispatch.message\dispatch))`. The first two arguments give the document address and byte count. The last two supply the application context and method.

- `door.message\send` reads a complete message and calls the method once with the context, temporary arena, expression and identifier. It returns −1 if arena or type setup fails, 0 if decoding fails and the method's result when called.
- `door.field\read` selects a unique named field. `door.field\text` reads a string literal. `mcp.invocation\read` extracts the method name and parameters. `mcp.tool\read` extracts the tool name and arguments. The application decides whether to proceed.
- `mcp.graph\dump(arena node)` returns the text of a permitted node using [`sys.toLmx`](sys.en.md). The [graph export example](../../docs/com.mtk.map/lmx_commander/examples/graph.lm2) shows how to serve it in parts.

[Package source](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/mcp/mcp.lm2) · [Agent exchange](../LMX_semantics.en.md#edit-api-chat-cycle) · [Shared interface and MCP](https://github.com/michael0xf/LMX/blob/main/docs/runtime_server/TEXT_API.md)

## 9. The L2 machine interface

| Form | Action |
| --- | --- |
| `L2: body` | Establish an L2 code region. |
| `c.name(args)` | Call a native function through an **adapter**, an LMX method that passes arguments to it. |
| `C: text` | Supply explicitly written C text. |
| `cast: (T) value` | Perform a machine cast to T. |
| `include: "parts.lm2"` | Make the [fields of the file](graph.en.md#base-field-paths) available through `parts` in the current frame. |
| `include: "<math.h>"` | Include the C header. Refer to C functions with the `c.` prefix, as in `c.sqrt`. |
| `predef` | Include explicitly listed dependencies in the written order. |
| `os` | Select the target-platform branch before semantic processing of its contents. |

L2 machine types retain the representation of their corresponding C99 types on the target platform. A C adapter has its own parameter, result and ownership contract.

[C interface](../LMX_semantics.en.md#c-boundary) · [L2 machine contracts](../../docs/spec/L2_spec_en.md#lowlevel-abi) · [synchronized](os-thread.en.md#base-synchronized)

## 10. Structural notation

Look at what precedes the brackets. In `a[i]` they select [an array element](seq.en.md#operator-index). In `f([1 2 3])` the call receives [one whole group](../LMX_semantics.en.md#whole-arguments). In `A [*] B` they belong to the [array operation](../LMX_semantics.en.md#whole-indexed-square-operations).

In an expression, parenthesized, short and block forms give [the same grouping](../LMX_semantics.en.md#expression-structural-grouping).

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

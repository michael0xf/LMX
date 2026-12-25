# System operators

[All operator groups](../operators.en.md) · [Application text API](basic.en.md#agent-api)

The `sys` group works with the program graph itself. Start by inspecting [types and fields](graph.en.md#base-graph-composition). To save the state, convert the graph to text. Before executing code, [check its requirements](../LMX_semantics.en.md#system-receivers).

In the tables, `S` denotes an array or a structure reference. Pass a whole named structure as `@S`.

## 1. Values, types and headers

| Method | Result |
| --- | --- |
| `type(x)` | The declared type of variable `x` as an `lmx` value. |
| `type@(p)` | The final target type after following the entire pointer chain. A null pointer yields `nil`. |
| `sys.descriptor(S)` | For an ordinary Structure or Array, addresses of the header fields `parent`, `length` and `storage`. For a canonical type description, that type object itself. |
| `sys.storage(S)` | A pointer to element storage. |
| `sys.capacity(S)` | A dynamic Array's capacity. |
| `sys.native(S)` | The registered native descriptor, or 0 if absent. |

Without an argument, `descriptor`, `storage`, `capacity` and `native` select the current call's DATA. A fixed Array has an immutable size and no capacity.

```lmx
obj :[]int [1 2 3]
savedType :lmx type(obj)
@:
    valueFields := sys.descriptor(obj)
    typeInfo := sys.descriptor(savedType)
```

`valueFields` contains live addresses of `obj`'s three header fields. `savedType` and `typeInfo` refer to the same immutable type description.

[Type description](../LMX_semantics.en.md#get-type-descriptor) · [Header](../LMX_semantics.en.md#header-receivers) · [Header field addresses](../LMX_semantics.en.md#get-descriptor)

## 2. Size, occurrences and parent

| Method | Action |
| --- | --- |
| `sys.reserve(S, n)` | Change a dynamic Array's reserve while retaining its logical length and type. |
| `sys.resize(S, n)` | Change a dynamic Array's length and relocate storage when needed; retain descriptor identity and type constraints. |
| `sys.indexof(field, parent)` | Find the physical index of the unique immediate occurrence of that reference in parent. |
| `sys.indexof(field, index, parent)` | Find the physical index of the specified zero-based occurrence of that reference. |
| `sys.changeParent(@Struct, @Parent)` | Write Struct's new structural parent to its header. A value of 0 removes the parent link. |

A missing or ambiguous occurrence makes two-argument `indexof` fail. In the three-argument form, the occurrence number differs from the physical index: for a reference at positions 0 and 2, the second occurrence has number 1 and the search result is 2.

`changeParent` changes only the parent link. The common method `moveField` moves a field together with its placement.

[Dynamic Arrays](../LMX_semantics.en.md#arrays) · [Occurrence search](../LMX_semantics.en.md#system-indexof) · [Changing parent](../LMX_semantics.en.md#system-change-parent)

## 3. Written names and precedence

| Method | Result |
| --- | --- |
| `sys.name(identifier)` | The written token's bytes in `[]char`. An exact identifier's backticks are included. |
| `sys.priority(name)` | The ready precedence of an available operation selected by the bytes of string name. |

```lmx
spelling :[]char sys.name(userField)
additionPriority :int sys.priority("+")
```

The first query returns the bytes of `userField`; reading its spelling requires no declaration of that field. The second reads ordinary addition's precedence. Both queries use existing descriptions.

[Identifier](../LMX_semantics.en.md#string-identifier) · [Precedence](../LMX_semantics.en.md#expression-priority)

## 4. Checking, translation and compilation

| Method | Action |
| --- | --- |
| `sys.check(@S)` | Check names and statically known requirements of selected calls and the data they use. |
| `sys.checkL3(@S)` | Check that the selected body belongs to L3. |
| `sys.translate(@S)` | Obtain a Structure with L1 text in `l1` and diagnostics in `errors`. |
| `sys.compile(@S)` | Build and check the graph, obtain L1/C, run build tests, compile machine code and register native implementations. |

Checking follows calls and their data requirements. Preliminary `check`, `checkL3` and `translate` read descriptions; build tests belong to the `compile` chain after L1/C generation. A new native implementation is installed after the chain completes successfully.

[Graph preparation](../LMX_semantics.en.md#system-receivers) · [Explicit compilation](../LMX_semantics.en.md#explicit-compilation)

## 5. LMX text and restoration

| Method | Action |
| --- | --- |
| `sys.toLmx(@S)` | Serialize the current graph, including fields, names, types, shared references, cycles and written structural forms. |
| `sys.fromLmx(text)` | Build a pure graph from LMX text under the common grammar rules. |

For an L3 Thread, serialization includes its arena tables and native descriptors. Restoration links native descriptions to compatible binary modules and named entries. An ordinary Structure retains its own graph.

[Serialization](../LMX_semantics.en.md#source-codec) · [Restoration](../LMX_semantics.en.md#from-lmx-contract)

<a id="operator-read"></a>
### Reading a field after parsing

[Parsing JSON](../reading/json.en.md#reading-example-json-parse) gives the program a document. Reading the [counter](../operators.en.md#operator-paths) requires two pieces of information. The first records whether [the field was found](../reading/json.en.md#reading-example-json-field). The second holds the number itself.

“Return the value for key if key is in the dictionary, else default.” [Python reference, dict.get](https://docs.python.org/3/library/stdtypes.html#dict.get)

Once the field type is known, the [conditional operator](basic.en.md#operator-price) expresses this choice.

```lmx
CounterValue:
    present :int
    count :int
    return: int
    read:
        return: present ? count : 42
```

The calls `CounterValue.read(1 0)` and `CounterValue.read(1 7)` return 0 and 7. In `CounterValue.read(0 0)` the method returns 42 and the last zero is a placeholder. [Maybe](maybe.en.md#operator-absence) keeps both pieces of information together.

![A present count keeps its value, even zero. Only a missing field yields 42.](../figures/sys-read.en.svg)

### Restoring an LMX graph

Use `sys.fromLmx` for LMX text. Here `snapshot` points to an existing structure. The first call obtains its text representation and the second builds a graph from it.

```lmx
text :[]char sys.toLmx(snapshot)
restored :@ sys.fromLmx(text)
```

A [call stored in the graph](../LMX_semantics.en.md#pure-graph-and-execution) remains data during parsing. If two fields referred to a [shared target](graph.en.md#operator-copy), restoration must preserve that relationship as well. Compare the [serialization rules](../LMX_semantics.en.md#source-codec) with the [binary representation of a message](../reading/binary-messages.en.md#reading-example-binary-messages-values).

## 6. Execution and diagnostics

| Method | Action |
| --- | --- |
| `sys.eval` | Evaluate selected retained material when the consuming method's contract requires it. |
| `sys.assert(condition)` | Check an invariant; a false condition produces the `AssertionViolation` diagnostic. |
| `sys.endturn()` | Finish the current turn and execute the cleanup actions of exited activations. |

`endturn` exits through nested calls. If another turn is scheduled, it begins at the ordinary entry point. Following successful explicit compilation, that next entry uses the prepared machine-code update.

In `context: T: x`, `T` determines operations on `x`. See [Call context](../LMX_semantics.en.md#context-binding) for the source of its value.

[Evaluating a retained expression](../LMX_semantics.en.md#expression-eval) · [Diagnostics](../LMX_semantics.en.md#exceptions) · [End of turn](../LMX_semantics.en.md#endturn-receiver)

[All operator groups](../operators.en.md)

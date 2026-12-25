# Structures and graph

[All operator groups](../operators.en.md) · [Application text API](basic.en.md#mcp-api)

Group: `graph`.

A structure holds fields. A [path](#base-field-paths) selects a field, and `parent` leads to its parent structure. When several fields lead to one target, check [what remains shared after a copy](#operator-copy) before making changes.

## Standard methods

### Search, comparison and retry

| Method | Form | Action |
| --- | --- | --- |
| `graph.equalFields` | `equalFields(first, second, same)` | Compare corresponding fields recursively in order. Defaults: `same` — `0`. |

### Fields, properties and operation adaptation

| Method | Form | Action |
| --- | --- | --- |
| `graph.asOperand` | `asOperand(operation template)` | Registers the same method in `sys.operators` with a prefix, suffix or binary template; no separate priority argument is accepted. |
| `graph.assoc` | `assoc(rows, key, same, keyIndex)` | Find the first row with a matching key and return it in Maybe. Defaults: `same` — `0`, `keyIndex` — `0`. |
| `graph.getProperties` | `getProperties(properties, indicators, same)` | Find the first property matching a supplied key and return its key, value and index. Defaults: `same` — `0`. |
| `graph.getProperty` | `getProperty(properties, key, same)` | Find the first property value for a key and return it in Maybe. Defaults: `same` — `0`. |
| `graph.mismatch` | `mismatch(first, second, same)` | Find the first differing index or shared-prefix boundary when lengths differ. Defaults: `same` — `0`. |
| `graph.pairlis` | `pairlis(keys, values, tail)` | Build key-value rows from two sequences and append the supplied tail. Defaults: `tail` — `()`. |
| `graph.removeProperty` | `removeProperty(properties, key, same)` | Remove the first pair with the supplied key and report whether it was removed. Defaults: `same` — `0`. |
| `graph.searchSequence` | `searchSequence(items, pattern, same, start)` | Find the first full subsequence match starting at or after the supplied position. Defaults: `same` — `0`, `start` — `0`. |
| `graph.setProperty` | `setProperty(properties, key, value, same)` | Update the first matching property or append a new key-value pair. Defaults: `same` — `0`. |
| `graph.substitute` | `substitute(items, oldValue, newValue, same)` | Create an Array replacing every element equal to the specified value. Defaults: `same` — `0`. |

### Value type

| Method | Form | Action |
| --- | --- | --- |
| `graph.type` | `type(x)` | Obtain the `lmx` value from the `type` field of `{type value}`. For a frame variable this is the declared type. |

### Field types

| Method | Form | Action |
| --- | --- | --- |
| `graph.types` | `types(source)` | Return immediate field TypeRefs in order, preserving canonical type identities. |

### Names and signatures

| Method | Form | Action |
| --- | --- | --- |
| `graph.names` | `names(source)` | Return immediate field names, retaining typed absence for anonymous positions. |
| `graph.rename` | `rename(source, indices, labels)` | Copy the graph and replace selected field names. |
| `graph.signature` | `signature(operation)` | Obtain a method's positional input and result description. |

### Field selection and composition

| Method | Form | Action |
| --- | --- | --- |
| `graph.bindFields` | `bindFields(operation, bindings)` | Supply DATA defaults through merge while retaining method input positions. |
| `graph.composeData` | `composeData(code, overlay)` | Merge a method's actual DATA with explicitly supplied data. |
| `graph.defaults` | `defaults(source, fallback)` | Add fallback fields while retaining fields already present in the source. |
| `graph.derive` | `derive(base, extension)` | Build a derived Structure through ordinary merge composition. |
| `graph.diff` | `diff(before, after)` | Describe differences between field sequences by record identity. |
| `graph.omit` | `omit(source, indices)` | Create a sequence omitting fields at the specified indices. |
| `graph.patch` | `patch(source, change)` | Apply prevalidated changes to a fresh field container. |
| `graph.project` | `project(source, indices)` | Deep-copy selected fields through one shared graph map. |
| `graph.reorder` | `reorder(source, permutation)` | Create a field sequence under a complete validated permutation. |
| `graph.select` | `select(source, indices)` | Select fields by index while retaining their types and storage profile. |

[Complete method contracts](../../docs/core_catalog/core/inventory.lmx)

<a id="base-graph-operations"></a>
## Basic graph operations

<a id="base-field-paths"></a>
### Field paths

| Form | Action |
| --- | --- |
| `object\field` | Select a field by name. For single `x :int 5` in `S` use `S\x`; a multi-variable `int:` group retains the type step. |
| `object\(n)field` | Select zero-based occurrence `n` of `field`. The name immediately follows `)`. |
| `parts.limit` | Read the top-level field `limit` of the file made available by `include: "parts.lm2"`. |
| `parts.const\size` | Select `size` from the `const` block in the same file. |

The included file supplies the name of the structure. If you declare `Parser` in the current source, use `Parser\read` to reach its method. If you declare it at the top level of `parts.lm2`, use `parts.Parser\read` in the source that includes it. The dot separates the file name from the first field. Both paths use `\` to reach the method.

[Example with an included file](../LMX_grammar.en.md#field-paths-and-updates) · [Paths](../LMX_semantics.en.md#references)

<a id="base-graph-composition"></a>
### Composition and inspection

| Method | Action |
| --- | --- |
| `copy(@Source)` | Obtain new slots retaining the stored target addresses and their parents. |
| `merge(@Model @Values)` | Deeply compose at least two sources through one copy map, preserving shared references and cycles. |
| `import(@Source)` | Open the source's root constant declarations while retaining the original objects and their parents. |
| `parent(value)` | Obtain the structural parent, or 0 for a root. |
| `length(value)` | Obtain the number of immediate Structure fields or Array elements. |
| `type(var)` | Read the declared type of a frame variable as an `lmx` reference. |
| `type@(p)` | Follow the entire pointer chain and return the final target type. A null pointer gives `nil`. |
| `choose(T)` | Select the first matching direct `case` branch and return its pointer: structural `satisfies` or primitive base-type agreement. |
| `type(a b)` | Return one group of complete types in argument order. |
| `choose(type(a) type(b))`, `choose(type(a b))` | Accept scalar or array type values in their preserved order. |
| `moveField` | Move an existing field, updating placement and parent while retaining its name. |

Without an argument, `parent()` and `length()` use the current call’s DATA. The path `S\int\length` selects the field `length` inside `int`.

Primitive, array and pointer types share constant type descriptors across calls. Computed descriptors belong to the call frame. A user structure is its own type.

Compare [two type queries](../LMX_semantics.en.md#declared-and-target-type). `type(@double)` gives the pointer type `@double`. The query `type@(@double)` follows the pointer to its target and gives the [floating-point type](../reading/floating-point.en.md#reading-content) `double`.

The path `S\T` selects field T. In `S\(choose(T))\method(args)`, the name `choose` resolves in the current frame and the call yields a branch pointer. `switch(names)` selects by name, and `dispatch(methods, code, args)` returns the result of a call. The selectors preserve both scalar and array values.

<a id="operator-copy"></a>
### What changes after a copy?

`Original` has two individual fields, `Original\x` and `Original\y`. To take both, pass the [whole structure](../LMX_semantics.en.md#import-copy-merge-identity).

```lmx
Original:
    x :int 5
    y :int 8

Copied:
    copy(@Original)
```

The source graph retains the call. When the enclosing structure consumes the result of `copy`, `Copied` gets its own slots holding the same addresses as `Original`. Simply [reading the graph](../LMX_semantics_guide.en.md#field-streams) does not make a copy.

![The two x slots share one target. The two y slots share another.](../figures/graph-slots.en.svg)

[Copy, merge and import](../LMX_semantics.en.md#composition) · [Instance header](../LMX_semantics.en.md#header-receivers) · [Type description](../LMX_semantics.en.md#get-type-descriptor)

Changing the value at the shared address of `x` from 5 to 9 makes both `Original\x` and `Copied\x` read 9. The slots themselves are independent. Storing a different address in the `Copied\y` slot leaves `Original\y` pointing to the original 8.

See [fields sharing a target](../LMX_semantics.en.md#copy-shared-target-example), [passing an array by address](../LMX_semantics.en.md#array-copy-reference-example) and [object lifetimes](../reading/memory.en.md#reading-content).

[All operator groups](../operators.en.md)

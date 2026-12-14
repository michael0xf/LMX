# Structures and graph

[All operator groups](../operators.en.md)

Group: `graph`.

A graph consists of structures, fields and links. These methods locate and compare fields, inspect types and build compositions; parent operations separately control structural ancestry. A path selects the place on which an operation acts.

## Standard methods

### Search, comparison and retry

| Method | Form | Action |
| --- | --- | --- |
| `graph\equalFields` | `equalFields(first, second, same)` | Compare corresponding fields recursively in order. Defaults: `same` — `0`. |

### Fields, properties and operation adaptation

| Method | Form | Action |
| --- | --- | --- |
| `graph\asOperand` | `asOperand(operation template)` | Registers the same method in `sys.operators` with a prefix, suffix or binary template; no separate priority argument is accepted. |
| `graph\assoc` | `assoc(rows, key, same, keyIndex)` | Find the first row with a matching key and return it in Maybe. Defaults: `same` — `0`, `keyIndex` — `0`. |
| `graph\getProperties` | `getProperties(properties, indicators, same)` | Find the first property matching a supplied key and return its key, value and index. Defaults: `same` — `0`. |
| `graph\getProperty` | `getProperty(properties, key, same)` | Find the first property value for a key and return it in Maybe. Defaults: `same` — `0`. |
| `graph\mismatch` | `mismatch(first, second, same)` | Find the first differing index or shared-prefix boundary when lengths differ. Defaults: `same` — `0`. |
| `graph\pairlis` | `pairlis(keys, values, tail)` | Build key-value rows from two sequences and append the supplied tail. Defaults: `tail` — `()`. |
| `graph\removeProperty` | `removeProperty(properties, key, same)` | Remove the first pair with the supplied key and report whether it was removed. Defaults: `same` — `0`. |
| `graph\searchSequence` | `searchSequence(items, pattern, same, start)` | Find the first full subsequence match starting at or after the supplied position. Defaults: `same` — `0`, `start` — `0`. |
| `graph\setProperty` | `setProperty(properties, key, value, same)` | Update the first matching property or append a new key-value pair. Defaults: `same` — `0`. |
| `graph\substitute` | `substitute(items, oldValue, newValue, same)` | Create an Array replacing every element equal to the specified value. Defaults: `same` — `0`. |

### Value type

| Method | Form | Action |
| --- | --- | --- |
| `graph\type` | `type(x)` | Obtain the `lmx` value from the `type` field of `{type value}`. For a frame variable this is the declared type. |

### Field types

| Method | Form | Action |
| --- | --- | --- |
| `graph\types` | `types(source)` | Return immediate field TypeRefs in order, preserving canonical type identities. |

### Names and signatures

| Method | Form | Action |
| --- | --- | --- |
| `graph\names` | `names(source)` | Return immediate field names, retaining typed absence for anonymous positions. |
| `graph\rename` | `rename(source, indices, labels)` | Copy the graph and replace selected field names. |
| `graph\signature` | `signature(operation)` | Obtain a method's positional input and result description. |

### Field selection and composition

| Method | Form | Action |
| --- | --- | --- |
| `graph\bindFields` | `bindFields(operation, bindings)` | Supply DATA defaults through merge while retaining method input positions. |
| `graph\composeData` | `composeData(code, overlay)` | Merge a method's actual DATA with explicitly supplied data. |
| `graph\defaults` | `defaults(source, fallback)` | Add fallback fields while retaining fields already present in the source. |
| `graph\derive` | `derive(base, extension)` | Build a derived Structure through ordinary merge composition. |
| `graph\diff` | `diff(before, after)` | Describe differences between field sequences by record identity. |
| `graph\omit` | `omit(source, indices)` | Create a sequence omitting fields at the specified indices. |
| `graph\patch` | `patch(source, change)` | Apply prevalidated changes to a fresh field container. |
| `graph\project` | `project(source, indices)` | Deep-copy selected fields through one shared graph map. |
| `graph\reorder` | `reorder(source, permutation)` | Create a field sequence under a complete validated permutation. |
| `graph\select` | `select(source, indices)` | Select fields by index while retaining their types and storage profile. |

[Complete method contracts](../../docs/core_catalog/core/inventory.lmx)

<a id="base-graph-operations"></a>
## Basic graph operations

<a id="base-field-paths"></a>
### Field paths

| Form | Action |
| --- | --- |
| `object\field` | Select a field by name. For single `x :int 5` in `S` use `S\x`; a multi-variable `int:` group retains the type step. |
| `object\(n)field` | Select zero-based occurrence `n` of `field`. The name immediately follows `)`. |

[Paths](../LMX_semantics.en.md#references)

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

Permanent primitive, Array and pointer types have shared descriptions; computed descriptions are frame-local. A user Structure is its own type. `type(@double)` gives `@double` and `type@(@double)` gives `double`. `S\T` names field T. `S\(choose(T))\method(args)` obtains a branch pointer; choose resolves in the current frame. `switch(names)` selects by names. `dispatch(methods, code, args)` returns the invoked method's result. These selectors preserve single values and arrays of values.

```lmx
Original:
    x :int 5
    y :int 8

Copied:
    copy(@(Original\int))
```

`Copied` has new slots containing the addresses of `Original`'s records. Their target objects remain shared.

[Copy, merge and import](../LMX_semantics.en.md#composition) · [Instance header](../LMX_semantics.en.md#header-receivers) · [Type description](../LMX_semantics.en.md#get-type-descriptor)

[All operator groups](../operators.en.md)

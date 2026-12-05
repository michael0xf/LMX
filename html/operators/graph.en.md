# Structures and graph

[All operator groups](../operators.en.md)

Group: `graph`.

## Standard methods

### Search, comparison and retry

| Method | Form | Action |
| --- | --- | --- |
| [`graph\equalFields`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx#L37) | `equalFields(first, second, same)` | Compare corresponding fields recursively in order. Defaults: `same` — `0`. |

### Fields, properties and operation adaptation

| Method | Form | Action |
| --- | --- | --- |
| [`graph\asOperand`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx#L333) | `asOperand(operation, priority)` | Prepare a method as an operator with the supplied precedence and original result contract. |
| [`graph\assoc`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx#L67) | `assoc(rows, key, same, keyIndex)` | Find the first row with a matching key and return it in Maybe. Defaults: `same` — `0`, `keyIndex` — `0`. |
| [`graph\getProperties`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx#L143) | `getProperties(properties, indicators, same)` | Find the first property matching a supplied key and return its key, value and index. Defaults: `same` — `0`. |
| [`graph\getProperty`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx#L96) | `getProperty(properties, key, same)` | Find the first property value for a key and return it in Maybe. Defaults: `same` — `0`. |
| [`graph\mismatch`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx#L205) | `mismatch(first, second, same)` | Find the first differing index or shared-prefix boundary when lengths differ. Defaults: `same` — `0`. |
| [`graph\pairlis`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx#L82) | `pairlis(keys, values, tail)` | Build key-value rows from two sequences and append the supplied tail. Defaults: `tail` — `()`. |
| [`graph\removeProperty`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx#L124) | `removeProperty(properties, key, same)` | Remove the first pair with the supplied key and report whether it was removed. Defaults: `same` — `0`. |
| [`graph\searchSequence`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx#L226) | `searchSequence(items, pattern, same, start)` | Find the first full subsequence match starting at or after the supplied position. Defaults: `same` — `0`, `start` — `0`. |
| [`graph\setProperty`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx#L110) | `setProperty(properties, key, value, same)` | Update the first matching property or append a new key-value pair. Defaults: `same` — `0`. |
| [`graph\substitute`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx#L244) | `substitute(items, oldValue, newValue, same)` | Create an Array replacing every element equal to the specified value. Defaults: `same` — `0`. |

### Value type

| Method | Form | Action |
| --- | --- | --- |
| [`graph\type`](../../docs/spec/patterns/LMX_Fn_Receivers/src/operation_forms.lmx#L24) | `type(value)` | Obtain the canonical TypeRef of one whole value. |

### Field types

| Method | Form | Action |
| --- | --- | --- |
| [`graph\types`](../../docs/spec/patterns/LMX_Fn_Receivers/src/reflection.lmx#L24) | `types(source)` | Return immediate field TypeRefs in order, preserving canonical type identities. |

### Names and signatures

| Method | Form | Action |
| --- | --- | --- |
| [`graph\names`](../../docs/spec/patterns/LMX_Fn_Receivers/src/reflection_bridges.lmx#L20) | `names(source)` | Return immediate field names, retaining typed absence for anonymous positions. |
| [`graph\rename`](../../docs/spec/patterns/LMX_Fn_Receivers/src/reflection_bridges.lmx#L33) | `rename(source, indices, labels)` | Copy the graph and replace selected field names. |
| [`graph\signature`](../../docs/spec/patterns/LMX_Fn_Receivers/src/reflection_bridges.lmx#L8) | `signature(operation)` | Obtain a method's positional input and result description. |

### Field selection and composition

| Method | Form | Action |
| --- | --- | --- |
| [`graph\bindFields`](../../docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx#L216) | `bindFields(operation, bindings)` | Supply DATA defaults through merge while retaining method input positions. |
| [`graph\composeData`](../../docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx#L198) | `composeData(code, overlay)` | Merge a method's actual DATA with explicitly supplied data. |
| [`graph\defaults`](../../docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx#L48) | `defaults(source, fallback)` | Add fallback fields while retaining fields already present in the source. |
| [`graph\derive`](../../docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx#L59) | `derive(base, extension)` | Build a derived Structure through ordinary merge composition. |
| [`graph\diff`](../../docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx#L82) | `diff(before, after)` | Describe differences between field sequences by record identity. |
| [`graph\omit`](../../docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx#L19) | `omit(source, indices)` | Create a sequence omitting fields at the specified indices. |
| [`graph\patch`](../../docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx#L129) | `patch(source, change)` | Apply prevalidated changes to a fresh field container. |
| [`graph\project`](../../docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx#L37) | `project(source, indices)` | Deep-copy selected fields through one shared graph map. |
| [`graph\reorder`](../../docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx#L28) | `reorder(source, permutation)` | Create a field sequence under a complete validated permutation. |
| [`graph\select`](../../docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx#L10) | `select(source, indices)` | Select fields by index while retaining their types and storage profile. |

[Complete method contracts](../../docs/core_catalog/core/inventory.lmx)

[All operator groups](../operators.en.md)

# Sequences

Sequences — the Apache APR, Apache APR-util, Embedded Artistry libc, gb, klib, netCDF, SDL 3, stb and STC libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `seq`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| klib | [Help](../../docs/core_catalog/bindings/base_klib.help.lmx) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L2513) | Containers, hash tables, strings, sorting and numerical utilities. |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L5929) | Image loading and processing, fonts, geometry and utility containers. |
| STC | [Help](../../docs/core_catalog/bindings/base_stc.help.lmx) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L6253) | Typed containers, strings, views and regular expressions. |
| Embedded Artistry libc | [Help](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L2322) | Strings, memory and portable standard-library operations. |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L2424) | Memory, strings, containers, files and system services. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L6) | Arrays, tables and hash tables associated with APR memory pools. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L859) | Additional APR services: encoding, containers, XML and data access. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L5439) | Typed property tables, sorting and element lookup. |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L5238) | Reading and writing scientific arrays, dimensions, variables and metadata. |

## Standard methods

### Sequence transformations

| Method | Form | Action |
| --- | --- | --- |
| [`seq\filter`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L33) | `filter(items, accepts)` | Keep elements accepted by a predicate in source order and storage profile. |
| [`seq\foldl`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L61) | `foldl(items, seed, step)` | Accumulate from left to right starting with the supplied seed. |
| [`seq\groupBy`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L225) | `groupBy(items, keyOf, sameKey)` | Group elements by keys while preserving group and element order. Defaults: `keyOf` — `0`, `sameKey` — `0`. |
| [`seq\map`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L13) | `map(items, transform)` | Apply a method to each element in order and collect the results. |
| [`seq\scanl`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L133) | `scanl(items, seed, step)` | Return the seed and every intermediate left-to-right accumulation result. |
| [`seq\transpose`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L184) | `transpose(rows)` | Transpose a rectangular Structure of rows. |
| [`seq\traverse`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L159) | `traverse(items, next)` | Collect present Maybe results and stop at the first absence. |
| [`seq\zip`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L85) | `zip(first, second)` | Pair corresponding elements up to the shorter sequence's length. |
| [`seq\zipWith`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L107) | `zipWith(first, second, combine)` | Apply a binary method to corresponding elements of two sequences. |

### Values and continuations

| Method | Form | Action |
| --- | --- | --- |
| [`seq\bind`](../../docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx#L91) (Array) | `bind(input, next)` | Apply a method to elements and concatenate its result sequences by one level. |
| [`seq\list`](../../docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx#L83) | `list(values)` | Create a shallow sequence copy in a reference Array. |

### Search, comparison and retry

| Method | Form | Action |
| --- | --- | --- |
| [`seq\findFirst`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx#L9) | `findFirst(items, accepts)` | Return Maybe containing the first element accepted by the predicate. |

### Sorting and distinct values

| Method | Form | Action |
| --- | --- | --- |
| [`seq\sort`](../../docs/spec/patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx#L15) | `sort(items, compare)` | Create a stably sorted sequence under the supplied comparison. |
| [`seq\unique`](../../docs/spec/patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx#L77) | `unique(items, same)` | Retain first occurrences of distinct values in source order. Defaults: `same` — `0`. |

### Partitioning, accumulation and sets

| Method | Form | Action |
| --- | --- | --- |
| [`seq\adjoin`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L487) | `adjoin(items, value, same)` | Prepend a value to a fresh Array when it is absent from the source. Defaults: `same` — `0`. |
| [`seq\chunks`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L161) | `chunks(items, size, strict)` | Split a sequence into nonoverlapping chunks of the specified size. Defaults: `strict` — `0`. |
| [`seq\collect`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L453) | `collect(next, limit)` | Collect producer values until Stop or the supplied limit. Defaults: `limit` — `-1`. |
| [`seq\cycle`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L391) | `cycle(items, count, rejectNegative)` | Repeat a sequence a specified finite number of times. Defaults: `rejectNegative` — `0`. |
| [`seq\difference`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L525) | `difference(first, second, same)` | Retain unique values from the first source that are absent from the second. Defaults: `same` — `0`. |
| [`seq\drop`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L39) | `drop(items, count)` | Create the suffix after the specified number of elements. |
| [`seq\dropWhile`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L75) | `dropWhile(items, accepts)` | Return the suffix beginning with the first element rejected by the predicate. |
| [`seq\enumerate`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L111) | `enumerate(items, start)` | Pair elements with successive indices starting at the specified number. Defaults: `start` — `0`. |
| [`seq\filterMap`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L278) | `filterMap(items, transform)` | Transform elements to Maybe and collect present values. |
| [`seq\findMap`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L284) | `findMap(items, transform)` | Return the first present Maybe produced by the transform. |
| [`seq\foldr`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L233) | `foldr(items, seed, step)` | Accumulate right to left, passing each element and accumulator to the step. |
| [`seq\groupAdjacent`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L336) | `groupAdjacent(items, keyOf, sameKey)` | Group adjacent elements having the same key. Defaults: `keyOf` — `0`, `sameKey` — `0`. |
| [`seq\includes`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L478) | `includes(items, value, same)` | Check for a value under the selected equality. Defaults: `same` — `0`. |
| [`seq\intersection`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L522) | `intersection(first, second, same)` | Retain unique values from the first source that occur in the second. Defaults: `same` — `0`. |
| [`seq\intersperse`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L174) | `intersperse(items, separator)` | Insert the supplied separator between adjacent elements. |
| [`seq\isSubset`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L537) | `isSubset(first, second, same)` | Check whether every distinct value in the first source occurs in the second. Defaults: `same` — `0`. |
| [`seq\join`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L201) (Array) | `join(parts, separator)` | Join sequence parts with the supplied separator. |
| [`seq\mapAccumL`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L322) | `mapAccumL(items, seed, step)` | Transform elements left to right while passing state between steps. |
| [`seq\mapAccumR`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L325) | `mapAccumR(items, seed, step)` | Transform elements right to left while retaining original output positions. |
| [`seq\mapWhile`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L281) | `mapWhile(items, transform)` | Transform elements to Maybe until the first absent result. |
| [`seq\partition`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L88) | `partition(items, accepts)` | Partition elements stably into two groups according to a predicate. |
| [`seq\replicate`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L374) | `replicate(value, count)` | Create the specified count of a ready value record; references retain their shared target. |
| [`seq\scanr`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L236) | `scanr(items, seed, step)` | Return right-to-left accumulation results, including the seed at the end. |
| [`seq\span`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L79) | `span(items, accepts)` | Obtain an accepted prefix and remaining suffix in one predicate pass. |
| [`seq\splitAt`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L42) | `splitAt(items, count)` | Split a sequence at one validated position and return both parts. |
| [`seq\starmap`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L406) | `starmap(rows, operation)` | Use each row as the argument vector of one method call. |
| [`seq\symmetricDifference`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L528) | `symmetricDifference(first, second, same)` | Collect values present in exactly one of the two sources. Defaults: `same` — `0`. |
| [`seq\take`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L36) | `take(items, count)` | Create a prefix of the requested count clamped to source length. |
| [`seq\takeWhile`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L71) | `takeWhile(items, accepts)` | Take the longest initial segment accepted by the predicate. |
| [`seq\union`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L519) | `union(first, second, same)` | Collect unique values from the first source, then the second. Defaults: `same` — `0`. |
| [`seq\unzip`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L213) | `unzip(pairs)` | Split a sequence of pairs into two sequences. |
| [`seq\windows`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L135) | `windows(items, width, step, partial)` | Obtain windows of the specified width and step; partial permits a final short window. Defaults: `width` — `2`, `step` — `1`, `partial` — `0`. |
| [`seq\zipLongest`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L426) | `zipLongest(first, second, fill)` | Pair sequences up to the longer length, padding missing elements with the supplied value. |

### Value and field processing

| Method | Form | Action |
| --- | --- | --- |
| [`seq\findField`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx#L180) | `findField(source, label, occurrence)` | Return Maybe containing the specified occurrence of a named field. |
| [`seq\getField`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx#L209) | `getField(source, label, occurrence)` | Obtain the specified field occurrence's record; absence raises FxIndex. |
| [`seq\hasField`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx#L201) | `hasField(source, label, occurrence)` | Check whether the specified occurrence of a named field exists. |

### Array filling

| Method | Form | Action |
| --- | --- | --- |
| [`seq\fill`](../../docs/spec/patterns/LMX_Fn_Receivers/src/fill.lmx#L5) | `fill(target, value)` | Write the supplied value to every element of an existing Array, retaining length and identity. |

### Final elements

| Method | Form | Action |
| --- | --- | --- |
| [`seq\last`](../../docs/spec/patterns/LMX_Fn_Receivers/src/last.lmx#L5) | `last(items, count)` | Create an Array of the last min(count, length) elements in their original order. |

### Binary search

| Method | Form | Action |
| --- | --- | --- |
| [`seq\lowerBound`](../../docs/spec/patterns/LMX_Fn_Receivers/src/lowerBound.lmx#L6) | `lowerBound(items, needle, less)` | Use binary search to find the first element for which less(element, needle) is false. |

### Sequence and text profiles

| Method | Form | Action |
| --- | --- | --- |
| [`seq\format`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L50) (profile) | `format(value, profile, arguments)` | Format a value under an explicitly selected profile. `arguments` defaults to the empty group `()`. |
| [`seq\parse`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L59) (profile) | `parse(source, profile, arguments)` | Parse a source under an explicitly selected profile and result contract. `arguments` defaults to the empty group `()`. |
| [`seq\range`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L17) (profile) | `range(start, stop, step, profile)` | Build a range using a profile that defines the Array type, ordering, validation and stepping. |

### Ranges, slices and search

| Method | Form | Action |
| --- | --- | --- |
| [`seq\all`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx#L182) | `all(items, accepts)` | Test elements in order until the first false result. |
| [`seq\any`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx#L161) | `any(items, accepts)` | Test elements in order until the first true result. |
| [`seq\compress`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx#L128) | `compress(source, mask)` | Select elements using a Boolean mask of equal length. |
| [`seq\concat`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx#L80) | `concat(parts)` | Concatenate sequences by one level. |
| [`seq\count`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx#L224) | `count(items, accepts)` | Count elements accepted by the predicate. |
| [`seq\index`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx#L203) | `index(items, accepts)` | Return Maybe containing the first element index accepted by the predicate. |
| [`seq\range`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx#L9) | `range(start, stop, step)` | Build a half-open range with the specified start, stop and step. Defaults: `step` — `1`. |
| [`seq\reverse`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx#L65) | `reverse(source)` | Create a reversed container while retaining reference target addresses. |
| [`seq\slice`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx#L50) | `slice(source, begin, end)` | Create a validated half-open slice retaining the source storage profile. |

### Range updates

| Method | Form | Action |
| --- | --- | --- |
| [`seq\append`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx#L91) | `append(target, values)` | Append values and return the same target. |
| [`seq\deleteAt`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx#L111) | `deleteAt(target, begin, end)` | Delete the specified range and return the same target. |
| [`seq\insert`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx#L102) | `insert(target, position, values)` | Insert values at the specified position and return the same target. |
| [`seq\replaceRange`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx#L13) | `replaceRange(target, begin, end, values)` | Replace a range with overlap-safe handling and return the same target. |
| [`seq\splice`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx#L75) | `splice(target, begin, end, values)` | Replace a range and return removed elements in a fresh shallow container. |

[Complete method contracts](../../docs/core_catalog/core/inventory.lmx)

## Operations by purpose

| Section | Operations |
| --- | ---: |
| [String sequences](seq--strings.en.md) | 110 |
| [Buffers and stream blocks](seq--buffers.en.md) | 55 |
| [Sizes, memory and container operations](seq--utilities.en.md) | 94 |

## Contents

- [Arrays, tables and properties](#purpose-arrays)
- [Hash tables and sets](#purpose-hash)
- [Queues, lists and resource pools](#purpose-queues)
- [Sorting and search](#purpose-sorting)
- [Expression parsing and conversions](#purpose-expressions)
- [Random and statistical sequences](#purpose-statistical)

<a id="purpose-arrays"></a>
## Arrays, tables and properties

Dynamic arrays store elements by index; SDL property tables store named, typed values. Each container retains its allocation and element-ownership rules.

| Arguments | Meaning and use |
| --- | --- |
| `t`, `props`, `arr`, `a`, `b` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `key`, `name`, `val`, `default_value` | A key/property name, value and fallback for a missing key. In APR hash, klen specifies key length; hi is the current iterator position. |
| `p`, `src`, `dst`, `nelts`, `first`, `second`, `overlay`, `base` | Copy/merge source and destination, array dimensions and comparison/merge/cleanup callbacks. Pool controls APR-container lifetime. |

- [`seq\ClearProperty`](../../docs/core_catalog/bindings/seq.lm2#L5459) — Clear a property from a group of properties.
- [`seq\CopyProperties`](../../docs/core_catalog/bindings/seq.lm2#L5701) — Copy a group of properties.
- [`seq\CreateProperties`](../../docs/core_catalog/bindings/seq.lm2#L5664) — Create a group of properties.
- [`seq\DestroyProperties`](../../docs/core_catalog/bindings/seq.lm2#L5680) — Destroy a group of properties.
- [`seq\EnumerateProperties`](../../docs/core_catalog/bindings/seq.lm2#L5447) — Enumerate the properties contained in a group of properties.
- [`seq\GetBooleanProperty`](../../docs/core_catalog/bindings/seq.lm2#L5482) — Get a boolean property from a group of properties.
- [`seq\GetFloatProperty`](../../docs/core_catalog/bindings/seq.lm2#L5507) — Get a floating point property from a group of properties.
- [`seq\GetGlobalProperties`](../../docs/core_catalog/bindings/seq.lm2#L5669) — Get the global SDL properties.
- [`seq\GetNumberProperty`](../../docs/core_catalog/bindings/seq.lm2#L5547) — Get a number property from a group of properties.
- [`seq\GetPointerProperty`](../../docs/core_catalog/bindings/seq.lm2#L5572) — Get a pointer property from a group of properties.
- [`seq\GetPropertyType`](../../docs/core_catalog/bindings/seq.lm2#L5464) — Get the type of a property in a group of properties.
- [`seq\HasProperty`](../../docs/core_catalog/bindings/seq.lm2#L5469)
- [`seq\LockProperties`](../../docs/core_catalog/bindings/seq.lm2#L5685) — Lock a group of properties.
- [`seq\UnlockProperties`](../../docs/core_catalog/bindings/seq.lm2#L5690) — Unlock a group of properties.
- [`seq\array_append`](../../docs/core_catalog/bindings/seq.lm2#L293) — Append one array to the end of another, creating a new array in the process.
- [`seq\array_cat`](../../docs/core_catalog/bindings/seq.lm2#L201) — Concatenate two arrays together.
- [`seq\array_clear`](../../docs/core_catalog/bindings/seq.lm2#L180) — Remove all elements from an array.
- [`seq\array_copy`](../../docs/core_catalog/bindings/seq.lm2#L276) — Copy the entire array.
- [`seq\array_copy_hdr`](../../docs/core_catalog/bindings/seq.lm2#L281) — Copy the headers of the array, and arrange for the elements to be copied if and only if the code subsequently does a push or arraycat.
- [`seq\array_make`](../../docs/core_catalog/bindings/seq.lm2#L67)
- [`seq\array_pop`](../../docs/core_catalog/bindings/seq.lm2#L185) — Remove an element from an array (as a first-in, last-out stack).
- [`seq\array_push`](../../docs/core_catalog/bindings/seq.lm2#L190) — Add a new element to an array (as a first-in, last-out stack).
- [`seq\is_empty_array`](../../docs/core_catalog/bindings/seq.lm2#L170) — Determine if the array is empty (either NULL or having no elements).
- [`seq\is_empty_table`](../../docs/core_catalog/bindings/seq.lm2#L380) — Determine if the table is empty (either NULL or having no elements).
- [`seq\table_add`](../../docs/core_catalog/bindings/seq.lm2#L418) — Add data to a table, regardless of whether there is another element with the same key.
- [`seq\table_addn`](../../docs/core_catalog/bindings/seq.lm2#L423) — Add data to a table, regardless of whether there is another element with the same key.
- [`seq\table_clear`](../../docs/core_catalog/bindings/seq.lm2#L385) — Delete all of the elements from a table.
- [`seq\table_clone`](../../docs/core_catalog/bindings/seq.lm2#L332) — Create a new table whose contents are deep copied from the given table.
- [`seq\table_compress`](../../docs/core_catalog/bindings/seq.lm2#L159) — Eliminate redundant entries in a table by either overwriting or merging duplicates.
- [`seq\table_copy`](../../docs/core_catalog/bindings/seq.lm2#L337) — Create a new table and copy another table into it.
- [`seq\table_do`](../../docs/core_catalog/bindings/seq.lm2#L29) — Iterate over a table running the provided function once for every element in the table.
- [`seq\table_elts`](../../docs/core_catalog/bindings/seq.lm2#L390) — Get the elements from a table.
- [`seq\table_get`](../../docs/core_catalog/bindings/seq.lm2#L401) — Get the value associated with a given key from the table.
- [`seq\table_getm`](../../docs/core_catalog/bindings/seq.lm2#L349) — Get values associated with a given key from the table.
- [`seq\table_make`](../../docs/core_catalog/bindings/seq.lm2#L54) — Make a new table.
- [`seq\table_merge`](../../docs/core_catalog/bindings/seq.lm2#L428) — Add data to a table by merging the value with data that has already been stored.
- [`seq\table_mergen`](../../docs/core_catalog/bindings/seq.lm2#L433) — Add data to a table by merging the value with data that has already been stored.
- [`seq\table_overlap`](../../docs/core_catalog/bindings/seq.lm2#L147) — Add the entries of table `b` to `a`: merge values with `APR_OVERLAP_TABLES_MERGE`, retain duplicates with `APR_OVERLAP_TABLES_ADD`, otherwise replace values of matching keys.
- [`seq\table_overlay`](../../docs/core_catalog/bindings/seq.lm2#L321) — Merge two tables into one new table.
- [`seq\table_set`](../../docs/core_catalog/bindings/seq.lm2#L438) — Add a key/value pair to a table.
- [`seq\table_setn`](../../docs/core_catalog/bindings/seq.lm2#L443) — Add a key/value pair to a table.
- [`seq\table_unset`](../../docs/core_catalog/bindings/seq.lm2#L406) — Remove data from the table.
- [`seq\table_vdo`](../../docs/core_catalog/bindings/seq.lm2#L15) — Iterate over a table running the provided function once for every element in the table.

<a id="purpose-hash"></a>
## Hash tables and sets

A hash table associates keys with values. APR supports iteration and table merging; SDL setters assign properties and optionally a cleanup callback.

| Arguments | Meaning and use |
| --- | --- |
| `ht`, `props`, `self`, `b` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `name`, `value`, `key`, `ke`, `hi`, `klen`, `len`, `val` | A key/property name, value and fallback for a missing key. In APR hash, klen specifies key length; hi is the current iterator position. |
| `p`, `pool`, `size`, `overlay`, `base`, `hash_func`, `merger`, `cleanup` | Copy/merge source and destination, array dimensions and comparison/merge/cleanup callbacks. Pool controls APR-container lifetime. |

- [`seq\SetBooleanProperty`](../../docs/core_catalog/bindings/seq.lm2#L5494) — Set a boolean property in a group of properties.
- [`seq\SetFloatProperty`](../../docs/core_catalog/bindings/seq.lm2#L5519) — Set a floating point property in a group of properties.
- [`seq\SetNumberProperty`](../../docs/core_catalog/bindings/seq.lm2#L5559) — Set an integer property in a group of properties.
- [`seq\SetPointerProperty`](../../docs/core_catalog/bindings/seq.lm2#L5589) — Set a pointer property in a group of properties.
- [`seq\SetPointerPropertyWithCleanup`](../../docs/core_catalog/bindings/seq.lm2#L5534) — Set a pointer property in a group of properties with a cleanup function that is called when the property is deleted.
- [`seq\SetStringProperty`](../../docs/core_catalog/bindings/seq.lm2#L5594) — Set a string property in a group of properties.
- [`seq\bucket_file_set_buf_size`](../../docs/core_catalog/bindings/seq.lm2#L1053) — Set the size of the read buffer allocated by a FILE bucket (default is APR_BUCKET_BUFF_SIZE) memory-mapping is disabled only)
- [`seq\hash_clear`](../../docs/core_catalog/bindings/seq.lm2#L249) — Clear any key/value pairs in the hash table.
- [`seq\hash_copy`](../../docs/core_catalog/bindings/seq.lm2#L370) — Make a copy of a hash table
- [`seq\hash_count`](../../docs/core_catalog/bindings/seq.lm2#L254) — Get the number of key/value pairs in the hash table.
- [`seq\hash_do`](../../docs/core_catalog/bindings/seq.lm2#L42) — Iterate over a hash table running the provided function once for every element in the hash table.
- [`seq\hash_first`](../../docs/core_catalog/bindings/seq.lm2#L304) — Start iterating over the entries in a hash table.
- [`seq\hash_get`](../../docs/core_catalog/bindings/seq.lm2#L105) — Look up the value associated with a key in a hash table.
- [`seq\hash_make`](../../docs/core_catalog/bindings/seq.lm2#L359) — Create a hash table.
- [`seq\hash_make_custom`](../../docs/core_catalog/bindings/seq.lm2#L79) — Create a hash table with a custom hash function
- [`seq\hash_merge`](../../docs/core_catalog/bindings/seq.lm2#L120) — Merge two hash tables into one new hash table.
- [`seq\hash_next`](../../docs/core_catalog/bindings/seq.lm2#L211) — Continue iterating over the entries in a hash table.
- [`seq\hash_overlay`](../../docs/core_catalog/bindings/seq.lm2#L316) — Merge two hash tables into one new hash table.
- [`seq\hash_set`](../../docs/core_catalog/bindings/seq.lm2#L134) — Associate a value with a key in a hash table.
- [`seq\hash_this`](../../docs/core_catalog/bindings/seq.lm2#L239) — Get the current entry's details from the iteration state.
- [`seq\hash_this_key`](../../docs/core_catalog/bindings/seq.lm2#L216) — Get the current entry's key from the iteration state.
- [`seq\hash_this_key_len`](../../docs/core_catalog/bindings/seq.lm2#L221) — Get the current entry's key length from the iteration state.
- [`seq\hash_this_val`](../../docs/core_catalog/bindings/seq.lm2#L226) — Get the current entry's value from the iteration state.
- [`seq\hashfunc_default`](../../docs/core_catalog/bindings/seq.lm2#L265) — The default hash function.
- [`seq\bgzf_set_cache_size`](../../docs/core_catalog/bindings/seq.lm2#L2796) — Set the cache size.
- [`seq\c_basehash_n`](../../docs/core_catalog/bindings/seq.lm2#L6660)
- [`seq\c_hash_n`](../../docs/core_catalog/bindings/seq.lm2#L6665)
- [`seq\c_hash_str`](../../docs/core_catalog/bindings/seq.lm2#L7305)
- [`seq\cbits_set_all`](../../docs/core_catalog/bindings/seq.lm2#L6609)
- [`seq\cbits_set_pattern`](../../docs/core_catalog/bindings/seq.lm2#L6676)
- [`seq\csview_hash`](../../docs/core_catalog/bindings/seq.lm2#L7264)
- [`seq\ke_set_default_func`](../../docs/core_catalog/bindings/seq.lm2#L3624)
- [`seq\ke_set_int`](../../docs/core_catalog/bindings/seq.lm2#L3046)
- [`seq\ke_set_real`](../../docs/core_catalog/bindings/seq.lm2#L3033)
- [`seq\ke_set_real_func1`](../../docs/core_catalog/bindings/seq.lm2#L3114)
- [`seq\ke_set_real_func2`](../../docs/core_catalog/bindings/seq.lm2#L3119)
- [`seq\ke_set_str`](../../docs/core_catalog/bindings/seq.lm2#L3666)
- [`seq\kh_hash_bytes`](../../docs/core_catalog/bindings/seq.lm2#L2629)
- [`seq\kh_hash_str`](../../docs/core_catalog/bindings/seq.lm2#L3326)
- [`seq\kh_hash_uint32`](../../docs/core_catalog/bindings/seq.lm2#L3336)
- [`seq\kh_hash_uint64`](../../docs/core_catalog/bindings/seq.lm2#L3341)
- [`seq\stbds_hash_bytes`](../../docs/core_catalog/bindings/seq.lm2#L6028)
- [`seq\stbds_hash_string`](../../docs/core_catalog/bindings/seq.lm2#L5963)
- [`seq\zsview_hash`](../../docs/core_catalog/bindings/seq.lm2#L7284)

<a id="example-capi_3abbbeae1e474cb4"></a>
### Example: `seq\hash_count`

Count two distinct keys after inserting alpha and beta into a fresh APR hash.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: seq\apr\prepared\hash_count(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_ht` | An apr_hash_t from a live APR pool, containing distinct keys alpha and beta with nonnull values. |

Conditions of this example:

- Initialize APR and a pool, create a hash, and use APR_HASH_KEY_STRING or the correct explicit key lengths. Keep the key strings and values live.
- APR hash insertion borrows key/value storage; destroying the owner pool releases the hash. A null value means deletion, so the fixture uses nonnull values.

The example check expects: `2`.

[LMX example](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx#L47) · [LMX test](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx#L63)

<a id="purpose-queues"></a>
## Queues, lists and resource pools

A queue transfers elements between producers and consumers. Blocking and try operations differ in waiting behavior; bucket objects separately describe memory or stream-data blocks.

| Arguments | Meaning and use |
| --- | --- |
| `reslist`, `queue`, `plist`, `list`, `b`, `a` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `data`, `resource`, `pool`, `free_func`, `datap`, `queue_capacity`, `min`, `smax` | The transferred item/resource, queue/pool capacity and wait time. Con/de creates and destroys a resource using params. |
| `buf`, `key`, `mp`, `nbyte`, `length`, `size`, `sizep`, `p` | A buffer/memory pool with its size, list key/value or clone source item. Sizep/keyp/valuep receive the corresponding container item information. |

- [`seq\bucket_heap_create`](../../docs/core_catalog/bindings/seq.lm2#L1140) — Create a bucket referring to memory on the heap.
- [`seq\bucket_heap_make`](../../docs/core_catalog/bindings/seq.lm2#L1285) — Make the bucket passed in a bucket refer to heap data
- [`seq\bucket_pool_create`](../../docs/core_catalog/bindings/seq.lm2#L1111) — Create a bucket referring to memory allocated from a pool.
- [`seq\bucket_pool_make`](../../docs/core_catalog/bindings/seq.lm2#L1299) — Make the bucket passed in a bucket refer to pool data
- [`seq\queue_create`](../../docs/core_catalog/bindings/seq.lm2#L1312) — create a FIFO queue
- [`seq\queue_interrupt_all`](../../docs/core_catalog/bindings/seq.lm2#L1549) — interrupt all the threads blocking on this queue.
- [`seq\queue_pop`](../../docs/core_catalog/bindings/seq.lm2#L1570) — pop/get an object from the queue, blocking if the queue is already empty
- [`seq\queue_push`](../../docs/core_catalog/bindings/seq.lm2#L1575) — push/add an object to the queue, blocking if the queue is already full
- [`seq\queue_size`](../../docs/core_catalog/bindings/seq.lm2#L1554)
- [`seq\queue_term`](../../docs/core_catalog/bindings/seq.lm2#L1559) — terminate the queue, sending an interrupt to all the blocking threads
- [`seq\queue_trypop`](../../docs/core_catalog/bindings/seq.lm2#L1580) — pop/get an object to the queue, returning immediately if the queue is empty
- [`seq\queue_trypush`](../../docs/core_catalog/bindings/seq.lm2#L1585) — push/add an object to the queue, returning immediately if the queue is full
- [`seq\reslist_acquire`](../../docs/core_catalog/bindings/seq.lm2#L1616) — Retrieve a resource from the list, creating a new one if necessary.
- [`seq\reslist_acquired_count`](../../docs/core_catalog/bindings/seq.lm2#L1595)
- [`seq\reslist_cleanup_order_set`](../../docs/core_catalog/bindings/seq.lm2#L1086) — Set reslist cleanup order.
- [`seq\reslist_create`](../../docs/core_catalog/bindings/seq.lm2#L897) — Create a new resource list with the following parameters:
- [`seq\reslist_destroy`](../../docs/core_catalog/bindings/seq.lm2#L1600) — Destroy the given resource list and all resources controlled by this list.
- [`seq\reslist_invalidate`](../../docs/core_catalog/bindings/seq.lm2#L1621) — Invalidate a resource in the pool - e.g. a database connection that returns a "lost connection" error and can't be restored.
- [`seq\reslist_maintain`](../../docs/core_catalog/bindings/seq.lm2#L1605) — Perform routine maintenance on the resource list.
- [`seq\reslist_release`](../../docs/core_catalog/bindings/seq.lm2#L1626)
- [`seq\reslist_timeout_set`](../../docs/core_catalog/bindings/seq.lm2#L1097) — Set the timeout the acquire will wait for a free resource when the maximum number of resources is exceeded.
- [`seq\kmp_alloc`](../../docs/core_catalog/bindings/seq.lm2#L3742)
- [`seq\kmp_destroy`](../../docs/core_catalog/bindings/seq.lm2#L3747)
- [`seq\kmp_free`](../../docs/core_catalog/bindings/seq.lm2#L3758)
- [`seq\kmp_init`](../../docs/core_catalog/bindings/seq.lm2#L3935)
- [`seq\kt_forpool`](../../docs/core_catalog/bindings/seq.lm2#L2982)
- [`seq\kt_forpool_destroy`](../../docs/core_catalog/bindings/seq.lm2#L3352)
- [`seq\kt_forpool_init`](../../docs/core_catalog/bindings/seq.lm2#L2552)
- [`seq\ncproplistadd`](../../docs/core_catalog/bindings/seq.lm2#L5246)
- [`seq\ncproplistaddbytes`](../../docs/core_catalog/bindings/seq.lm2#L5260)
- [`seq\ncproplistaddx`](../../docs/core_catalog/bindings/seq.lm2#L5276)
- [`seq\ncproplistclone`](../../docs/core_catalog/bindings/seq.lm2#L5348)
- [`seq\ncproplistfree`](../../docs/core_catalog/bindings/seq.lm2#L5312)
- [`seq\ncproplistget`](../../docs/core_catalog/bindings/seq.lm2#L5325)
- [`seq\ncproplistith`](../../docs/core_catalog/bindings/seq.lm2#L5291)
- [`seq\ncproplistnew`](../../docs/core_catalog/bindings/seq.lm2#L5301)

<a id="purpose-sorting"></a>
## Sorting and search

Sorting orders elements through comparison or key digits. Binary search requires data already sorted under the same comparison rule.

| Arguments | Meaning and use |
| --- | --- |
| `base`, `count`, `size`, `compare`, `items`, `temp`, `nmemb`, `key` | An array, element count/size, workspace and comparison with user context. Key is the search value in an ordered array. |

- [`seq\bsearch`](../../docs/core_catalog/bindings/seq.lm2#L5609) — Perform a binary search on a previously sorted array.
- [`seq\bsearch_r`](../../docs/core_catalog/bindings/seq.lm2#L5625) — Perform a binary search on a previously sorted array, passing a userdata pointer to the compare function.
- [`seq\qsort`](../../docs/core_catalog/bindings/seq.lm2#L5654)
- [`seq\qsort_r`](../../docs/core_catalog/bindings/seq.lm2#L5640) — Sort an array, passing a userdata pointer to the compare function.
- [`seq\radix_sort_u16`](../../docs/core_catalog/bindings/seq.lm2#L2446)
- [`seq\radix_sort_u32`](../../docs/core_catalog/bindings/seq.lm2#L2451)
- [`seq\radix_sort_u64`](../../docs/core_catalog/bindings/seq.lm2#L2456)
- [`seq\radix_sort_u8`](../../docs/core_catalog/bindings/seq.lm2#L2461)
- [`seq\sort`](../../docs/core_catalog/bindings/seq.lm2#L2433)
- [`seq\kson_by_index`](../../docs/core_catalog/bindings/seq.lm2#L2955)
- [`seq\kson_by_key`](../../docs/core_catalog/bindings/seq.lm2#L3781)
- [`seq\kson_by_path`](../../docs/core_catalog/bindings/seq.lm2#L2831)
- [`seq\kson_destroy`](../../docs/core_catalog/bindings/seq.lm2#L3702)
- [`seq\kson_format`](../../docs/core_catalog/bindings/seq.lm2#L3833)
- [`seq\kson_parse`](../../docs/core_catalog/bindings/seq.lm2#L3584)
- [`seq\lmx_ea_bsearch`](../../docs/core_catalog/bindings/seq.lm2#L2332)
- [`seq\lmx_ea_heapsort`](../../docs/core_catalog/bindings/seq.lm2#L2346)
- [`seq\lmx_ea_heapsort_r`](../../docs/core_catalog/bindings/seq.lm2#L2366)
- [`seq\lmx_ea_qsort`](../../docs/core_catalog/bindings/seq.lm2#L2351)
- [`seq\lmx_ea_qsort_r`](../../docs/core_catalog/bindings/seq.lm2#L2371)

<a id="purpose-expressions"></a>
## Expression parsing and conversions

Numeric helpers evaluate expressions, eigenvalues and bit-level statistics. Their states and input arrays belong to the specific algorithm, separately from standard seq methods.

| Arguments | Meaning and use |
| --- | --- |
| `b`, `a` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `ku`, `ke`, `err`, `n`, `_s`, `b`, `q`, `y` | A parsed expression and its value/type, or numeric arrays and algorithm settings. Eps/max_iter specifies tolerance/iteration limit; err receives a parse error. |
| `fd`, `url`, `buf`, `nbytes`, `offset`, `whence` | A stream source, byte buffer and length for support I/O; offset/whence sets the read position. |

- [`seq\cco_make_timer_sec`](../../docs/core_catalog/bindings/seq.lm2#L6259)
- [`seq\kbi_DNAcount64`](../../docs/core_catalog/bindings/seq.lm2#L3283)
- [`seq\kbi_popcount64`](../../docs/core_catalog/bindings/seq.lm2#L3914)
- [`seq\ke_core_sstq`](../../docs/core_catalog/bindings/seq.lm2#L2675) — Compute eigenvalues and eigenvectors for a tridiagonal matrix
- [`seq\ke_core_strq`](../../docs/core_catalog/bindings/seq.lm2#L2689) — Transform a real symmetric matrix to a tridiagonal matrix
- [`seq\ke_destroy`](../../docs/core_catalog/bindings/seq.lm2#L3614)
- [`seq\ke_eigen_sd`](../../docs/core_catalog/bindings/seq.lm2#L2658) — Compute eigenvalues/vectors for a dense symmetric matrix
- [`seq\ke_eval`](../../docs/core_catalog/bindings/seq.lm2#L3638)
- [`seq\ke_eval_int`](../../docs/core_catalog/bindings/seq.lm2#L3649)
- [`seq\ke_eval_real`](../../docs/core_catalog/bindings/seq.lm2#L3654)
- [`seq\ke_parse`](../../docs/core_catalog/bindings/seq.lm2#L3374)
- [`seq\ke_print`](../../docs/core_catalog/bindings/seq.lm2#L3619)
- [`seq\ke_unset`](../../docs/core_catalog/bindings/seq.lm2#L3394)
- [`seq\kurl_buflen`](../../docs/core_catalog/bindings/seq.lm2#L2818)
- [`seq\kurl_close`](../../docs/core_catalog/bindings/seq.lm2#L3712)
- [`seq\kurl_destroy`](../../docs/core_catalog/bindings/seq.lm2#L3978)
- [`seq\kurl_dopen`](../../docs/core_catalog/bindings/seq.lm2#L2519)
- [`seq\kurl_eof`](../../docs/core_catalog/bindings/seq.lm2#L3717)
- [`seq\kurl_error`](../../docs/core_catalog/bindings/seq.lm2#L3722)
- [`seq\kurl_fileno`](../../docs/core_catalog/bindings/seq.lm2#L3727)
- [`seq\kurl_init`](../../docs/core_catalog/bindings/seq.lm2#L3974)
- [`seq\kurl_open`](../../docs/core_catalog/bindings/seq.lm2#L3893)
- [`seq\kurl_read`](../../docs/core_catalog/bindings/seq.lm2#L3199)
- [`seq\kurl_seek`](../../docs/core_catalog/bindings/seq.lm2#L3007)
- [`seq\kurl_tell`](../../docs/core_catalog/bindings/seq.lm2#L3732)

<a id="purpose-statistical"></a>
## Random and statistical sequences

Generators retain state between samples, distributions transform random values, and HMM routines use model parameters. Set initial state explicitly for reproducible examples.

| Arguments | Meaning and use |
| --- | --- |
| `hp`, `rng`, `seed`, `hd`, `stream`, `d`, `r`, `he` | Generator/distribution state and seed, or HMM parameters and an observation sequence. Low/high sets the sampling range; matrix dimensions are separate arguments. |

- [`seq\calloc2`](../../docs/core_catalog/bindings/seq.lm2#L2542)
- [`seq\crand32_from`](../../docs/core_catalog/bindings/seq.lm2#L7397)
- [`seq\crand32_make_uniform`](../../docs/core_catalog/bindings/seq.lm2#L6276)
- [`seq\crand32_real`](../../docs/core_catalog/bindings/seq.lm2#L7438)
- [`seq\crand32_real_r`](../../docs/core_catalog/bindings/seq.lm2#L6868)
- [`seq\crand32_seed`](../../docs/core_catalog/bindings/seq.lm2#L7402)
- [`seq\crand32_seed_r`](../../docs/core_catalog/bindings/seq.lm2#L6857)
- [`seq\crand32_uint`](../../docs/core_catalog/bindings/seq.lm2#L6952)
- [`seq\crand32_uint_r`](../../docs/core_catalog/bindings/seq.lm2#L6873)
- [`seq\crand32_uniform`](../../docs/core_catalog/bindings/seq.lm2#L7128)
- [`seq\crand32_uniform_r`](../../docs/core_catalog/bindings/seq.lm2#L6886)
- [`seq\crand64_from`](../../docs/core_catalog/bindings/seq.lm2#L7413)
- [`seq\crand64_make_uniform`](../../docs/core_catalog/bindings/seq.lm2#L6288)
- [`seq\crand64_normal`](../../docs/core_catalog/bindings/seq.lm2#L7133)
- [`seq\crand64_normal_r`](../../docs/core_catalog/bindings/seq.lm2#L6927)
- [`seq\crand64_real`](../../docs/core_catalog/bindings/seq.lm2#L7440)
- [`seq\crand64_real_r`](../../docs/core_catalog/bindings/seq.lm2#L6909)
- [`seq\crand64_seed`](../../docs/core_catalog/bindings/seq.lm2#L7418)
- [`seq\crand64_seed_r`](../../docs/core_catalog/bindings/seq.lm2#L6898)
- [`seq\crand64_uint`](../../docs/core_catalog/bindings/seq.lm2#L6957)
- [`seq\crand64_uint_r`](../../docs/core_catalog/bindings/seq.lm2#L6914)
- [`seq\crand64_uniform`](../../docs/core_catalog/bindings/seq.lm2#L7138)
- [`seq\crand64_uniform_r`](../../docs/core_catalog/bindings/seq.lm2#L6932)
- [`seq\hmm_Q`](../../docs/core_catalog/bindings/seq.lm2#L3569)
- [`seq\hmm_Q0`](../../docs/core_catalog/bindings/seq.lm2#L3574)
- [`seq\hmm_Viterbi`](../../docs/core_catalog/bindings/seq.lm2#L3538)
- [`seq\hmm_add_expect`](../../docs/core_catalog/bindings/seq.lm2#L3507)
- [`seq\hmm_backward`](../../docs/core_catalog/bindings/seq.lm2#L3543)
- [`seq\hmm_delete_data`](../../docs/core_catalog/bindings/seq.lm2#L3481)
- [`seq\hmm_delete_exp`](../../docs/core_catalog/bindings/seq.lm2#L3496)
- [`seq\hmm_delete_par`](../../docs/core_catalog/bindings/seq.lm2#L3517)
- [`seq\hmm_expect`](../../docs/core_catalog/bindings/seq.lm2#L3548)
- [`seq\hmm_forward`](../../docs/core_catalog/bindings/seq.lm2#L3553)
- [`seq\hmm_lk`](../../docs/core_catalog/bindings/seq.lm2#L3486)
- [`seq\hmm_new_data`](../../docs/core_catalog/bindings/seq.lm2#L2642)
- [`seq\hmm_new_exp`](../../docs/core_catalog/bindings/seq.lm2#L3522)
- [`seq\hmm_new_par`](../../docs/core_catalog/bindings/seq.lm2#L2530)
- [`seq\hmm_post_decode`](../../docs/core_catalog/bindings/seq.lm2#L3558)
- [`seq\hmm_post_state`](../../docs/core_catalog/bindings/seq.lm2#L3088)
- [`seq\hmm_pre_backward`](../../docs/core_catalog/bindings/seq.lm2#L3527)
- [`seq\hmm_simulate`](../../docs/core_catalog/bindings/seq.lm2#L2807)
- [`seq\kr_drand_r`](../../docs/core_catalog/bindings/seq.lm2#L3813)
- [`seq\kr_rand_r`](../../docs/core_catalog/bindings/seq.lm2#L3823)
- [`seq\kr_srand_r`](../../docs/core_catalog/bindings/seq.lm2#L3258)
- [`seq\stbds_rand_seed`](../../docs/core_catalog/bindings/seq.lm2#L6102)

<a id="base-array-access"></a>
## Indexing, slices and broadcasting

| Form | Action |
| --- | --- |
| `array[i]`, `array[i][j]` | Select an element by Array indices. |
| `array[start:stop:step]` | Select a slice with an exclusive stop boundary. |
| `slice .: values` | Assign to a slice with broadcasting. |

In `destination := source`, an Array retains its descriptor while elements are copied into its storage. Broadcasting aligns right-hand axes from the right: each corresponding extent must equal the destination extent or be 1.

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

[Arrays](../LMX_semantics.en.md#arrays) · [Slices](../../docs/spec/TERNARY_AND_SLICES.en.md#slice-values)

[All operator groups](../operators.en.md)

# Sequences

Sequences — the Apache APR, Apache APR-util, Embedded Artistry libc, gb, klib, netCDF, SDL 3, stb and STC libraries.

[All operator groups](../operators.en.md)

Group: `seq`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| klib | [Help](../../docs/core_catalog/bindings/base_klib.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_klib.lm3) | [Catalog](../../docs/core_catalog/catalog/base_klib.lmx) |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_stb.lm3) | [Catalog](../../docs/core_catalog/catalog/base_stb.lmx) |
| STC | [Help](../../docs/core_catalog/bindings/base_stc.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_stc.lm3) | [Catalog](../../docs/core_catalog/catalog/base_stc.lmx) |
| Embedded Artistry libc | [Help](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3) | [Catalog](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx) |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | [Catalog](../../docs/core_catalog/catalog/bundles_extra_gb.lmx) |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_apr.lmx) |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx) |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3) | [Catalog](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx) |

## Standard methods

### Sequence transformations

| Method | Form | Action |
| --- | --- | --- |
| [`seq\filter`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L35) | `filter(items, accepts)` | Keep elements accepted by a predicate in source order and storage profile. |
| [`seq\foldl`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L64) | `foldl(items, seed, step)` | Accumulate from left to right starting with the supplied seed. |
| [`seq\groupBy`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L234) | `groupBy(items, keyOf, sameKey)` | Group elements by keys while preserving group and element order. Defaults: `keyOf` — `0`, `sameKey` — `0`. |
| [`seq\map`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L14) | `map(items, transform)` | Apply a method to each element in order and collect the results. |
| [`seq\scanl`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L139) | `scanl(items, seed, step)` | Return the seed and every intermediate left-to-right accumulation result. |
| [`seq\transpose`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L192) | `transpose(rows)` | Transpose a rectangular Structure of rows. |
| [`seq\traverse`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L166) | `traverse(items, next)` | Collect present Maybe results and stop at the first absence. |
| [`seq\zip`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L89) | `zip(first, second)` | Pair corresponding elements up to the shorter sequence's length. |
| [`seq\zipWith`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L112) | `zipWith(first, second, combine)` | Apply a binary method to corresponding elements of two sequences. |

### Values and continuations

| Method | Form | Action |
| --- | --- | --- |
| [`seq\bind`](../../docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx#L98) (Array) | `bind(input, next)` | Apply a method to elements and concatenate its result sequences by one level. |
| [`seq\list`](../../docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx#L89) | `list(values)` | Create a shallow sequence copy in a reference Array. |

### Search, comparison and retry

| Method | Form | Action |
| --- | --- | --- |
| [`seq\findFirst`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx#L10) | `findFirst(items, accepts)` | Return Maybe containing the first element accepted by the predicate. |

### Sorting and distinct values

| Method | Form | Action |
| --- | --- | --- |
| [`seq\sort`](../../docs/spec/patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx#L16) | `sort(items, compare)` | Create a stably sorted sequence under the supplied comparison. |
| [`seq\unique`](../../docs/spec/patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx#L79) | `unique(items, same)` | Retain first occurrences of distinct values in source order. Defaults: `same` — `0`. |

### Partitioning, accumulation and sets

| Method | Form | Action |
| --- | --- | --- |
| [`seq\adjoin`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L512) | `adjoin(items, value, same)` | Prepend a value to a fresh Array when it is absent from the source. Defaults: `same` — `0`. |
| [`seq\chunks`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L170) | `chunks(items, size, strict)` | Split a sequence into nonoverlapping chunks of the specified size. Defaults: `strict` — `0`. |
| [`seq\collect`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L476) | `collect(next, limit)` | Collect producer values until Stop or the supplied limit. Defaults: `limit` — `-1`. |
| [`seq\cycle`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L411) | `cycle(items, count, rejectNegative)` | Repeat a sequence a specified finite number of times. Defaults: `rejectNegative` — `0`. |
| [`seq\difference`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L552) | `difference(first, second, same)` | Retain unique values from the first source that are absent from the second. Defaults: `same` — `0`. |
| [`seq\drop`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L42) | `drop(items, count)` | Create the suffix after the specified number of elements. |
| [`seq\dropWhile`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L80) | `dropWhile(items, accepts)` | Return the suffix beginning with the first element rejected by the predicate. |
| [`seq\enumerate`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L118) | `enumerate(items, start)` | Pair elements with successive indices starting at the specified number. Defaults: `start` — `0`. |
| [`seq\filterMap`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L293) | `filterMap(items, transform)` | Transform elements to Maybe and collect present values. |
| [`seq\findMap`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L299) | `findMap(items, transform)` | Return the first present Maybe produced by the transform. |
| [`seq\foldr`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L246) | `foldr(items, seed, step)` | Accumulate right to left, passing each element and accumulator to the step. |
| [`seq\groupAdjacent`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L354) | `groupAdjacent(items, keyOf, sameKey)` | Group adjacent elements having the same key. Defaults: `keyOf` — `0`, `sameKey` — `0`. |
| [`seq\includes`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L502) | `includes(items, value, same)` | Check for a value under the selected equality. Defaults: `same` — `0`. |
| [`seq\intersection`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L549) | `intersection(first, second, same)` | Retain unique values from the first source that occur in the second. Defaults: `same` — `0`. |
| [`seq\intersperse`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L184) | `intersperse(items, separator)` | Insert the supplied separator between adjacent elements. |
| [`seq\isSubset`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L565) | `isSubset(first, second, same)` | Check whether every distinct value in the first source occurs in the second. Defaults: `same` — `0`. |
| [`seq\join`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L212) (Array) | `join(parts, separator)` | Join sequence parts with the supplied separator. |
| [`seq\mapAccumL`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L339) | `mapAccumL(items, seed, step)` | Transform elements left to right while passing state between steps. |
| [`seq\mapAccumR`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L342) | `mapAccumR(items, seed, step)` | Transform elements right to left while retaining original output positions. |
| [`seq\mapWhile`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L296) | `mapWhile(items, transform)` | Transform elements to Maybe until the first absent result. |
| [`seq\partition`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L94) | `partition(items, accepts)` | Partition elements stably into two groups according to a predicate. |
| [`seq\replicate`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L393) | `replicate(value, count)` | Create the specified count of a ready value record; references retain their shared target. |
| [`seq\scanr`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L249) | `scanr(items, seed, step)` | Return right-to-left accumulation results, including the seed at the end. |
| [`seq\span`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L84) | `span(items, accepts)` | Obtain an accepted prefix and remaining suffix in one predicate pass. |
| [`seq\splitAt`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L45) | `splitAt(items, count)` | Split a sequence at one validated position and return both parts. |
| [`seq\starmap`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L427) | `starmap(rows, operation)` | Use each row as the argument vector of one method call. |
| [`seq\symmetricDifference`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L555) | `symmetricDifference(first, second, same)` | Collect values present in exactly one of the two sources. Defaults: `same` — `0`. |
| [`seq\take`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L39) | `take(items, count)` | Create a prefix of the requested count clamped to source length. |
| [`seq\takeWhile`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L76) | `takeWhile(items, accepts)` | Take the longest initial segment accepted by the predicate. |
| [`seq\union`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L546) | `union(first, second, same)` | Collect unique values from the first source, then the second. Defaults: `same` — `0`. |
| [`seq\unzip`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L225) | `unzip(pairs)` | Split a sequence of pairs into two sequences. |
| [`seq\windows`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L143) | `windows(items, width, step, partial)` | Obtain windows of the specified width and step; partial permits a final short window. Defaults: `width` — `2`, `step` — `1`, `partial` — `0`. |
| [`seq\zipLongest`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L448) | `zipLongest(first, second, fill)` | Pair sequences up to the longer length, padding missing elements with the supplied value. |

### Value and field processing

| Method | Form | Action |
| --- | --- | --- |
| [`seq\findField`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx#L194) | `findField(source, label, occurrence)` | Return Maybe containing the specified occurrence of a named field. |
| [`seq\getField`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx#L223) | `getField(source, label, occurrence)` | Obtain the specified field occurrence's record; absence raises FxIndex. |
| [`seq\hasField`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx#L215) | `hasField(source, label, occurrence)` | Check whether the specified occurrence of a named field exists. |

### Array filling

| Method | Form | Action |
| --- | --- | --- |
| [`seq\fill`](../../docs/spec/patterns/LMX_Fn_Receivers/src/fill.lmx#L6) | `fill(target, value)` | Write the supplied value to every element of an existing Array, retaining length and identity. |

### Final elements

| Method | Form | Action |
| --- | --- | --- |
| [`seq\last`](../../docs/spec/patterns/LMX_Fn_Receivers/src/last.lmx#L6) | `last(items, count)` | Create an Array of the last min(count, length) elements in their original order. |

### Binary search

| Method | Form | Action |
| --- | --- | --- |
| [`seq\lowerBound`](../../docs/spec/patterns/LMX_Fn_Receivers/src/lowerBound.lmx#L7) | `lowerBound(items, needle, less)` | Use binary search to find the first element for which less(element, needle) is false. |

### Sequence and text profiles

| Method | Form | Action |
| --- | --- | --- |
| [`seq\format`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L53) (profile) | `format(value, profile, arguments)` | Format a value under an explicitly selected profile. `arguments` defaults to the empty group `()`. |
| [`seq\parse`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L63) (profile) | `parse(source, profile, arguments)` | Parse a source under an explicitly selected profile and result contract. `arguments` defaults to the empty group `()`. |
| [`seq\range`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L18) (profile) | `range(start, stop, step, profile)` | Build a range using a profile that defines the Array type, ordering, validation and stepping. |

### Ranges, slices and search

| Method | Form | Action |
| --- | --- | --- |
| [`seq\all`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx#L189) | `all(items, accepts)` | Test elements in order until the first false result. |
| [`seq\any`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx#L167) | `any(items, accepts)` | Test elements in order until the first true result. |
| [`seq\compress`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx#L133) | `compress(source, mask)` | Select elements using a Boolean mask of equal length. |
| [`seq\concat`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx#L84) | `concat(parts)` | Concatenate sequences by one level. |
| [`seq\count`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx#L233) | `count(items, accepts)` | Count elements accepted by the predicate. |
| [`seq\index`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx#L211) | `index(items, accepts)` | Return Maybe containing the first element index accepted by the predicate. |
| [`seq\range`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx#L10) | `range(start, stop, step)` | Build a half-open range with the specified start, stop and step. Defaults: `step` — `1`. |
| [`seq\reverse`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx#L68) | `reverse(source)` | Create a reversed container while retaining reference target addresses. |
| [`seq\slice`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx#L52) | `slice(source, begin, end)` | Create a validated half-open slice retaining the source storage profile. |

### Range updates

| Method | Form | Action |
| --- | --- | --- |
| [`seq\append`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx#L94) | `append(target, values)` | Append values and return the same target. |
| [`seq\deleteAt`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx#L116) | `deleteAt(target, begin, end)` | Delete the specified range and return the same target. |
| [`seq\insert`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx#L106) | `insert(target, position, values)` | Insert values at the specified position and return the same target. |
| [`seq\replaceRange`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx#L14) | `replaceRange(target, begin, end, values)` | Replace a range with overlap-safe handling and return the same target. |
| [`seq\splice`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx#L77) | `splice(target, begin, end, values)` | Replace a range and return removed elements in a fresh shallow container. |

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

- [`seq\SDL_ClearProperty`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4743) — Clear a property from a group of properties.
- [`seq\SDL_CopyProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4779) — Copy a group of properties.
- [`seq\SDL_CreateProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4807) — Create a group of properties.
- [`seq\SDL_DestroyProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4869) — Destroy a group of properties.
- [`seq\SDL_EnumerateProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4912) — Enumerate the properties contained in a group of properties.
- [`seq\SDL_GetBooleanProperty`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5054) — Get a boolean property from a group of properties.
- [`seq\SDL_GetFloatProperty`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5110) — Get a floating point property from a group of properties.
- [`seq\SDL_GetGlobalProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5168) — Get the global SDL properties.
- [`seq\SDL_GetNumberProperty`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5246) — Get a number property from a group of properties.
- [`seq\SDL_GetPointerProperty`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5258) — Get a pointer property from a group of properties.
- [`seq\SDL_GetPropertyType`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5267) — Get the type of a property in a group of properties.
- [`seq\SDL_HasProperty`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5454)
- [`seq\SDL_LockProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5578) — Lock a group of properties.
- [`seq\SDL_UnlockProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6101) — Unlock a group of properties.
- [`seq\apr_array_append`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L255) — Append one array to the end of another, creating a new array in the process.
- [`seq\apr_array_cat`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L256) — Concatenate two arrays together.
- [`seq\apr_array_clear`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L257) — Remove all elements from an array.
- [`seq\apr_array_copy`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L258) — Copy the entire array.
- [`seq\apr_array_copy_hdr`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L259) — Copy the headers of the array, and arrange for the elements to be copied if and only if the code subsequently does a push or arraycat.
- [`seq\apr_array_make`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L260)
- [`seq\apr_array_pop`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L261) — Remove an element from an array (as a first-in, last-out stack).
- [`seq\apr_array_push`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L263) — Add a new element to an array (as a first-in, last-out stack).
- [`seq\apr_is_empty_array`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L460) — Determine if the array is empty (either NULL or having no elements).
- [`seq\apr_is_empty_table`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L461) — Determine if the table is empty (either NULL or having no elements).
- [`seq\apr_table_add`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L770) — Add data to a table, regardless of whether there is another element with the same key.
- [`seq\apr_table_addn`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L771) — Add data to a table, regardless of whether there is another element with the same key.
- [`seq\apr_table_clear`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L772) — Delete all of the elements from a table.
- [`seq\apr_table_clone`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L773) — Create a new table whose contents are deep copied from the given table.
- [`seq\apr_table_compress`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L774) — Eliminate redundant entries in a table by either overwriting or merging duplicates.
- [`seq\apr_table_copy`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L775) — Create a new table and copy another table into it.
- [`seq\apr_table_do`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L776) — Iterate over a table running the provided function once for every element in the table.
- [`seq\apr_table_elts`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L778) — Get the elements from a table.
- [`seq\apr_table_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L779) — Get the value associated with a given key from the table.
- [`seq\apr_table_getm`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L780) — Get values associated with a given key from the table.
- [`seq\apr_table_make`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L781) — Make a new table.
- [`seq\apr_table_merge`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L782) — Add data to a table by merging the value with data that has already been stored.
- [`seq\apr_table_mergen`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L783) — Add data to a table by merging the value with data that has already been stored.
- [`seq\apr_table_overlap`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L784) — Add the entries of table `b` to `a`: merge values with `APR_OVERLAP_TABLES_MERGE`, retain duplicates with `APR_OVERLAP_TABLES_ADD`, otherwise replace values of matching keys.
- [`seq\apr_table_overlay`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L785) — Merge two tables into one new table.
- [`seq\apr_table_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L786) — Add a key/value pair to a table.
- [`seq\apr_table_setn`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L787) — Add a key/value pair to a table.
- [`seq\apr_table_unset`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L788) — Remove data from the table.
- [`seq\apr_table_vdo`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L789) — Iterate over a table running the provided function once for every element in the table.

<a id="purpose-hash"></a>
## Hash tables and sets

- [`seq\SDL_SetBooleanProperty`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5896) — Set a boolean property in a group of properties.
- [`seq\SDL_SetFloatProperty`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5909) — Set a floating point property in a group of properties.
- [`seq\SDL_SetNumberProperty`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5947) — Set an integer property in a group of properties.
- [`seq\SDL_SetPointerProperty`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5949) — Set a pointer property in a group of properties.
- [`seq\SDL_SetPointerPropertyWithCleanup`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5950) — Set a pointer property in a group of properties with a cleanup function that is called when the property is deleted.
- [`seq\SDL_SetStringProperty`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5965) — Set a string property in a group of properties.
- [`seq\apr_bucket_file_set_buf_size`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L188) — Set the size of the read buffer allocated by a FILE bucket (default is APR_BUCKET_BUFF_SIZE) memory-mapping is disabled only)
- [`seq\apr_hash_clear`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L438) — Clear any key/value pairs in the hash table.
- [`seq\apr_hash_copy`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L439) — Make a copy of a hash table
- [`seq\apr_hash_count`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L440) — Get the number of key/value pairs in the hash table.
- [`seq\apr_hash_do`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L441) — Iterate over a hash table running the provided function once for every element in the hash table.
- [`seq\apr_hash_first`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L443) — Start iterating over the entries in a hash table.
- [`seq\apr_hash_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L444) — Look up the value associated with a key in a hash table.
- [`seq\apr_hash_make`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L445) — Create a hash table.
- [`seq\apr_hash_make_custom`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L446) — Create a hash table with a custom hash function
- [`seq\apr_hash_merge`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L447) — Merge two hash tables into one new hash table.
- [`seq\apr_hash_next`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L448) — Continue iterating over the entries in a hash table.
- [`seq\apr_hash_overlay`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L449) — Merge two hash tables into one new hash table.
- [`seq\apr_hash_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L450) — Associate a value with a key in a hash table.
- [`seq\apr_hash_this`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L451) — Get the current entry's details from the iteration state.
- [`seq\apr_hash_this_key`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L452) — Get the current entry's key from the iteration state.
- [`seq\apr_hash_this_key_len`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L453) — Get the current entry's key length from the iteration state.
- [`seq\apr_hash_this_val`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L454) — Get the current entry's value from the iteration state.
- [`seq\apr_hashfunc_default`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L455) — The default hash function.
- [`seq\bgzf_set_cache_size`](../../docs/core_catalog/catalog/base_klib.lmx#L221) — Set the cache size.
- [`seq\c_basehash_n`](../../docs/core_catalog/catalog/base_stc.lmx#L220)
- [`seq\c_hash_n`](../../docs/core_catalog/catalog/base_stc.lmx#L269)
- [`seq\c_hash_str`](../../docs/core_catalog/catalog/base_stc.lmx#L270)
- [`seq\cbits_set_all`](../../docs/core_catalog/catalog/base_stc.lmx#L323)
- [`seq\cbits_set_pattern`](../../docs/core_catalog/catalog/base_stc.lmx#L324)
- [`seq\csview_hash`](../../docs/core_catalog/catalog/base_stc.lmx#L582)
- [`seq\ke_set_default_func`](../../docs/core_catalog/catalog/base_klib.lmx#L314)
- [`seq\ke_set_int`](../../docs/core_catalog/catalog/base_klib.lmx#L315)
- [`seq\ke_set_real`](../../docs/core_catalog/catalog/base_klib.lmx#L316)
- [`seq\ke_set_real_func1`](../../docs/core_catalog/catalog/base_klib.lmx#L317)
- [`seq\ke_set_real_func2`](../../docs/core_catalog/catalog/base_klib.lmx#L318)
- [`seq\ke_set_str`](../../docs/core_catalog/catalog/base_klib.lmx#L319)
- [`seq\kh_hash_bytes`](../../docs/core_catalog/catalog/base_klib.lmx#L352)
- [`seq\kh_hash_str`](../../docs/core_catalog/catalog/base_klib.lmx#L354)
- [`seq\kh_hash_uint32`](../../docs/core_catalog/catalog/base_klib.lmx#L355)
- [`seq\kh_hash_uint64`](../../docs/core_catalog/catalog/base_klib.lmx#L356)
- [`seq\stbds_hash_bytes`](../../docs/core_catalog/catalog/base_stb.lmx#L641)
- [`seq\stbds_hash_string`](../../docs/core_catalog/catalog/base_stb.lmx#L642)
- [`seq\zsview_hash`](../../docs/core_catalog/catalog/base_stc.lmx#L671)

<a id="example-capi_3abbbeae1e474cb4"></a>
### Example: `seq\apr_hash_count`

Count two distinct keys after inserting alpha and beta into a fresh APR hash.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_platform_extra_apr\capi_3abbbeae1e474cb4(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_ht` | An apr_hash_t from a live APR pool, containing distinct keys alpha and beta with nonnull values. |

Conditions of this example:

- Initialize APR and a pool, create a hash, and use APR_HASH_KEY_STRING or the correct explicit key lengths. Keep the key strings and values live.
- APR hash insertion borrows key/value storage; destroying the owner pool releases the hash. A null value means deletion, so the fixture uses nonnull values.

The example check expects: `2`.

[Example and result check](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx)

<a id="purpose-queues"></a>
## Queues, lists and resource pools

- [`seq\apr_bucket_heap_create`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L192) — Create a bucket referring to memory on the heap.
- [`seq\apr_bucket_heap_make`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L193) — Make the bucket passed in a bucket refer to heap data
- [`seq\apr_bucket_pool_create`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L200) — Create a bucket referring to memory allocated from a pool.
- [`seq\apr_bucket_pool_make`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L201) — Make the bucket passed in a bucket refer to pool data
- [`seq\apr_queue_create`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L347) — create a FIFO queue
- [`seq\apr_queue_interrupt_all`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L348) — interrupt all the threads blocking on this queue.
- [`seq\apr_queue_pop`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L349) — pop/get an object from the queue, blocking if the queue is already empty
- [`seq\apr_queue_push`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L350) — push/add an object to the queue, blocking if the queue is already full
- [`seq\apr_queue_size`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L351)
- [`seq\apr_queue_term`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L352) — terminate the queue, sending an interrupt to all the blocking threads
- [`seq\apr_queue_trypop`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L353) — pop/get an object to the queue, returning immediately if the queue is empty
- [`seq\apr_queue_trypush`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L354) — push/add an object to the queue, returning immediately if the queue is full
- [`seq\apr_reslist_acquire`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L379) — Retrieve a resource from the list, creating a new one if necessary.
- [`seq\apr_reslist_acquired_count`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L380)
- [`seq\apr_reslist_cleanup_order_set`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L381) — Set reslist cleanup order.
- [`seq\apr_reslist_create`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L383) — Create a new resource list with the following parameters:
- [`seq\apr_reslist_destroy`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L384) — Destroy the given resource list and all resources controlled by this list.
- [`seq\apr_reslist_invalidate`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L386) — Invalidate a resource in the pool - e.g. a database connection that returns a "lost connection" error and can't be restored.
- [`seq\apr_reslist_maintain`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L387) — Perform routine maintenance on the resource list.
- [`seq\apr_reslist_release`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L388)
- [`seq\apr_reslist_timeout_set`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L389) — Set the timeout the acquire will wait for a free resource when the maximum number of resources is exceeded.
- [`seq\kmp_alloc`](../../docs/core_catalog/catalog/base_klib.lmx#L397)
- [`seq\kmp_destroy`](../../docs/core_catalog/catalog/base_klib.lmx#L399)
- [`seq\kmp_free`](../../docs/core_catalog/catalog/base_klib.lmx#L401)
- [`seq\kmp_init`](../../docs/core_catalog/catalog/base_klib.lmx#L403)
- [`seq\kt_forpool`](../../docs/core_catalog/catalog/base_klib.lmx#L492)
- [`seq\kt_forpool_destroy`](../../docs/core_catalog/catalog/base_klib.lmx#L493)
- [`seq\kt_forpool_init`](../../docs/core_catalog/catalog/base_klib.lmx#L494)
- [`seq\ncproplistadd`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L638)
- [`seq\ncproplistaddbytes`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L639)
- [`seq\ncproplistaddx`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L641)
- [`seq\ncproplistclone`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L642)
- [`seq\ncproplistfree`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L643)
- [`seq\ncproplistget`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L644)
- [`seq\ncproplistith`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L645)
- [`seq\ncproplistnew`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L647)

<a id="purpose-sorting"></a>
## Sorting and search

- [`seq\SDL_bsearch`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6207) — Perform a binary search on a previously sorted array.
- [`seq\SDL_bsearch_r`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6208) — Perform a binary search on a previously sorted array, passing a userdata pointer to the compare function.
- [`seq\SDL_qsort`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6313)
- [`seq\SDL_qsort_r`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6314) — Sort an array, passing a userdata pointer to the compare function.
- [`seq\gb_radix_sort_u16`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L583)
- [`seq\gb_radix_sort_u32`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L584)
- [`seq\gb_radix_sort_u64`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L585)
- [`seq\gb_radix_sort_u8`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L586)
- [`seq\gb_sort`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L617)
- [`seq\kson_by_index`](../../docs/core_catalog/catalog/base_klib.lmx#L478)
- [`seq\kson_by_key`](../../docs/core_catalog/catalog/base_klib.lmx#L479)
- [`seq\kson_by_path`](../../docs/core_catalog/catalog/base_klib.lmx#L480)
- [`seq\kson_destroy`](../../docs/core_catalog/catalog/base_klib.lmx#L481)
- [`seq\kson_format`](../../docs/core_catalog/catalog/base_klib.lmx#L482)
- [`seq\kson_parse`](../../docs/core_catalog/catalog/base_klib.lmx#L484)
- [`seq\lmx_ea_bsearch`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L45)
- [`seq\lmx_ea_heapsort`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L53)
- [`seq\lmx_ea_heapsort_r`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L54)
- [`seq\lmx_ea_qsort`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L93)
- [`seq\lmx_ea_qsort_r`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L94)

<a id="purpose-expressions"></a>
## Expression parsing and conversions

- [`seq\cco_make_timer_sec`](../../docs/core_catalog/catalog/base_stc.lmx#L350)
- [`seq\kbi_DNAcount64`](../../docs/core_catalog/catalog/base_klib.lmx#L284)
- [`seq\kbi_popcount64`](../../docs/core_catalog/catalog/base_klib.lmx#L285)
- [`seq\ke_core_sstq`](../../docs/core_catalog/catalog/base_klib.lmx#L305) — Compute eigenvalues and eigenvectors for a tridiagonal matrix
- [`seq\ke_core_strq`](../../docs/core_catalog/catalog/base_klib.lmx#L306) — Transform a real symmetric matrix to a tridiagonal matrix
- [`seq\ke_destroy`](../../docs/core_catalog/catalog/base_klib.lmx#L307)
- [`seq\ke_eigen_sd`](../../docs/core_catalog/catalog/base_klib.lmx#L308) — Compute eigenvalues/vectors for a dense symmetric matrix
- [`seq\ke_eval`](../../docs/core_catalog/catalog/base_klib.lmx#L309)
- [`seq\ke_eval_int`](../../docs/core_catalog/catalog/base_klib.lmx#L310)
- [`seq\ke_eval_real`](../../docs/core_catalog/catalog/base_klib.lmx#L311)
- [`seq\ke_parse`](../../docs/core_catalog/catalog/base_klib.lmx#L312)
- [`seq\ke_print`](../../docs/core_catalog/catalog/base_klib.lmx#L313)
- [`seq\ke_unset`](../../docs/core_catalog/catalog/base_klib.lmx#L320)
- [`seq\kurl_buflen`](../../docs/core_catalog/catalog/base_klib.lmx#L496)
- [`seq\kurl_close`](../../docs/core_catalog/catalog/base_klib.lmx#L497)
- [`seq\kurl_destroy`](../../docs/core_catalog/catalog/base_klib.lmx#L498)
- [`seq\kurl_dopen`](../../docs/core_catalog/catalog/base_klib.lmx#L499)
- [`seq\kurl_eof`](../../docs/core_catalog/catalog/base_klib.lmx#L500)
- [`seq\kurl_error`](../../docs/core_catalog/catalog/base_klib.lmx#L501)
- [`seq\kurl_fileno`](../../docs/core_catalog/catalog/base_klib.lmx#L502)
- [`seq\kurl_init`](../../docs/core_catalog/catalog/base_klib.lmx#L503)
- [`seq\kurl_open`](../../docs/core_catalog/catalog/base_klib.lmx#L504)
- [`seq\kurl_read`](../../docs/core_catalog/catalog/base_klib.lmx#L505)
- [`seq\kurl_seek`](../../docs/core_catalog/catalog/base_klib.lmx#L506)
- [`seq\kurl_tell`](../../docs/core_catalog/catalog/base_klib.lmx#L507)

<a id="purpose-statistical"></a>
## Random and statistical sequences

- [`seq\calloc2`](../../docs/core_catalog/catalog/base_klib.lmx#L224)
- [`seq\crand32_from`](../../docs/core_catalog/catalog/base_stc.lmx#L379)
- [`seq\crand32_make_uniform`](../../docs/core_catalog/catalog/base_stc.lmx#L380)
- [`seq\crand32_real`](../../docs/core_catalog/catalog/base_stc.lmx#L381)
- [`seq\crand32_real_r`](../../docs/core_catalog/catalog/base_stc.lmx#L382)
- [`seq\crand32_seed`](../../docs/core_catalog/catalog/base_stc.lmx#L383)
- [`seq\crand32_seed_r`](../../docs/core_catalog/catalog/base_stc.lmx#L384)
- [`seq\crand32_uint`](../../docs/core_catalog/catalog/base_stc.lmx#L385)
- [`seq\crand32_uint_r`](../../docs/core_catalog/catalog/base_stc.lmx#L386)
- [`seq\crand32_uniform`](../../docs/core_catalog/catalog/base_stc.lmx#L387)
- [`seq\crand32_uniform_r`](../../docs/core_catalog/catalog/base_stc.lmx#L388)
- [`seq\crand64_from`](../../docs/core_catalog/catalog/base_stc.lmx#L389)
- [`seq\crand64_make_uniform`](../../docs/core_catalog/catalog/base_stc.lmx#L390)
- [`seq\crand64_normal`](../../docs/core_catalog/catalog/base_stc.lmx#L391)
- [`seq\crand64_normal_r`](../../docs/core_catalog/catalog/base_stc.lmx#L392)
- [`seq\crand64_real`](../../docs/core_catalog/catalog/base_stc.lmx#L393)
- [`seq\crand64_real_r`](../../docs/core_catalog/catalog/base_stc.lmx#L394)
- [`seq\crand64_seed`](../../docs/core_catalog/catalog/base_stc.lmx#L395)
- [`seq\crand64_seed_r`](../../docs/core_catalog/catalog/base_stc.lmx#L396)
- [`seq\crand64_uint`](../../docs/core_catalog/catalog/base_stc.lmx#L397)
- [`seq\crand64_uint_r`](../../docs/core_catalog/catalog/base_stc.lmx#L398)
- [`seq\crand64_uniform`](../../docs/core_catalog/catalog/base_stc.lmx#L399)
- [`seq\crand64_uniform_r`](../../docs/core_catalog/catalog/base_stc.lmx#L400)
- [`seq\hmm_Q`](../../docs/core_catalog/catalog/base_klib.lmx#L225)
- [`seq\hmm_Q0`](../../docs/core_catalog/catalog/base_klib.lmx#L226)
- [`seq\hmm_Viterbi`](../../docs/core_catalog/catalog/base_klib.lmx#L227)
- [`seq\hmm_add_expect`](../../docs/core_catalog/catalog/base_klib.lmx#L228)
- [`seq\hmm_backward`](../../docs/core_catalog/catalog/base_klib.lmx#L229)
- [`seq\hmm_delete_data`](../../docs/core_catalog/catalog/base_klib.lmx#L230)
- [`seq\hmm_delete_exp`](../../docs/core_catalog/catalog/base_klib.lmx#L231)
- [`seq\hmm_delete_par`](../../docs/core_catalog/catalog/base_klib.lmx#L232)
- [`seq\hmm_expect`](../../docs/core_catalog/catalog/base_klib.lmx#L233)
- [`seq\hmm_forward`](../../docs/core_catalog/catalog/base_klib.lmx#L234)
- [`seq\hmm_lk`](../../docs/core_catalog/catalog/base_klib.lmx#L235)
- [`seq\hmm_new_data`](../../docs/core_catalog/catalog/base_klib.lmx#L236)
- [`seq\hmm_new_exp`](../../docs/core_catalog/catalog/base_klib.lmx#L237)
- [`seq\hmm_new_par`](../../docs/core_catalog/catalog/base_klib.lmx#L238)
- [`seq\hmm_post_decode`](../../docs/core_catalog/catalog/base_klib.lmx#L239)
- [`seq\hmm_post_state`](../../docs/core_catalog/catalog/base_klib.lmx#L240)
- [`seq\hmm_pre_backward`](../../docs/core_catalog/catalog/base_klib.lmx#L241)
- [`seq\hmm_simulate`](../../docs/core_catalog/catalog/base_klib.lmx#L242)
- [`seq\kr_drand_r`](../../docs/core_catalog/catalog/base_klib.lmx#L432)
- [`seq\kr_rand_r`](../../docs/core_catalog/catalog/base_klib.lmx#L434)
- [`seq\kr_srand_r`](../../docs/core_catalog/catalog/base_klib.lmx#L436)
- [`seq\stbds_rand_seed`](../../docs/core_catalog/catalog/base_stb.lmx#L691)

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

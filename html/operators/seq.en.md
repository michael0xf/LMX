# Sequences

Sequences — the Apache APR, Apache APR-util, Embedded Artistry libc, gb, klib, netCDF, SDL 3, stb and STC libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `seq`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| klib | [Help](../../docs/core_catalog/bindings/base_klib.help.lm2) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L2522) | Containers, hash tables, strings, sorting and numerical utilities. |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lm2) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L5560) | Image loading and processing, fonts, geometry and utility containers. |
| STC | [Help](../../docs/core_catalog/bindings/base_stc.help.lm2) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L5801) | Typed containers, strings, views and regular expressions. |
| Embedded Artistry libc | [Help](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lm2) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L2290) | Strings, memory and portable standard-library operations. |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L2383) | Memory, strings, containers, files and system services. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L12) | Arrays, tables and hash tables associated with APR memory pools. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L841) | Additional APR services: encoding, containers, XML and data access. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L5080) | Typed property tables, sorting and element lookup. |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L4884) | Reading and writing scientific arrays, dimensions, variables and metadata. |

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

- [`seq\ClearProperty`](../../docs/core_catalog/bindings/seq.lm2#L5231)

  Clear a property from a group of properties.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_ClearProperty`](../../docs/core_catalog/bindings/seq.lm2#L5231):**

  ```lm2
  seq\sdl\ClearProperty(input_props input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_properties.c:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-732)

  Source: [SDL_properties.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L497) · [SDL_properties.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L509)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c164360972172d71).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ClearProperty](https://wiki.libsdl.org/SDL3/SDL_ClearProperty) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\CopyProperties`](../../docs/core_catalog/bindings/seq.lm2#L5168)

  Copy a group of properties.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_CopyProperties`](../../docs/core_catalog/bindings/seq.lm2#L5168):**

  ```lm2
  seq\sdl\CopyProperties(input_src input_dst)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_properties.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-251)

  Source: [SDL_properties.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L136) · [SDL_properties.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L155)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_886bf223744e56fb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CopyProperties](https://wiki.libsdl.org/SDL3/SDL_CopyProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\CreateProperties`](../../docs/core_catalog/bindings/seq.lm2#L5503)

  Create a group of properties.

  **Result:** an ID for a new group of properties, or 0 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_CreateProperties`](../../docs/core_catalog/bindings/seq.lm2#L5503):**

  ```lm2
  seq\sdl\CreateProperties()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [SDL_properties.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-156)

  Source: [SDL_properties.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L120) · [SDL_properties.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_904be658aca3f19d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateProperties](https://wiki.libsdl.org/SDL3/SDL_CreateProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\DestroyProperties`](../../docs/core_catalog/bindings/seq.lm2#L5149)

  Destroy a group of properties.

  **Call shape [`SDL_DestroyProperties`](../../docs/core_catalog/bindings/seq.lm2#L5149):**

  ```lm2
  seq\sdl\DestroyProperties(input_props)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_properties.c:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-812)

  Source: [SDL_properties.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L548) · [SDL_properties.h:564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L564)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d714b83cbbedec7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_DestroyProperties](https://wiki.libsdl.org/SDL3/SDL_DestroyProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\EnumerateProperties`](../../docs/core_catalog/bindings/seq.lm2#L5204)

  Enumerate the properties contained in a group of properties.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_EnumerateProperties`](../../docs/core_catalog/bindings/seq.lm2#L5204):**

  ```lm2
  seq\sdl\EnumerateProperties(input_props input_callback input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_properties.c:754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-754)

  Source: [SDL_properties.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L530) · [SDL_properties.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L546)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8190e5286692f2db).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_EnumerateProperties](https://wiki.libsdl.org/SDL3/SDL_EnumerateProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\GetBooleanProperty`](../../docs/core_catalog/bindings/seq.lm2#L5348)

  Get a boolean property from a group of properties.

  **Result:** the value of the property, or `default_value` if it is not set or
  not a boolean property.

  **Call shape [`SDL_GetBooleanProperty`](../../docs/core_catalog/bindings/seq.lm2#L5348):**

  ```lm2
  seq\sdl\GetBooleanProperty(input_props input_name input_default_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_properties.c:688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-688)

  Source: [SDL_properties.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L475) · [SDL_properties.h:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L495)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a6ee594c3da79c2b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetBooleanProperty](https://wiki.libsdl.org/SDL3/SDL_GetBooleanProperty) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\GetFloatProperty`](../../docs/core_catalog/bindings/seq.lm2#L5317)

  Get a floating point property from a group of properties.

  **Result:** the value of the property, or `default_value` if it is not set or
  not a float property.

  **Call shape [`SDL_GetFloatProperty`](../../docs/core_catalog/bindings/seq.lm2#L5317):**

  ```lm2
  seq\sdl\GetFloatProperty(input_props input_name input_default_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_properties.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-644)

  Source: [SDL_properties.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L453) · [SDL_properties.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L473)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_23d0705623d0841a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetFloatProperty](https://wiki.libsdl.org/SDL3/SDL_GetFloatProperty) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\GetGlobalProperties`](../../docs/core_catalog/bindings/seq.lm2#L5510)

  Get the global SDL properties.

  **Result:** a valid property ID on success or 0 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetGlobalProperties`](../../docs/core_catalog/bindings/seq.lm2#L5510):**

  ```lm2
  seq\sdl\GetGlobalProperties()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [SDL_properties.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-142)

  Source: [SDL_properties.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L108) · [SDL_properties.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bef45b345cdc9803).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGlobalProperties](https://wiki.libsdl.org/SDL3/SDL_GetGlobalProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\GetNumberProperty`](../../docs/core_catalog/bindings/seq.lm2#L5255)

  Get a number property from a group of properties.

  **Result:** the value of the property, or `default_value` if it is not set or
  not a number property.

  **Call shape [`SDL_GetNumberProperty`](../../docs/core_catalog/bindings/seq.lm2#L5255):**

  ```lm2
  seq\sdl\GetNumberProperty(input_props input_name input_default_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_properties.c:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-600)

  Source: [SDL_properties.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L431) · [SDL_properties.h:451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L451)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_49639e86b91acb45).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetNumberProperty](https://wiki.libsdl.org/SDL3/SDL_GetNumberProperty) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\GetPointerProperty`](../../docs/core_catalog/bindings/seq.lm2#L5379)

  Get a pointer property from a group of properties.

  **Result:** the value of the property, or `default_value` if it is not set or
  not a pointer property.

  **Call shape [`SDL_GetPointerProperty`](../../docs/core_catalog/bindings/seq.lm2#L5379):**

  ```lm2
  seq\sdl\GetPointerProperty(input_props input_name input_default_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_properties.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-508)

  Source: [SDL_properties.h:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L374) · [SDL_properties.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L405)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_487a4063721ab5d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetPointerProperty](https://wiki.libsdl.org/SDL3/SDL_GetPointerProperty) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\GetPropertyType`](../../docs/core_catalog/bindings/seq.lm2#L5218)

  Get the type of a property in a group of properties.

  **Result:** the type of the property, or SDL_PROPERTY_TYPE_INVALID if it is
  not set.

  **Call shape [`SDL_GetPropertyType`](../../docs/core_catalog/bindings/seq.lm2#L5218):**

  ```lm2
  seq\sdl\GetPropertyType(input_props input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_properties.c:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-479)

  Source: [SDL_properties.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L358) · [SDL_properties.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L372)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e00a8ba6c3d0a9cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetPropertyType](https://wiki.libsdl.org/SDL3/SDL_GetPropertyType) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\HasProperty`](../../docs/core_catalog/bindings/seq.lm2#L5239)

  Return whether a property exists in a group of properties.

  **Result:** true if the property exists, or false if it doesn't.

  **Call shape [`SDL_HasProperty`](../../docs/core_catalog/bindings/seq.lm2#L5239):**

  ```lm2
  seq\sdl\HasProperty(input_props input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_properties.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-474)

  Source: [SDL_properties.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L343) · [SDL_properties.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L356)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_41335ad8b39f8ea0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_HasProperty](https://wiki.libsdl.org/SDL3/SDL_HasProperty) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\LockProperties`](../../docs/core_catalog/bindings/seq.lm2#L5140)

  Lock a group of properties.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_LockProperties`](../../docs/core_catalog/bindings/seq.lm2#L5140):**

  ```lm2
  seq\sdl\LockProperties(input_props)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_properties.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-286)

  Source: [SDL_properties.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L157) · [SDL_properties.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L179)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_adcd3ba84df2fdbb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_LockProperties](https://wiki.libsdl.org/SDL3/SDL_LockProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\UnlockProperties`](../../docs/core_catalog/bindings/seq.lm2#L5155)

  Unlock a group of properties.

  **Call shape [`SDL_UnlockProperties`](../../docs/core_catalog/bindings/seq.lm2#L5155):**

  ```lm2
  seq\sdl\UnlockProperties(input_props)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_properties.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-303)

  Source: [SDL_properties.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L181) · [SDL_properties.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L192)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d75e0e3ad3d4acc5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_UnlockProperties](https://wiki.libsdl.org/SDL3/SDL_UnlockProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\array_append`](../../docs/core_catalog/bindings/seq.lm2#L351)

  Append one array to the end of another, creating a new array in the process.

  **Result:** A new array containing the data from the two arrays passed in.

  **Call shape [`apr_array_append`](../../docs/core_catalog/bindings/seq.lm2#L351):**

  ```lm2
  seq\apr\array_append(input_p input_first input_second)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_tables.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-213)

  Source: [apr_tables.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L199) · [apr_tables.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L206)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_12f730edb47f9831).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\array_cat`](../../docs/core_catalog/bindings/seq.lm2#L165)

  Concatenate two arrays together.

  **Call shape [`apr_array_cat`](../../docs/core_catalog/bindings/seq.lm2#L165):**

  ```lm2
  seq\apr\array_cat(input_dst input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_tables.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-143)

  Source: [apr_tables.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L168) · [apr_tables.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a806ec14dcd21d8c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\array_clear`](../../docs/core_catalog/bindings/seq.lm2#L631)

  Remove all elements from an array. As the underlying storage is allocated from a pool, no memory is freed by this operation, but is available for reuse.

  **Call shape [`apr_array_clear`](../../docs/core_catalog/bindings/seq.lm2#L631):**

  ```lm2
  seq\apr\array_clear(input_arr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_tables.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-93)

  Source: [apr_tables.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L160) · [apr_tables.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L166)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d8495f5f495dc06a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\array_copy`](../../docs/core_catalog/bindings/seq.lm2#L308)

  Copy the entire array. The alternate apr_array_copy_hdr() copies only the header, and arranges for the elements to be copied if (and only if) the code subsequently does a push or arraycat.

  **Result:** An exact copy of the array passed in

  **Call shape [`apr_array_copy`](../../docs/core_catalog/bindings/seq.lm2#L308):**

  ```lm2
  seq\apr\array_copy(input_p input_arr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_tables.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-168)

  Source: [apr_tables.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L177) · [apr_tables.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L186)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_6ce4f2cbf944e471).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\array_copy_hdr`](../../docs/core_catalog/bindings/seq.lm2#L317)

  Copy the headers of the array, and arrange for the elements to be copied if and only if the code subsequently does a push or arraycat. The alternate apr_array_copy() copies the *entire* array.

  **Result:** An exact copy of the array passed in

  **Call shape [`apr_array_copy_hdr`](../../docs/core_catalog/bindings/seq.lm2#L317):**

  ```lm2
  seq\apr\array_copy_hdr(input_p input_arr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_tables.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-199)

  Source: [apr_tables.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L188) · [apr_tables.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L196)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f93fd254360b10e0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\array_make`](../../docs/core_catalog/bindings/seq.lm2#L276)

  Create an array.

  **Result:** The new array

  **Call shape [`apr_array_make`](../../docs/core_catalog/bindings/seq.lm2#L276):**

  ```lm2
  seq\apr\array_make(input_p input_nelts input_elt_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_tables.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-83)

  Source: [apr_tables.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L114) · [apr_tables.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ec8178bedba39003).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\array_pop`](../../docs/core_catalog/bindings/seq.lm2#L613)

  Remove an element from an array (as a first-in, last-out stack). If there are no elements in the array, NULL is returned.

  **Result:** Location of the element in the array.

  **Call shape [`apr_array_pop`](../../docs/core_catalog/bindings/seq.lm2#L613):**

  ```lm2
  seq\apr\array_pop(input_arr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_tables.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-98)

  Source: [apr_tables.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L152) · [apr_tables.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_08bc17debf0c4d3b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\array_push`](../../docs/core_catalog/bindings/seq.lm2#L621)

  Add a new element to an array (as a first-in, last-out stack). If there are no free spots in the array, then this function will allocate new space for the new element.

  **Result:** Location for the new element in the array.

  **Call shape [`apr_array_push`](../../docs/core_catalog/bindings/seq.lm2#L621):**

  ```lm2
  seq\apr\array_push(input_arr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_tables.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-107)

  Source: [apr_tables.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L124) · [apr_tables.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a65f7b06606b0c65).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\is_empty_array`](../../docs/core_catalog/bindings/seq.lm2#L731)

  Determine if the array is empty (either NULL or having no elements).

  **Result:** True if empty, False otherwise

  **Call shape [`apr_is_empty_array`](../../docs/core_catalog/bindings/seq.lm2#L731):**

  ```lm2
  seq\apr\is_empty_array(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_tables.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-78)

  Source: [apr_tables.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L107) · [apr_tables.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_694533da2ba3c66f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\is_empty_table`](../../docs/core_catalog/bindings/seq.lm2#L743)

  Determine if the table is empty (either NULL or having no elements).

  **Result:** True if empty, False otherwise

  **Call shape [`apr_is_empty_table`](../../docs/core_catalog/bindings/seq.lm2#L743):**

  ```lm2
  seq\apr\is_empty_table(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_tables.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-395)

  Source: [apr_tables.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L100) · [apr_tables.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4a9e6d7a999572b9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_add`](../../docs/core_catalog/bindings/seq.lm2#L510)

  Add data to a table, regardless of whether there is another element with the same key. When adding data, this function makes a copy of both the key and the value.

  **Call shape [`apr_table_add`](../../docs/core_catalog/bindings/seq.lm2#L510):**

  ```lm2
  seq\apr\table_add(input_t input_key input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_tables.c:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-790)

  Source: [apr_tables.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L338) · [apr_tables.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L347)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0b186a7aa0028107).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_addn`](../../docs/core_catalog/bindings/seq.lm2#L520)

  Add data to a table, regardless of whether there is another element with the same key. When adding data, this function does not make a copy of the key or the value, so care should be taken to ensure that the values will not change after they have been added.

  **Call shape [`apr_table_addn`](../../docs/core_catalog/bindings/seq.lm2#L520):**

  ```lm2
  seq\apr\table_addn(input_t input_key input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_tables.c:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-810)

  Source: [apr_tables.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L350) · [apr_tables.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L360)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_1d86e2408ff87add).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_clear`](../../docs/core_catalog/bindings/seq.lm2#L719)

  Delete all of the elements from a table.

  **Call shape [`apr_table_clear`](../../docs/core_catalog/bindings/seq.lm2#L719):**

  ```lm2
  seq\apr\table_clear(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_tables.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-465)

  Source: [apr_tables.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L255) · [apr_tables.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L259)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_dc7a9d5abbebe46a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_clone`](../../docs/core_catalog/bindings/seq.lm2#L421)

  Create a new table whose contents are deep copied from the given table. A deep copy operation copies all fields, and makes copies of dynamically allocated memory pointed to by the fields.

  **Result:** A deep copy of the table passed in

  **Call shape [`apr_table_clone`](../../docs/core_catalog/bindings/seq.lm2#L421):**

  ```lm2
  seq\apr\table_clone(input_p input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_tables.c:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-434)

  Source: [apr_tables.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L244) · [apr_tables.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L252)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_baf2ce631863eb23).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_compress`](../../docs/core_catalog/bindings/seq.lm2#L586)

  Eliminate redundant entries in a table by either overwriting or merging duplicates.

  **Call shape [`apr_table_compress`](../../docs/core_catalog/bindings/seq.lm2#L586):**

  ```lm2
  seq\apr\table_compress(input_t input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_tables.c:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-1096)

  Source: [apr_tables.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L488) · [apr_tables.h:499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L499)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c9b8fa503766bb28).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_copy`](../../docs/core_catalog/bindings/seq.lm2#L429)

  Create a new table and copy another table into it.

  **Result:** A copy of the table passed in

  **Call shape [`apr_table_copy`](../../docs/core_catalog/bindings/seq.lm2#L429):**

  ```lm2
  seq\apr\table_copy(input_p input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_tables.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-412)

  Source: [apr_tables.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L234) · [apr_tables.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ff482533b6a62fc5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_do`](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_bd5e5f28cadf9be7)

  Iterate over a table running the provided function once for every element in the table. The varargs array must be a list of zero or more (char *) keys followed by a NULL pointer. If zero keys are given, the `comp` function will be invoked for every element in the table. Otherwise, the function is invoked only for those elements matching the keys specified.

  **Result:** FALSE if one of the comp() iterations returned zero; TRUE if all
  iterations returned non-zero

  **Call form `apr_table_do`:** variadic arguments require a finite typed specialization

  **C implementation:** [apr_tables.c:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-918)

  Source: [apr_tables.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L388) · [apr_tables.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L407)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_bd5e5f28cadf9be7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_elts`](../../docs/core_catalog/bindings/seq.lm2#L754)

  Get the elements from a table.

  **Result:** An array containing the contents of the table

  **Call shape [`apr_table_elts`](../../docs/core_catalog/bindings/seq.lm2#L754):**

  ```lm2
  seq\apr\table_elts(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_tables.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-390)

  Source: [apr_tables.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L93) · [apr_tables.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_23f6e39c03c5bfdf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_get`](../../docs/core_catalog/bindings/seq.lm2#L600)

  Get the value associated with a given key from the table. After this call, the data is still in the table.

  **Result:** The value associated with the key, or NULL if the key does not exist.

  **Call shape [`apr_table_get`](../../docs/core_catalog/bindings/seq.lm2#L600):**

  ```lm2
  seq\apr\table_get(input_t input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_tables.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-471)

  Source: [apr_tables.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L261) · [apr_tables.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L268)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a57c5c75fb227616).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_getm`](../../docs/core_catalog/bindings/seq.lm2#L446)

  Get values associated with a given key from the table. If more than one value exists, return a comma separated list of values. After this call, the data is still in the table.

  **Result:** The value associated with the key, or NULL if the key does not exist.

  **Call shape [`apr_table_getm`](../../docs/core_catalog/bindings/seq.lm2#L446):**

  ```lm2
  seq\apr\table_getm(input_p input_t input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_tables.c:1280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-1280)

  Source: [apr_tables.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L270) · [apr_tables.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L279)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_156197f95e4362cc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_make`](../../docs/core_catalog/bindings/seq.lm2#L260)

  Make a new table.

  **Result:** The new table.

  **Call shape [`apr_table_make`](../../docs/core_catalog/bindings/seq.lm2#L260):**

  ```lm2
  seq\apr\table_make(input_p input_nelts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_tables.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-400)

  Source: [apr_tables.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L225) · [apr_tables.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L232)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_87a7fbc53448997b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_merge`](../../docs/core_catalog/bindings/seq.lm2#L530)

  Add data to a table by merging the value with data that has already been stored. The merging is done by concatenating the two values, separated by the string ", ". If the key is not found, then this function acts like apr_table_add()

  **Call shape [`apr_table_merge`](../../docs/core_catalog/bindings/seq.lm2#L530):**

  ```lm2
  seq\apr\table_merge(input_t input_key input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_tables.c:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-698)

  Source: [apr_tables.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L314) · [apr_tables.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L323)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_01847e0abbc1806d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_mergen`](../../docs/core_catalog/bindings/seq.lm2#L540)

  Add data to a table by merging the value with data that has already been stored. The merging is done by concatenating the two values, separated by the string ", ". If the key is not found, then this function acts like apr_table_addn()

  **Call shape [`apr_table_mergen`](../../docs/core_catalog/bindings/seq.lm2#L540):**

  ```lm2
  seq\apr\table_mergen(input_t input_key input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_tables.c:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-735)

  Source: [apr_tables.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L326) · [apr_tables.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L335)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_97036fed819452a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_overlap`](../../docs/core_catalog/bindings/seq.lm2#L573)

  Conceptually, apr_table_overlap does this:

  **Call shape [`apr_table_overlap`](../../docs/core_catalog/bindings/seq.lm2#L573):**

  ```lm2
  seq\apr\table_overlap(input_a input_b input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_tables.c:1233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-1233)

  Source: [apr_tables.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L456) · [apr_tables.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L485)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b6d9e668c8bd83cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_overlay`](../../docs/core_catalog/bindings/seq.lm2#L462)

  Merge two tables into one new table.

  **Result:** A new table containing all of the data from the two passed in

  **Call shape [`apr_table_overlay`](../../docs/core_catalog/bindings/seq.lm2#L462):**

  ```lm2
  seq\apr\table_overlay(input_p input_overlay input_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_tables.c:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-843)

  Source: [apr_tables.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L363) · [apr_tables.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L370)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3d45fa020f8cf79a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_set`](../../docs/core_catalog/bindings/seq.lm2#L549)

  Add a key/value pair to a table. If another element already exists with the same key, this will overwrite the old data. When adding data, this function makes a copy of both the key and the value.

  **Call shape [`apr_table_set`](../../docs/core_catalog/bindings/seq.lm2#L549):**

  ```lm2
  seq\apr\table_set(input_t input_key input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_tables.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-500)

  Source: [apr_tables.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L282) · [apr_tables.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L291)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_456a6b06fd8aa13f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_setn`](../../docs/core_catalog/bindings/seq.lm2#L558)

  Add a key/value pair to a table. If another element already exists with the same key, this will overwrite the old data.

  **Call shape [`apr_table_setn`](../../docs/core_catalog/bindings/seq.lm2#L558):**

  ```lm2
  seq\apr\table_setn(input_t input_key input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_tables.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-572)

  Source: [apr_tables.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L294) · [apr_tables.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L304)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_9ab1abdeab615ef7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_unset`](../../docs/core_catalog/bindings/seq.lm2#L495)

  Remove data from the table.

  **Call shape [`apr_table_unset`](../../docs/core_catalog/bindings/seq.lm2#L495):**

  ```lm2
  seq\apr\table_unset(input_t input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_tables.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-644)

  Source: [apr_tables.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L307) · [apr_tables.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L312)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_6464c2e6aeb95325).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_vdo`](../../docs/core_catalog/bindings/seq.lm2#L483)

  Iterate over a table running the provided function once for every element in the table. The `vp` varargs parameter must be a list of zero or more (char *) keys followed by a NULL pointer. If zero keys are given, the `comp` function will be invoked for every element in the table. Otherwise, the function is invoked only for those elements matching the keys specified.

  **Result:** FALSE if one of the comp() iterations returned zero; TRUE if all
  iterations returned non-zero

  **Call shape [`apr_table_vdo`](../../docs/core_catalog/bindings/seq.lm2#L483):**

  ```lm2
  seq\apr\table_vdo(input_comp input_rec input_t input_vp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_tables.c:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-961)

  Source: [apr_tables.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L414) · [apr_tables.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L433)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_743bf60dc1c16323).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

<a id="purpose-hash"></a>
## Hash tables and sets

A hash table associates keys with values. APR supports iteration and table merging; SDL setters assign properties and optionally a cleanup callback.

| Arguments | Meaning and use |
| --- | --- |
| `ht`, `props`, `self`, `b` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `name`, `value`, `key`, `ke`, `hi`, `klen`, `len`, `val` | A key/property name, value and fallback for a missing key. In APR hash, klen specifies key length; hi is the current iterator position. |
| `p`, `pool`, `size`, `overlay`, `base`, `hash_func`, `merger`, `cleanup` | Copy/merge source and destination, array dimensions and comparison/merge/cleanup callbacks. Pool controls APR-container lifetime. |

- [`seq\SetBooleanProperty`](../../docs/core_catalog/bindings/seq.lm2#L5363)

  Set a boolean property in a group of properties.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetBooleanProperty`](../../docs/core_catalog/bindings/seq.lm2#L5363):**

  ```lm2
  seq\sdl\SetBooleanProperty(input_props input_name input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_properties.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-463)

  Source: [SDL_properties.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L326) · [SDL_properties.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L341)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d62ff2c14628e7f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetBooleanProperty](https://wiki.libsdl.org/SDL3/SDL_SetBooleanProperty) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\SetFloatProperty`](../../docs/core_catalog/bindings/seq.lm2#L5332)

  Set a floating point property in a group of properties.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetFloatProperty`](../../docs/core_catalog/bindings/seq.lm2#L5332):**

  ```lm2
  seq\sdl\SetFloatProperty(input_props input_name input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_properties.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-452)

  Source: [SDL_properties.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L309) · [SDL_properties.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L324)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f0d57304edf41b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetFloatProperty](https://wiki.libsdl.org/SDL3/SDL_SetFloatProperty) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\SetNumberProperty`](../../docs/core_catalog/bindings/seq.lm2#L5270)

  Set an integer property in a group of properties.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetNumberProperty`](../../docs/core_catalog/bindings/seq.lm2#L5270):**

  ```lm2
  seq\sdl\SetNumberProperty(input_props input_name input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_properties.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-441)

  Source: [SDL_properties.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L292) · [SDL_properties.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L307)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_453eeb780529228d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetNumberProperty](https://wiki.libsdl.org/SDL3/SDL_SetNumberProperty) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\SetPointerProperty`](../../docs/core_catalog/bindings/seq.lm2#L5394)

  Set a pointer property in a group of properties.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetPointerProperty`](../../docs/core_catalog/bindings/seq.lm2#L5394):**

  ```lm2
  seq\sdl\SetPointerProperty(input_props input_name input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_properties.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-381)

  Source: [SDL_properties.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L249) · [SDL_properties.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L270)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4b705258b5d0e42d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetPointerProperty](https://wiki.libsdl.org/SDL3/SDL_SetPointerProperty) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\SetPointerPropertyWithCleanup`](../../docs/core_catalog/bindings/seq.lm2#L5416)

  Set a pointer property in a group of properties with a cleanup function that is called when the property is deleted.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetPointerPropertyWithCleanup`](../../docs/core_catalog/bindings/seq.lm2#L5416):**

  ```lm2
  seq\sdl\SetPointerPropertyWithCleanup(input_props input_name input_value input_cleanup input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_properties.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-355)

  Source: [SDL_properties.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L218) · [SDL_properties.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L247)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e8f06e1bf0c2fd07).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetPointerPropertyWithCleanup](https://wiki.libsdl.org/SDL3/SDL_SetPointerPropertyWithCleanup) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\SetStringProperty`](../../docs/core_catalog/bindings/seq.lm2#L5301)

  Set a string property in a group of properties.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetStringProperty`](../../docs/core_catalog/bindings/seq.lm2#L5301):**

  ```lm2
  seq\sdl\SetStringProperty(input_props input_name input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_properties.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-420)

  Source: [SDL_properties.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L272) · [SDL_properties.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L290)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_46eac1d90749d2e4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetStringProperty](https://wiki.libsdl.org/SDL3/SDL_SetStringProperty) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\bucket_file_set_buf_size`](../../docs/core_catalog/bindings/seq.lm2#L1191)

  Set the size of the read buffer allocated by a FILE bucket (default is `APR_BUCKET_BUFF_SIZE`) memory-mapping is disabled only) Relevant/used only when memory-mapping is disabled (@see apr_bucket_file_enable_mmap)

  **Result:** APR_SUCCESS normally, or an error code if the operation fails

  **Call shape [`apr_bucket_file_set_buf_size`](../../docs/core_catalog/bindings/seq.lm2#L1191):**

  ```lm2
  seq\apr_util\bucket_file_set_buf_size(input_b input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_buckets_file.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_file.c&lang=en#line-199)

  Source: [apr_buckets.h:1582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1582) · [apr_buckets.h:1592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1592)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_58719e0168f97e21).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\hash_clear`](../../docs/core_catalog/bindings/seq.lm2#L697)

  Clear any key/value pairs in the hash table.

  **Call shape [`apr_hash_clear`](../../docs/core_catalog/bindings/seq.lm2#L697):**

  ```lm2
  seq\apr\hash_clear(input_ht)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_hash.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=en#line-407)

  Source: [apr_hash.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L198) · [apr_hash.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L202)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ae0e1cb0f7483546).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_copy`](../../docs/core_catalog/bindings/seq.lm2#L365)

  Make a copy of a hash table Makes a shallow copy

  **Result:** The hash table just created

  **Call shape [`apr_hash_copy`](../../docs/core_catalog/bindings/seq.lm2#L365):**

  ```lm2
  seq\apr\hash_copy(input_pool input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_hash.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=en#line-324)

  Source: [apr_hash.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L89) · [apr_hash.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_8040cde72831c5c5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_count`](../../docs/core_catalog/bindings/seq.lm2#L688)

  Get the number of key/value pairs in the hash table.

  **Result:** The number of key/value pairs in the hash table.

  **Call shape [`apr_hash_count`](../../docs/core_catalog/bindings/seq.lm2#L688):**

  ```lm2
  seq\apr\hash_count(input_ht)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_hash.c:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=en#line-402)

  Source: [apr_hash.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L191) · [apr_hash.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L196)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3abbbeae1e474cb4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_do`](../../docs/core_catalog/bindings/seq.lm2#L182)

  Iterate over a hash table running the provided function once for every element in the hash table. The `comp` function will be invoked for every element in the hash table.

  **Result:** FALSE if one of the comp() iterations returned zero; TRUE if all
  iterations returned non-zero

  **Call shape [`apr_hash_do`](../../docs/core_catalog/bindings/seq.lm2#L182):**

  ```lm2
  seq\apr\hash_do(input_comp input_rec input_ht)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_hash.c:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=en#line-527)

  Source: [apr_hash.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L257) · [apr_hash.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L269)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_72cffc27c1115af5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_first`](../../docs/core_catalog/bindings/seq.lm2#L293)

  Start iterating over the entries in a hash table. There is no restriction on adding or deleting hash entries during an iteration (although the results may be unpredictable unless all you do is delete the current entry) and multiple iterations can be in progress at the same time.

  **Result:** The iteration state

  **Upstream example:**

  ```c
  int sum_values(apr_pool_t *p, apr_hash_t *ht)
  {
      apr_hash_index_t *hi;
      void *val;
      int sum = 0;
      for (hi = apr_hash_first(p, ht); hi; hi = apr_hash_next(hi)) {
          apr_hash_this(hi, NULL, NULL, &val);
          sum += *(int *)val;
      }
      return sum;
  }
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`apr_hash_first`](../../docs/core_catalog/bindings/seq.lm2#L293):**

  ```lm2
  seq\apr\hash_first(input_p input_ht)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_hash.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=en#line-140)

  Source: [apr_hash.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L121) · [apr_hash.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4d92d2fd83c6a60e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_get`](../../docs/core_catalog/bindings/seq.lm2#L215)

  Look up the value associated with a key in a hash table.

  **Result:** Returns NULL if the key is not present.

  **Call shape [`apr_hash_get`](../../docs/core_catalog/bindings/seq.lm2#L215):**

  ```lm2
  seq\apr\hash_get(input_ht input_key input_klen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_hash.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=en#line-362)

  Source: [apr_hash.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L111) · [apr_hash.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ca121922ef57bf4f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_make`](../../docs/core_catalog/bindings/seq.lm2#L709)

  Create a hash table.

  **Result:** The hash table just created

  **Call shape [`apr_hash_make`](../../docs/core_catalog/bindings/seq.lm2#L709):**

  ```lm2
  seq\apr\hash_make(input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_hash.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=en#line-96)

  Source: [apr_hash.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L73) · [apr_hash.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_beac14c3a147531e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_make_custom`](../../docs/core_catalog/bindings/seq.lm2#L246)

  Create a hash table with a custom hash function

  **Result:** The hash table just created

  **Call shape [`apr_hash_make_custom`](../../docs/core_catalog/bindings/seq.lm2#L246):**

  ```lm2
  seq\apr\hash_make_custom(input_pool input_hash_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_hash.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=en#line-114)

  Source: [apr_hash.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L80) · [apr_hash.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f5b411137a6b1ad1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_merge`](../../docs/core_catalog/bindings/seq.lm2#L406)

  Merge two hash tables into one new hash table. If the same key is present in both tables, call the supplied merge function to produce a merged value for the key in the new table. Both hash tables must use the same hash function.

  **Result:** A new hash table containing all of the data from the two passed in

  **Call shape [`apr_hash_merge`](../../docs/core_catalog/bindings/seq.lm2#L406):**

  ```lm2
  seq\apr\hash_merge(input_p input_h1 input_h2 input_merger input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_hash.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=en#line-421)

  Source: [apr_hash.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L217) · [apr_hash.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L231)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_54ec0da7d783f923).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_next`](../../docs/core_catalog/bindings/seq.lm2#L643)

  Continue iterating over the entries in a hash table.

  **Result:** a pointer to the updated iteration state.  NULL if there are no more
  entries.

  **Call shape [`apr_hash_next`](../../docs/core_catalog/bindings/seq.lm2#L643):**

  ```lm2
  seq\apr\hash_next(input_hi)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_hash.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=en#line-127)

  Source: [apr_hash.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L150) · [apr_hash.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L156)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ed19e17ca820ddc0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_overlay`](../../docs/core_catalog/bindings/seq.lm2#L382)

  Merge two hash tables into one new hash table. The values of the overlay hash override the values of the base if both have the same key. Both hash tables must use the same hash function.

  **Result:** A new hash table containing all of the data from the two passed in

  **Call shape [`apr_hash_overlay`](../../docs/core_catalog/bindings/seq.lm2#L382):**

  ```lm2
  seq\apr\hash_overlay(input_p input_overlay input_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_hash.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=en#line-414)

  Source: [apr_hash.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L204) · [apr_hash.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L213)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f9f4864d3b10d2f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_set`](../../docs/core_catalog/bindings/seq.lm2#L232)

  Associate a value with a key in a hash table. If the value is NULL the hash entry is deleted. The key is stored as is, and so must have a lifetime at least as long as the hash table's pool.

  **Call shape [`apr_hash_set`](../../docs/core_catalog/bindings/seq.lm2#L232):**

  ```lm2
  seq\apr\hash_set(input_ht input_key input_klen input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_hash.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=en#line-374)

  Source: [apr_hash.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L99) · [apr_hash.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_7b5b408b917fc627).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_this`](../../docs/core_catalog/bindings/seq.lm2#L199)

  Get the current entry's details from the iteration state. The return pointers should point to a variable that will be set to the corresponding data, or they may be NULL if the data isn't interesting.

  **Call shape [`apr_hash_this`](../../docs/core_catalog/bindings/seq.lm2#L199):**

  ```lm2
  seq\apr\hash_this(input_hi input_key input_klen input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_hash.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=en#line-155)

  Source: [apr_hash.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L158) · [apr_hash.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L167)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_169e0646294fbf4d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_this_key`](../../docs/core_catalog/bindings/seq.lm2#L665)

  Get the current entry's key from the iteration state.

  **Result:** The pointer to the key

  **Call shape [`apr_hash_this_key`](../../docs/core_catalog/bindings/seq.lm2#L665):**

  ```lm2
  seq\apr\hash_this_key(input_hi)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_hash.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=en#line-165)

  Source: [apr_hash.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L170) · [apr_hash.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_45b03df6b0cd8b54).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_this_key_len`](../../docs/core_catalog/bindings/seq.lm2#L654)

  Get the current entry's key length from the iteration state.

  **Result:** The key length

  **Call shape [`apr_hash_this_key_len`](../../docs/core_catalog/bindings/seq.lm2#L654):**

  ```lm2
  seq\apr\hash_this_key_len(input_hi)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_hash.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=en#line-173)

  Source: [apr_hash.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L177) · [apr_hash.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L182)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_7c0ae68a74e0cf63).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_this_val`](../../docs/core_catalog/bindings/seq.lm2#L676)

  Get the current entry's value from the iteration state.

  **Result:** The pointer to the value

  **Call shape [`apr_hash_this_val`](../../docs/core_catalog/bindings/seq.lm2#L676):**

  ```lm2
  seq\apr\hash_this_val(input_hi)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_hash.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=en#line-181)

  Source: [apr_hash.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L184) · [apr_hash.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L189)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_e08e2974b22f92b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hashfunc_default`](../../docs/core_catalog/bindings/seq.lm2#L153)

  The default hash function.

  **Call shape [`apr_hashfunc_default`](../../docs/core_catalog/bindings/seq.lm2#L153):**

  ```lm2
  seq\apr\hashfunc_default(input_key input_klen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_hash.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=en#line-270)

  Source: [apr_hash.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L67) · [apr_hash.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d934674398779f9b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\bgzf_set_cache_size`](../../docs/core_catalog/bindings/seq.lm2#L3545)

  Set the cache size. Only effective when compiled with -DBGZF_CACHE.

  **Call shape [`bgzf_set_cache_size`](../../docs/core_catalog/bindings/seq.lm2#L3545):**

  ```lm2
  seq\klib\bgzf_set_cache_size(input_fp input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bgzf.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-455)

  Source: [bgzf.h:157](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L157) · [bgzf.h:163](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L163)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_c133e6ae9c5c5404).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: bgzf_set_cache_size](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L163)

- [`seq\c_basehash_n`](../../docs/core_catalog/bindings/seq.lm2#L6363)

  General functions

  **Call shape [`c_basehash_n`](../../docs/core_catalog/bindings/seq.lm2#L6363):**

  ```lm2
  seq\stc\c_basehash_n(input_key input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [common.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=en#line-240)

  Source: [common.h:238](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/common.h#L238) · [common.h:240](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/common.h#L240)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_38783cc945abaa7f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\c_hash_n`](../../docs/core_catalog/bindings/seq.lm2#L6369)

  **Call shape [`c_hash_n`](../../docs/core_catalog/bindings/seq.lm2#L6369):**

  ```lm2
  seq\stc\c_hash_n(input_key input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [common.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=en#line-254)

  Source: [common.h:254](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/common.h#L254)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_51fdf6d81b52c5ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\c_hash_str`](../../docs/core_catalog/bindings/seq.lm2#L5890)

  **Call shape [`c_hash_str`](../../docs/core_catalog/bindings/seq.lm2#L5890):**

  ```lm2
  seq\stc\c_hash_str(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [common.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=en#line-263)

  Source: [common.h:263](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/common.h#L263)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_df58763885a12638).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cbits_set_all`](../../docs/core_catalog/bindings/seq.lm2#L6579)

  **Call shape [`cbits_set_all`](../../docs/core_catalog/bindings/seq.lm2#L6579):**

  ```lm2
  seq\stc\cbits_set_all(input_self input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbits.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-251)

  Source: [cbits.h:200](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L200)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_fdef4e120a886653).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cbits_set_pattern`](../../docs/core_catalog/bindings/seq.lm2#L6590)

  **Call shape [`cbits_set_pattern`](../../docs/core_catalog/bindings/seq.lm2#L6590):**

  ```lm2
  seq\stc\cbits_set_pattern(input_self input_pattern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbits.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-254)

  Source: [cbits.h:201](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L201)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_15f6c44e5086d162).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\csview_hash`](../../docs/core_catalog/bindings/seq.lm2#L7173)

  **Call shape [`csview_hash`](../../docs/core_catalog/bindings/seq.lm2#L7173):**

  ```lm2
  seq\stc\csview_hash(input_self)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [csview.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-58)

  Source: [csview.h:58](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_9ca189933ffa8260).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_hash](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L58)

- [`seq\ke_set_default_func`](../../docs/core_catalog/bindings/seq.lm2#L4473)

  set default math functions

  **Call shape [`ke_set_default_func`](../../docs/core_catalog/bindings/seq.lm2#L4473):**

  ```lm2
  seq\klib\ke_set_default_func(input_ke)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kexpr.c:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-494)

  Source: [kexpr.h:50](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L50) · [kexpr.h:51](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_c079b72b7b7175ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_set_int`](../../docs/core_catalog/bindings/seq.lm2#L3983)

  set a variable to integer value and return the occurrence of the variable

  **Call shape [`ke_set_int`](../../docs/core_catalog/bindings/seq.lm2#L3983):**

  ```lm2
  seq\klib\ke_set_int(input_ke input_var input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kexpr.c:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-432)

  Source: [kexpr.h:37](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L37) · [kexpr.h:38](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_c7f2bd29dd19f81a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_set_real`](../../docs/core_catalog/bindings/seq.lm2#L3968)

  set a variable to real value and return the occurrence of the variable

  **Call shape [`ke_set_real`](../../docs/core_catalog/bindings/seq.lm2#L3968):**

  ```lm2
  seq\klib\ke_set_real(input_ke input_var input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kexpr.c:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-444)

  Source: [kexpr.h:40](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L40) · [kexpr.h:41](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_2152d7fcafceb936).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_set_real_func1`](../../docs/core_catalog/bindings/seq.lm2#L3998)

  set a user-defined function

  **Call shape [`ke_set_real_func1`](../../docs/core_catalog/bindings/seq.lm2#L3998):**

  ```lm2
  seq\klib\ke_set_real_func1(input_ke input_name input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kexpr.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-472)

  Source: [kexpr.h:46](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L46) · [kexpr.h:47](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_d01f5fe0eed0132d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_set_real_func2`](../../docs/core_catalog/bindings/seq.lm2#L4012)

  **Call shape [`ke_set_real_func2`](../../docs/core_catalog/bindings/seq.lm2#L4012):**

  ```lm2
  seq\klib\ke_set_real_func2(input_ke input_name input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kexpr.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-483)

  Source: [kexpr.h:48](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_17fe4aa4dcc1f7e2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_set_str`](../../docs/core_catalog/bindings/seq.lm2#L3953)

  set a variable to string value and return the occurrence of the variable

  **Call shape [`ke_set_str`](../../docs/core_catalog/bindings/seq.lm2#L3953):**

  ```lm2
  seq\klib\ke_set_str(input_ke input_var input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kexpr.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-456)

  Source: [kexpr.h:43](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L43) · [kexpr.h:44](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_2801ef6b87b2af61).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kh_hash_bytes`](../../docs/core_catalog/bindings/seq.lm2#L3346)

  **Call shape [`kh_hash_bytes`](../../docs/core_catalog/bindings/seq.lm2#L3346):**

  ```lm2
  seq\klib\kh_hash_bytes(input_len input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [khashl.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhashl.h&lang=en#line-474)

  Source: [khashl.h:474](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khashl.h#L474)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_c84aa7525d610f03).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kh_hash_str`](../../docs/core_catalog/bindings/seq.lm2#L2891)

  **Call shape [`kh_hash_str`](../../docs/core_catalog/bindings/seq.lm2#L2891):**

  ```lm2
  seq\klib\kh_hash_str(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [khashl.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhashl.h&lang=en#line-466)

  Source: [khashl.h:466](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khashl.h#L466)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_fb4d44cf84051e59).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kh_hash_uint32`](../../docs/core_catalog/bindings/seq.lm2#L2942)

  *********************************** Common hash and equality functions * ************************************

  **Call shape [`kh_hash_uint32`](../../docs/core_catalog/bindings/seq.lm2#L2942):**

  ```lm2
  seq\klib\kh_hash_uint32(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [khashl.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhashl.h&lang=en#line-448)

  Source: [khashl.h:440](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khashl.h#L440) · [khashl.h:448](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khashl.h#L448)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_595e61d227a3a7d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kh_hash_uint64`](../../docs/core_catalog/bindings/seq.lm2#L2921)

  **Call shape [`kh_hash_uint64`](../../docs/core_catalog/bindings/seq.lm2#L2921):**

  ```lm2
  seq\klib\kh_hash_uint64(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [khashl.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhashl.h&lang=en#line-457)

  Source: [khashl.h:457](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khashl.h#L457)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_59fb101745a9a391).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\stbds_hash_bytes`](../../docs/core_catalog/bindings/seq.lm2#L5668)

  these are the hash functions used internally if you want to test them or use them for other purposes

  **Call shape [`stbds_hash_bytes`](../../docs/core_catalog/bindings/seq.lm2#L5668):**

  ```lm2
  seq\stb\stbds_hash_bytes(input_p input_len input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_ds.h:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1173)

  Source: [stb_ds.h:517](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L517) · [stb_ds.h:518](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L518)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_6211526ca91c9657).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`seq\stbds_hash_string`](../../docs/core_catalog/bindings/seq.lm2#L5697)

  **Call shape [`stbds_hash_string`](../../docs/core_catalog/bindings/seq.lm2#L5697):**

  ```lm2
  seq\stb\stbds_hash_string(input_str input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_ds.h:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1072)

  Source: [stb_ds.h:519](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L519)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_bcca1658f75dc7f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`seq\zsview_hash`](../../docs/core_catalog/bindings/seq.lm2#L7219)

  ---- Container helper functions ----

  **Call shape [`zsview_hash`](../../docs/core_catalog/bindings/seq.lm2#L7219):**

  ```lm2
  seq\stc\zsview_hash(input_self)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [zsview.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-141)

  Source: [zsview.h:139](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L139) · [zsview.h:141](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_1eadc6a5e8253623).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: zsview_hash](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L141)

<a id="example-capi_3abbbeae1e474cb4"></a>
### Call template: `seq\hash_count`

Count two distinct keys after inserting alpha and beta into a fresh APR hash.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @seq\apr\apr_hash_t: ht
        return: uint
        run:
            return: seq\hash_count(ht)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `ht` | An apr_hash_t from a live APR pool, containing distinct keys alpha and beta with nonnull values. |

Conditions of this example:

- Initialize APR and a pool, create a hash, and use APR_HASH_KEY_STRING or the correct explicit key lengths. Keep the key strings and values live.
- APR hash insertion borrows key/value storage; destroying the owner pool releases the hash. A null value means deletion, so the fixture uses nonnull values.

The check expects the native result: `2`.

[LMX example](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2#L48) · [LMX test](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2#L61)

Test execution status: `NOT_RUN`.

<a id="purpose-queues"></a>
## Queues, lists and resource pools

A queue transfers elements between producers and consumers. Blocking and try operations differ in waiting behavior; bucket objects separately describe memory or stream-data blocks.

| Arguments | Meaning and use |
| --- | --- |
| `reslist`, `queue`, `plist`, `list`, `b`, `a` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `data`, `resource`, `pool`, `free_func`, `datap`, `queue_capacity`, `min`, `smax` | The transferred item/resource, queue/pool capacity and wait time. Con/de creates and destroys a resource using params. |
| `buf`, `key`, `mp`, `nbyte`, `length`, `size`, `sizep`, `p` | A buffer/memory pool with its size, list key/value or clone source item. Sizep/keyp/valuep receive the corresponding container item information. |

- [`seq\bucket_heap_create`](../../docs/core_catalog/bindings/seq.lm2#L1093)

  Create a bucket referring to memory on the heap. If the caller asks for the data to be copied, this function always allocates 4K of memory so that more data can be added to the bucket without requiring another allocation. Therefore not all the data may be put into the bucket. If copying is not requested then the bucket takes over responsibility for free()ing the memory.

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_heap_create`](../../docs/core_catalog/bindings/seq.lm2#L1093):**

  ```lm2
  seq\apr_util\bucket_heap_create(input_buf input_nbyte input_free_func input_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_buckets_heap.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_heap.c&lang=en#line-76)

  Source: [apr_buckets.h:1416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1416) · [apr_buckets.h:1430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1430)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_bb4b1b2cbd3241ef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_heap_make`](../../docs/core_catalog/bindings/seq.lm2#L1520)

  Make the bucket passed in a bucket refer to heap data

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_heap_make`](../../docs/core_catalog/bindings/seq.lm2#L1520):**

  ```lm2
  seq\apr_util\bucket_heap_make(input_b input_buf input_nbyte input_free_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_buckets_heap.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_heap.c&lang=en#line-43)

  Source: [apr_buckets.h:1434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1434) · [apr_buckets.h:1443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1443)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_28aed4ba2b764747).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_pool_create`](../../docs/core_catalog/bindings/seq.lm2#L1136)

  Create a bucket referring to memory allocated from a pool.

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_pool_create`](../../docs/core_catalog/bindings/seq.lm2#L1136):**

  ```lm2
  seq\apr_util\bucket_pool_create(input_buf input_length input_pool input_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_buckets_pool.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_pool.c&lang=en#line-122)

  Source: [apr_buckets.h:1447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1447) · [apr_buckets.h:1456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1456)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_5238a5162854a807).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_pool_make`](../../docs/core_catalog/bindings/seq.lm2#L1538)

  Make the bucket passed in a bucket refer to pool data

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_pool_make`](../../docs/core_catalog/bindings/seq.lm2#L1538):**

  ```lm2
  seq\apr_util\bucket_pool_make(input_b input_buf input_length input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_buckets_pool.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_pool.c&lang=en#line-93)

  Source: [apr_buckets.h:1461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1461) · [apr_buckets.h:1469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1469)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_5d399f3896f3f0c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\queue_create`](../../docs/core_catalog/bindings/seq.lm2#L1911)

  create a FIFO queue

  **Call shape [`apr_queue_create`](../../docs/core_catalog/bindings/seq.lm2#L1911):**

  ```lm2
  seq\apr_util\queue_create(input_queue input_queue_capacity input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_queue.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=en#line-101)

  Source: [apr_queue.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L49) · [apr_queue.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_878aec08cbfda9c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\queue_interrupt_all`](../../docs/core_catalog/bindings/seq.lm2#L2093)

  interrupt all the threads blocking on this queue.

  **Call shape [`apr_queue_interrupt_all`](../../docs/core_catalog/bindings/seq.lm2#L2093):**

  ```lm2
  seq\apr_util\queue_interrupt_all(input_queue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_queue.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=en#line-362)

  Source: [apr_queue.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L115) · [apr_queue.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L120)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_ccd478834ba21042).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\queue_pop`](../../docs/core_catalog/bindings/seq.lm2#L1811)

  pop/get an object from the queue, blocking if the queue is already empty

  **Result:** APR_EINTR the blocking was interrupted (try again)
  APR_EOF if the queue has been terminated
  APR_SUCCESS on a successful pop

  **Call shape [`apr_queue_pop`](../../docs/core_catalog/bindings/seq.lm2#L1811):**

  ```lm2
  seq\apr_util\queue_pop(input_queue input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_queue.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=en#line-261)

  Source: [apr_queue.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L70) · [apr_queue.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_cdbe1f6b87177fbf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\queue_push`](../../docs/core_catalog/bindings/seq.lm2#L1787)

  push/add an object to the queue, blocking if the queue is already full

  **Result:** APR_EINTR the blocking was interrupted (try again)
  APR_EOF the queue has been terminated
  APR_SUCCESS on a successful push

  **Call shape [`apr_queue_push`](../../docs/core_catalog/bindings/seq.lm2#L1787):**

  ```lm2
  seq\apr_util\queue_push(input_queue input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_queue.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=en#line-148)

  Source: [apr_queue.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L59) · [apr_queue.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_1b945eb1c646749e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\queue_size`](../../docs/core_catalog/bindings/seq.lm2#L2110)

  returns the size of the queue.

  **Result:** the size of the queue

  **Call shape [`apr_queue_size`](../../docs/core_catalog/bindings/seq.lm2#L2110):**

  ```lm2
  seq\apr_util\queue_size(input_queue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_queue.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=en#line-251)

  Source: [apr_queue.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L105) · [apr_queue.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_abec617f584ee888).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\queue_term`](../../docs/core_catalog/bindings/seq.lm2#L2099)

  terminate the queue, sending an interrupt to all the blocking threads

  **Call shape [`apr_queue_term`](../../docs/core_catalog/bindings/seq.lm2#L2099):**

  ```lm2
  seq\apr_util\queue_term(input_queue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_queue.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=en#line-379)

  Source: [apr_queue.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L122) · [apr_queue.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_ac23af31f64b6cf7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\queue_trypop`](../../docs/core_catalog/bindings/seq.lm2#L1820)

  pop/get an object to the queue, returning immediately if the queue is empty

  **Result:** APR_EINTR the blocking operation was interrupted (try again)
  APR_EAGAIN the queue is empty
  APR_EOF the queue has been terminated
  APR_SUCCESS on a successful pop

  **Call shape [`apr_queue_trypop`](../../docs/core_catalog/bindings/seq.lm2#L1820):**

  ```lm2
  seq\apr_util\queue_trypop(input_queue input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_queue.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=en#line-325)

  Source: [apr_queue.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L93) · [apr_queue.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_6a50a9805998f358).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\queue_trypush`](../../docs/core_catalog/bindings/seq.lm2#L1796)

  push/add an object to the queue, returning immediately if the queue is full

  **Result:** APR_EINTR the blocking operation was interrupted (try again)
  APR_EAGAIN the queue is full
  APR_EOF the queue has been terminated
  APR_SUCCESS on a successful push

  **Call shape [`apr_queue_trypush`](../../docs/core_catalog/bindings/seq.lm2#L1796):**

  ```lm2
  seq\apr_util\queue_trypush(input_queue input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_queue.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=en#line-211)

  Source: [apr_queue.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L81) · [apr_queue.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_1db793b2cc6401a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\reslist_acquire`](../../docs/core_catalog/bindings/seq.lm2#L1882)

  Retrieve a resource from the list, creating a new one if necessary. If we have met our maximum number of resources, we will block until one becomes available.

  **Call shape [`apr_reslist_acquire`](../../docs/core_catalog/bindings/seq.lm2#L1882):**

  ```lm2
  seq\apr_util\reslist_acquire(input_reslist input_resource)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_reslist.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=en#line-330)

  Source: [apr_reslist.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L110) · [apr_reslist.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_7721f189dbafa6bc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\reslist_acquired_count`](../../docs/core_catalog/bindings/seq.lm2#L2141)

  Return the number of outstanding resources.

  **Call shape [`apr_reslist_acquired_count`](../../docs/core_catalog/bindings/seq.lm2#L2141):**

  ```lm2
  seq\apr_util\reslist_acquired_count(input_reslist)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_reslist.c:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=en#line-439)

  Source: [apr_reslist.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L138) · [apr_reslist.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_4d40a2e59ee3ad70).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\reslist_cleanup_order_set`](../../docs/core_catalog/bindings/seq.lm2#L1847)

  Set reslist cleanup order. If APR_RESLIST_CLEANUP_FIRST is used the destructors will be called before child pools of the pool used to create the reslist are destroyed. This allows to explicitly destroy the child pools inside reslist destructors.

  **Call shape [`apr_reslist_cleanup_order_set`](../../docs/core_catalog/bindings/seq.lm2#L1847):**

  ```lm2
  seq\apr_util\reslist_cleanup_order_set(input_reslist input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_reslist.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=en#line-470)

  Source: [apr_reslist.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L161) · [apr_reslist.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_0c984ed69b916d02).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\reslist_create`](../../docs/core_catalog/bindings/seq.lm2#L1943)

  Create a new resource list with the following parameters: If APR has been compiled without thread support, hmax will be automatically set to 1 and values of min and smax will be forced to 1 for any non-zero value.

  **Call shape [`apr_reslist_create`](../../docs/core_catalog/bindings/seq.lm2#L1943):**

  ```lm2
  seq\apr_util\reslist_create(input_reslist input_min input_smax input_hmax input_ttl input_con input_de input_params input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_reslist.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=en#line-255)

  Source: [apr_reslist.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L66) · [apr_reslist.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_ae5ebb2e4509d7b5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\reslist_destroy`](../../docs/core_catalog/bindings/seq.lm2#L2124)

  Destroy the given resource list and all resources controlled by this list. FIXME: Should this block until all resources become available, or maybe just destroy all the free ones, or maybe destroy them even though they might be in use by something else? Currently it will abort if there are resources that haven't been released, so there is an assumption that all resources have been released to the list before calling this function.

  **Call shape [`apr_reslist_destroy`](../../docs/core_catalog/bindings/seq.lm2#L2124):**

  ```lm2
  seq\apr_util\reslist_destroy(input_reslist)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_reslist.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=en#line-325)

  Source: [apr_reslist.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L97) · [apr_reslist.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_d49dd64f5abbecab).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\reslist_invalidate`](../../docs/core_catalog/bindings/seq.lm2#L1861)

  Invalidate a resource in the pool - e.g. a database connection that returns a "lost connection" error and can't be restored. Use this instead of apr_reslist_release if the resource is bad.

  **Call shape [`apr_reslist_invalidate`](../../docs/core_catalog/bindings/seq.lm2#L1861):**

  ```lm2
  seq\apr_util\reslist_invalidate(input_reslist input_resource)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_reslist.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=en#line-454)

  Source: [apr_reslist.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L144) · [apr_reslist.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_6a292ae0fc583572).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\reslist_maintain`](../../docs/core_catalog/bindings/seq.lm2#L2131)

  Perform routine maintenance on the resource list. This call may instantiate new resources or expire old resources.

  **Call shape [`apr_reslist_maintain`](../../docs/core_catalog/bindings/seq.lm2#L2131):**

  ```lm2
  seq\apr_util\reslist_maintain(input_reslist)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_reslist.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=en#line-178)

  Source: [apr_reslist.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L154) · [apr_reslist.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_07e13cec6174dec1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\reslist_release`](../../docs/core_catalog/bindings/seq.lm2#L1868)

  Return a resource back to the list of available resources.

  **Call shape [`apr_reslist_release`](../../docs/core_catalog/bindings/seq.lm2#L1868):**

  ```lm2
  seq\apr_util\reslist_release(input_reslist input_resource)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_reslist.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=en#line-414)

  Source: [apr_reslist.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L121) · [apr_reslist.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_0c913bd736cb83e6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\reslist_timeout_set`](../../docs/core_catalog/bindings/seq.lm2#L1832)

  Set the timeout the acquire will wait for a free resource when the maximum number of resources is exceeded.

  **Call shape [`apr_reslist_timeout_set`](../../docs/core_catalog/bindings/seq.lm2#L1832):**

  ```lm2
  seq\apr_util\reslist_timeout_set(input_reslist input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_reslist.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=en#line-433)

  Source: [apr_reslist.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L129) · [apr_reslist.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_5fe60ccf3a413a16).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\kmp_alloc`](../../docs/core_catalog/bindings/seq.lm2#L4294)

  **Call shape [`kmp_alloc`](../../docs/core_catalog/bindings/seq.lm2#L4294):**

  ```lm2
  seq\klib\kmp_alloc(input_mp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kmempool.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmempool.c&lang=en#line-51)

  Source: [kmempool.h:10](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmempool.h#L10)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_6443aff1768f9e84).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kmp_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4312)

  **Call shape [`kmp_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4312):**

  ```lm2
  seq\klib\kmp_destroy(input_mp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kmempool.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmempool.c&lang=en#line-42)

  Source: [kmempool.h:9](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmempool.h#L9)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_e8c7a248698c2b49).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kmp_free`](../../docs/core_catalog/bindings/seq.lm2#L4304)

  **Call shape [`kmp_free`](../../docs/core_catalog/bindings/seq.lm2#L4304):**

  ```lm2
  seq\klib\kmp_free(input_mp input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kmempool.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmempool.c&lang=en#line-65)

  Source: [kmempool.h:11](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmempool.h#L11)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_e12d0dc607dc2dd2).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kmp_init`](../../docs/core_catalog/bindings/seq.lm2#L4586)

  **Call shape [`kmp_init`](../../docs/core_catalog/bindings/seq.lm2#L4586):**

  ```lm2
  seq\klib\kmp_init(input_sz)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kmempool.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmempool.c&lang=en#line-37)

  Source: [kmempool.h:8](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmempool.h#L8)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_ac11ad4c97cc8455).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kt_forpool`](../../docs/core_catalog/bindings/seq.lm2#L3621)

  **Call shape [`kt_forpool`](../../docs/core_catalog/bindings/seq.lm2#L3621):**

  ```lm2
  seq\klib\kt_forpool(input__fp input_func input_data input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kthread.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.c&lang=en#line-158)

  Source: [kthread.h:13](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kthread.h#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_78ce89e770030eef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kt_forpool_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4233)

  **Call shape [`kt_forpool_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4233):**

  ```lm2
  seq\klib\kt_forpool_destroy(input__fp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kthread.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.c&lang=en#line-145)

  Source: [kthread.h:12](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kthread.h#L12)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_747c463067d38bd6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kt_forpool_init`](../../docs/core_catalog/bindings/seq.lm2#L2821)

  **Call shape [`kt_forpool_init`](../../docs/core_catalog/bindings/seq.lm2#L2821):**

  ```lm2
  seq\klib\kt_forpool_init(input_n_threads)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kthread.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.c&lang=en#line-126)

  Source: [kthread.h:11](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kthread.h#L11)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_070b45324d58ab3a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ncproplistadd`](../../docs/core_catalog/bindings/seq.lm2#L4984)

  Insert properties

  **Result:** >= 0 if succeed, < 0 if fail

  **Call shape [`ncproplistadd`](../../docs/core_catalog/bindings/seq.lm2#L4984):**

  ```lm2
  seq\netcdf\ncproplistadd(input_plist input_key input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ncproplist.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=en#line-142)

  Source: [ncproplist.c:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncproplist.c#L134) · [ncproplist.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_131c08cf61302f81).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`seq\ncproplistaddbytes`](../../docs/core_catalog/bindings/seq.lm2#L4946)

  Insert an instance of type NCP_BYTES

  **Result:** >= 0 if succeed, < 0 if fail

  **Call shape [`ncproplistaddbytes`](../../docs/core_catalog/bindings/seq.lm2#L4946):**

  ```lm2
  seq\netcdf\ncproplistaddbytes(input_plist input_key input_value input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ncproplist.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=en#line-171)

  Source: [ncproplist.c:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncproplist.c#L161) · [ncproplist.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e69dc69d7ab0bd27).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`seq\ncproplistaddx`](../../docs/core_catalog/bindings/seq.lm2#L4968)

  Add instance of a complex type

  **Result:** >= 0 if succeed, < 0 otherwise.

  **Call shape [`ncproplistaddx`](../../docs/core_catalog/bindings/seq.lm2#L4968):**

  ```lm2
  seq\netcdf\ncproplistaddx(input_plist input_key input_value input_size input_userdata input_typefcn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ncproplist.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=en#line-223)

  Source: [ncproplist.c:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncproplist.c#L210) · [ncproplist.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4479b77529462f0c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`seq\ncproplistclone`](../../docs/core_catalog/bindings/seq.lm2#L5016)

  clone; keys are copies and values are copied using the NCPtypefcn

  **Call shape [`ncproplistclone`](../../docs/core_catalog/bindings/seq.lm2#L5016):**

  ```lm2
  seq\netcdf\ncproplistclone(input_src input_clone)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ncproplist.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=en#line-247)

  Source: [ncproplist.c:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncproplist.c#L245) · [ncproplist.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_d95d211b6bf80eba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`seq\ncproplistfree`](../../docs/core_catalog/bindings/seq.lm2#L5059)

  Reclaim memory used by a property list

  **Result:** >= 0 if succeed, < 0 if fail

  **Call shape [`ncproplistfree`](../../docs/core_catalog/bindings/seq.lm2#L5059):**

  ```lm2
  seq\netcdf\ncproplistfree(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ncproplist.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=en#line-123)

  Source: [ncproplist.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncproplist.c#L117) · [ncproplist.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_2cbf45b1a479efe5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`seq\ncproplistget`](../../docs/core_catalog/bindings/seq.lm2#L5003)

  Lookup key and return value.

  **Result:** ::NC_NOERR if found ::NC_EINVAL otherwise; returns the data in datap if !null

  NC_NOERR if key found, NC_ENOOBJECT if key not found; NC_EXXX otherwise

  **Call shape [`ncproplistget`](../../docs/core_catalog/bindings/seq.lm2#L5003):**

  ```lm2
  seq\netcdf\ncproplistget(input_arg1 input_key input_datap input_sizep)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ncproplist.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=en#line-309)

  Source: [ncproplist.c:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncproplist.c#L300) · [ncproplist.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L116)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ee0fd6dc1ce5c0a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`seq\ncproplistith`](../../docs/core_catalog/bindings/seq.lm2#L5036)

  get the ith key+value

  **Result:** NC_NOERR if success, NC_EINVAL otherwise

  **Call shape [`ncproplistith`](../../docs/core_catalog/bindings/seq.lm2#L5036):**

  ```lm2
  seq\netcdf\ncproplistith(input_arg1 input_i input_keyp input_valuep input_sizep)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ncproplist.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=en#line-343)

  Source: [ncproplist.c:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncproplist.c#L333) · [ncproplist.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_20e5392d6fbe37a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`seq\ncproplistnew`](../../docs/core_catalog/bindings/seq.lm2#L5047)

  Create, free, etc.

  **Result:** pointer to the created property list.

  **Call shape [`ncproplistnew`](../../docs/core_catalog/bindings/seq.lm2#L5047):**

  ```lm2
  seq\netcdf\ncproplistnew()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [ncproplist.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=en#line-74)

  Source: [ncproplist.c:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncproplist.c#L69) · [ncproplist.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f41262d052a68150).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

<a id="purpose-sorting"></a>
## Sorting and search

Sorting orders elements through comparison or key digits. Binary search requires data already sorted under the same comparison rule.

| Arguments | Meaning and use |
| --- | --- |
| `base`, `count`, `size`, `compare`, `items`, `temp`, `nmemb`, `key` | An array, element count/size, workspace and comparison with user context. Key is the search value in an ordered array. |

- [`seq\bsearch`](../../docs/core_catalog/bindings/seq.lm2#L5436)

  Perform a binary search on a previously sorted array.

  **Result:** a pointer to the matching element in the array, or NULL if not
  found.

  **Call shape [`SDL_bsearch`](../../docs/core_catalog/bindings/seq.lm2#L5436):**

  ```lm2
  seq\sdl\bsearch(input_key input_base input_nmemb input_size input_compare)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_qsort.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_qsort.c&lang=en#line-572)

  Source: [SDL_stdinc.h:1933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1933) · [SDL_stdinc.h:1981](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1981)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bac64a8eef051d64).

  **Further reading:** [DevDocs: bsearch (related C operation)](https://devdocs.io/c/algorithm/bsearch) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_bsearch](https://wiki.libsdl.org/SDL3/SDL_bsearch) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\bsearch_r`](../../docs/core_catalog/bindings/seq.lm2#L5458)

  Perform a binary search on a previously sorted array, passing a userdata pointer to the compare function.

  **Result:** a pointer to the matching element in the array, or NULL if not
  found.

  **Call shape [`SDL_bsearch_r`](../../docs/core_catalog/bindings/seq.lm2#L5458):**

  ```lm2
  seq\sdl\bsearch_r(input_key input_base input_nmemb input_size input_compare input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_qsort.c:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_qsort.c&lang=en#line-547)

  Source: [SDL_qsort.c:544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/stdlib/SDL_qsort.c#L544) · [SDL_stdinc.h:2053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2053)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7e89d77f2bc56972).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_bsearch_r](https://wiki.libsdl.org/SDL3/SDL_bsearch_r) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\qsort`](../../docs/core_catalog/bindings/seq.lm2#L5474)

  Sort an array.

  **Call shape [`SDL_qsort`](../../docs/core_catalog/bindings/seq.lm2#L5474):**

  ```lm2
  seq\sdl\qsort(input_base input_nmemb input_size input_compare)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_qsort.c:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_qsort.c&lang=en#line-539)

  Source: [SDL_stdinc.h:1887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1887) · [SDL_stdinc.h:1931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1931)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6a204ba3f61235ee).

  **Further reading:** [DevDocs: qsort (related C operation)](https://devdocs.io/c/algorithm/qsort) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_qsort](https://wiki.libsdl.org/SDL3/SDL_qsort) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\qsort_r`](../../docs/core_catalog/bindings/seq.lm2#L5492)

  Sort an array, passing a userdata pointer to the compare function.

  **Call shape [`SDL_qsort_r`](../../docs/core_catalog/bindings/seq.lm2#L5492):**

  ```lm2
  seq\sdl\qsort_r(input_base input_nmemb input_size input_compare input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_qsort.c:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_qsort.c&lang=en#line-521)

  Source: [SDL_stdinc.h:2000](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2000) · [SDL_stdinc.h:2051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2051)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a08d2eedce8698a0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_qsort_r](https://wiki.libsdl.org/SDL3/SDL_qsort_r) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\radix_sort_u16`](../../docs/core_catalog/bindings/seq.lm2#L2430)

  **Call shape [`gb_radix_sort_u16`](../../docs/core_catalog/bindings/seq.lm2#L2430):**

  ```lm2
  seq\gb\radix_sort_u16(input_items input_temp input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1331](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1331)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_499c875eab45e1ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_radix_sort_u16](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1331)

- [`seq\radix_sort_u32`](../../docs/core_catalog/bindings/seq.lm2#L2443)

  **Call shape [`gb_radix_sort_u32`](../../docs/core_catalog/bindings/seq.lm2#L2443):**

  ```lm2
  seq\gb\radix_sort_u32(input_items input_temp input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1332](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1332)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_607f282d424fad30).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_radix_sort_u32](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1332)

- [`seq\radix_sort_u64`](../../docs/core_catalog/bindings/seq.lm2#L2456)

  **Call shape [`gb_radix_sort_u64`](../../docs/core_catalog/bindings/seq.lm2#L2456):**

  ```lm2
  seq\gb\radix_sort_u64(input_items input_temp input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1333](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1333)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_525271138957a106).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_radix_sort_u64](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1333)

- [`seq\radix_sort_u8`](../../docs/core_catalog/bindings/seq.lm2#L2469)

  **Call shape [`gb_radix_sort_u8`](../../docs/core_catalog/bindings/seq.lm2#L2469):**

  ```lm2
  seq\gb\radix_sort_u8(input_items input_temp input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1330](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1330)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_8c185bfe8960a726).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_radix_sort_u8](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1330)

- [`seq\sort`](../../docs/core_catalog/bindings/seq.lm2#L2417)

  Better sorting algorithms NOTE(bill): Uses quick sort for large arrays but insertion sort for small

  **Call shape [`gb_sort`](../../docs/core_catalog/bindings/seq.lm2#L2417):**

  ```lm2
  seq\gb\sort(input_base input_count input_size input_compare_proc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:5862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5862)

  Source: [gb.h:1321](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1321) · [gb.h:1324](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1324)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_3010a1a4b04d877e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_sort](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1324)

- [`seq\kson_by_index`](../../docs/core_catalog/bindings/seq.lm2#L3915)

  **Call shape [`kson_by_index`](../../docs/core_catalog/bindings/seq.lm2#L3915):**

  ```lm2
  seq\klib\kson_by_index(input_p input_i)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [kson.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.h&lang=en#line-58)

  Source: [kson.h:58](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kson.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_d6d933ac736dd654).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kson_by_key`](../../docs/core_catalog/bindings/seq.lm2#L3903)

  **Call shape [`kson_by_key`](../../docs/core_catalog/bindings/seq.lm2#L3903):**

  ```lm2
  seq\klib\kson_by_key(input_p input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [kson.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.h&lang=en#line-46)

  Source: [kson.h:46](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kson.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_3d3fc868c10ca42c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kson_by_path`](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_6a6994a7b0ac0713)

  **Call form `kson_by_path`:** variadic arguments require a finite typed specialization

  **C implementation:** [kson.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.c&lang=en#line-138)

  Source: [kson.h:37](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kson.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_6a6994a7b0ac0713).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kson_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4528)

  **Call shape [`kson_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4528):**

  ```lm2
  seq\klib\kson_destroy(input_kson)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kson.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.c&lang=en#line-111)

  Source: [kson.h:36](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kson.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_bc0a0cca7795359b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kson_format`](../../docs/core_catalog/bindings/seq.lm2#L4391)

  **Call shape [`kson_format`](../../docs/core_catalog/bindings/seq.lm2#L4391):**

  ```lm2
  seq\klib\kson_format(input_root)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kson.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.c&lang=en#line-186)

  Source: [kson.h:38](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kson.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_65c59da2d3e09df6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kson_parse`](../../docs/core_catalog/bindings/seq.lm2#L2573)

  **Call shape [`kson_parse`](../../docs/core_catalog/bindings/seq.lm2#L2573):**

  ```lm2
  seq\klib\kson_parse(input_json)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kson.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.c&lang=en#line-121)

  Source: [kson.h:35](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kson.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_0425f146f2569bbb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\lmx_ea_bsearch`](../../docs/core_catalog/bindings/seq.lm2#L2306)

  **Call shape [`lmx_ea_bsearch`](../../docs/core_catalog/bindings/seq.lm2#L2306):**

  ```lm2
  seq\ea_libc\lmx_ea_bsearch(input_key input_base input_count input_size input_compare)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bsearch.c:49 (bsearch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fbsearch.c&lang=en#line-49)

  Source: [lmx_ea_libc.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_582f7d6d42446691).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`seq\lmx_ea_heapsort`](../../docs/core_catalog/bindings/seq.lm2#L2322)

  **Call shape [`lmx_ea_heapsort`](../../docs/core_catalog/bindings/seq.lm2#L2322):**

  ```lm2
  seq\ea_libc\lmx_ea_heapsort(input_base input_count input_size input_compare)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [heapsort.c:142 (heapsort)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fheapsort.c&lang=en#line-142)

  Source: [lmx_ea_libc.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_5469bac945ea6632).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`seq\lmx_ea_heapsort_r`](../../docs/core_catalog/bindings/seq.lm2#L2354)

  **Call shape [`lmx_ea_heapsort_r`](../../docs/core_catalog/bindings/seq.lm2#L2354):**

  ```lm2
  seq\ea_libc\lmx_ea_heapsort_r(input_base input_count input_size input_context input_compare)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [heapsort_r.c:142 (heapsort_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fheapsort_r.c&lang=en#line-142)

  Source: [lmx_ea_libc.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_4c1457398634b472).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`seq\lmx_ea_qsort`](../../docs/core_catalog/bindings/seq.lm2#L2336)

  **Call shape [`lmx_ea_qsort`](../../docs/core_catalog/bindings/seq.lm2#L2336):**

  ```lm2
  seq\ea_libc\lmx_ea_qsort(input_base input_count input_size input_compare)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qsort.c:255 (qsort)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fqsort.c&lang=en#line-255)

  Source: [lmx_ea_libc.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_2b8cc9503a024faf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`seq\lmx_ea_qsort_r`](../../docs/core_catalog/bindings/seq.lm2#L2370)

  **Call shape [`lmx_ea_qsort_r`](../../docs/core_catalog/bindings/seq.lm2#L2370):**

  ```lm2
  seq\ea_libc\lmx_ea_qsort_r(input_base input_count input_size input_context input_compare)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_e095861ff5677b80).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

<a id="purpose-expressions"></a>
## Expression parsing and conversions

Numeric helpers evaluate expressions, eigenvalues and bit-level statistics. Their states and input arrays belong to the specific algorithm, separately from standard seq methods.

| Arguments | Meaning and use |
| --- | --- |
| `b`, `a` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `ku`, `ke`, `err`, `n`, `_s`, `b`, `q`, `y` | A parsed expression and its value/type, or numeric arrays and algorithm settings. Eps/max_iter specifies tolerance/iteration limit; err receives a parse error. |
| `fd`, `url`, `buf`, `nbytes`, `offset`, `whence` | A stream source, byte buffer and length for support I/O; offset/whence sets the read position. |

- [`seq\cco_make_timer_sec`](../../docs/core_catalog/bindings/seq.lm2#L6167)

  **Call shape [`cco_make_timer_sec`](../../docs/core_catalog/bindings/seq.lm2#L6167):**

  ```lm2
  seq\stc\cco_make_timer_sec(input_sec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [coroutine.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-405)

  Source: [coroutine.h:405](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L405)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_ea927c0bef9072f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\kbi_DNAcount64`](../../docs/core_catalog/bindings/seq.lm2#L4188)

  **Call shape [`kbi_DNAcount64`](../../docs/core_catalog/bindings/seq.lm2#L4188):**

  ```lm2
  seq\klib\kbi_DNAcount64(input_y input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [kbit.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbit.h&lang=en#line-13)

  Source: [kbit.h:13](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbit.h#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_7df32c931ac1efdd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kbi_popcount64`](../../docs/core_catalog/bindings/seq.lm2#L4605)

  **Call shape [`kbi_popcount64`](../../docs/core_catalog/bindings/seq.lm2#L4605):**

  ```lm2
  seq\klib\kbi_popcount64(input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [kbit.h:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbit.h&lang=en#line-6)

  Source: [kbit.h:6](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbit.h#L6)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_b4d0dbe3a1b44fd8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_core_sstq`](../../docs/core_catalog/bindings/seq.lm2#L3438)

  Compute eigenvalues and eigenvectors for a tridiagonal matrix

  **Result:** 0 on success; KE_EXCESS_ITER if too many iterations

  **Call shape [`ke_core_sstq`](../../docs/core_catalog/bindings/seq.lm2#L3438):**

  ```lm2
  seq\klib\ke_core_sstq(input_n input_b input_c input_q input_cal_ev input_eps input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [keigen.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkeigen.c&lang=en#line-79)

  Source: [keigen.h:34](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/keigen.h#L34) · [keigen.h:47](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/keigen.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_bb652c4c124466ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_core_strq`](../../docs/core_catalog/bindings/seq.lm2#L3414)

  Transform a real symmetric matrix to a tridiagonal matrix

  **Call shape [`ke_core_strq`](../../docs/core_catalog/bindings/seq.lm2#L3414):**

  ```lm2
  seq\klib\ke_core_strq(input_n input_q input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [keigen.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkeigen.c&lang=en#line-5)

  Source: [keigen.h:24](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/keigen.h#L24) · [keigen.h:32](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/keigen.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_151dd692a6911762).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4482)

  free memory allocated during parsing

  **Call shape [`ke_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4482):**

  ```lm2
  seq\klib\ke_destroy(input_ke)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kexpr.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-421)

  Source: [kexpr.h:34](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L34) · [kexpr.h:35](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_7a7904e9de8bd086).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_eigen_sd`](../../docs/core_catalog/bindings/seq.lm2#L3398)

  Compute eigenvalues/vectors for a dense symmetric matrix

  **Result:** 0 on success; KE_EXCESS_ITER if too many iterations

  **Call shape [`ke_eigen_sd`](../../docs/core_catalog/bindings/seq.lm2#L3398):**

  ```lm2
  seq\klib\ke_eigen_sd(input_n input_a input_v input_cal_ev input_eps input_max_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [keigen.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkeigen.c&lang=en#line-175)

  Source: [keigen.h:10](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/keigen.h#L10) · [keigen.h:22](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/keigen.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_dfbe229775c63c57).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_eval`](../../docs/core_catalog/bindings/seq.lm2#L3878)

  evaluate expression; return error code; final value is returned via pointers

  **Call shape [`ke_eval`](../../docs/core_catalog/bindings/seq.lm2#L3878):**

  ```lm2
  seq\klib\ke_eval(input_ke input__i input__r input__s input_ret_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kexpr.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-366)

  Source: [kexpr.h:56](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L56) · [kexpr.h:57](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_54aa953f83028ec5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_eval_int`](../../docs/core_catalog/bindings/seq.lm2#L3859)

  **Call shape [`ke_eval_int`](../../docs/core_catalog/bindings/seq.lm2#L3859):**

  ```lm2
  seq\klib\ke_eval_int(input_ke input_err)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kexpr.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-401)

  Source: [kexpr.h:58](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_204bff263cf8d2cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_eval_real`](../../docs/core_catalog/bindings/seq.lm2#L3848)

  **Call shape [`ke_eval_real`](../../docs/core_catalog/bindings/seq.lm2#L3848):**

  ```lm2
  seq\klib\ke_eval_real(input_ke input_err)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kexpr.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-411)

  Source: [kexpr.h:59](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_c4c2774230082fc6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_parse`](../../docs/core_catalog/bindings/seq.lm2#L3168)

  parse an expression and return errors in $err

  **Call shape [`ke_parse`](../../docs/core_catalog/bindings/seq.lm2#L3168):**

  ```lm2
  seq\klib\ke_parse(input__s input_err)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kexpr.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-354)

  Source: [kexpr.h:31](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L31) · [kexpr.h:32](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_fad7a63f20eb6de0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_print`](../../docs/core_catalog/bindings/seq.lm2#L4382)

  print the expression in Reverse Polish notation (RPN)

  **Call shape [`ke_print`](../../docs/core_catalog/bindings/seq.lm2#L4382):**

  ```lm2
  seq\klib\ke_print(input_ke)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kexpr.c:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-517)

  Source: [kexpr.h:61](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L61) · [kexpr.h:62](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_3315d02ab00bf953).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_unset`](../../docs/core_catalog/bindings/seq.lm2#L4463)

  mark all variable as unset

  **Call shape [`ke_unset`](../../docs/core_catalog/bindings/seq.lm2#L4463):**

  ```lm2
  seq\klib\ke_unset(input_e)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kexpr.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-508)

  Source: [kexpr.h:53](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L53) · [kexpr.h:54](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_02e4f818aba28355).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kurl_buflen`](../../docs/core_catalog/bindings/seq.lm2#L4120)

  **Call shape [`kurl_buflen`](../../docs/core_catalog/bindings/seq.lm2#L4120):**

  ```lm2
  seq\klib\kurl_buflen(input_ku input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kurl.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-209)

  Source: [kurl.h:32](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_561dd46dd2579bcd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kurl_close`](../../docs/core_catalog/bindings/seq.lm2#L4565)

  **Call shape [`kurl_close`](../../docs/core_catalog/bindings/seq.lm2#L4565):**

  ```lm2
  seq\klib\kurl_close(input_ku)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kurl.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-127)

  Source: [kurl.h:29](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_419fcb1ef4a5e3a0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kurl_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4224)

  **Call shape [`kurl_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4224):**

  ```lm2
  seq\klib\kurl_destroy()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [kurl.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-48)

  Source: [kurl.h:25](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_4939f5d3b5eb24e3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kurl_dopen`](../../docs/core_catalog/bindings/seq.lm2#L2787)

  **Call shape [`kurl_dopen`](../../docs/core_catalog/bindings/seq.lm2#L2787):**

  ```lm2
  seq\klib\kurl_dopen(input_fd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kurl.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-195)

  Source: [kurl.h:28](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_641b0b47e6c3d65c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kurl_eof`](../../docs/core_catalog/bindings/seq.lm2#L4401)

  **Call shape [`kurl_eof`](../../docs/core_catalog/bindings/seq.lm2#L4401):**

  ```lm2
  seq\klib\kurl_eof(input_ku)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kurl.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-281)

  Source: [kurl.h:35](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_f8e0bd2d1d84c821).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kurl_error`](../../docs/core_catalog/bindings/seq.lm2#L4406)

  **Call shape [`kurl_error`](../../docs/core_catalog/bindings/seq.lm2#L4406):**

  ```lm2
  seq\klib\kurl_error(input_ku)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kurl.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-293)

  Source: [kurl.h:37](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_75a1e06a63d62b87).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kurl_fileno`](../../docs/core_catalog/bindings/seq.lm2#L4411)

  **Call shape [`kurl_fileno`](../../docs/core_catalog/bindings/seq.lm2#L4411):**

  ```lm2
  seq\klib\kurl_fileno(input_ku)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kurl.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-287)

  Source: [kurl.h:36](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_bd8691a0e231a6d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kurl_init`](../../docs/core_catalog/bindings/seq.lm2#L4209)

  **Call shape [`kurl_init`](../../docs/core_catalog/bindings/seq.lm2#L4209):**

  ```lm2
  seq\klib\kurl_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [kurl.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-43)

  Source: [kurl.h:24](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_7a4ddbf7679d72cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kurl_open`](../../docs/core_catalog/bindings/seq.lm2#L3217)

  **Call shape [`kurl_open`](../../docs/core_catalog/bindings/seq.lm2#L3217):**

  ```lm2
  seq\klib\kurl_open(input_url input_opt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kurl.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-141)

  Source: [kurl.h:27](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_0cca500a4b08c221).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kurl_read`](../../docs/core_catalog/bindings/seq.lm2#L4148)

  **Call shape [`kurl_read`](../../docs/core_catalog/bindings/seq.lm2#L4148):**

  ```lm2
  seq\klib\kurl_read(input_ku input_buf input_nbytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kurl.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-219)

  Source: [kurl.h:30](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_b90ee98781deacbf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kurl_seek`](../../docs/core_catalog/bindings/seq.lm2#L4134)

  **Call shape [`kurl_seek`](../../docs/core_catalog/bindings/seq.lm2#L4134):**

  ```lm2
  seq\klib\kurl_seek(input_ku input_offset input_whence)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kurl.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-241)

  Source: [kurl.h:31](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_23c9c8d4325d88b7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kurl_tell`](../../docs/core_catalog/bindings/seq.lm2#L4420)

  **Call shape [`kurl_tell`](../../docs/core_catalog/bindings/seq.lm2#L4420):**

  ```lm2
  seq\klib\kurl_tell(input_ku)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kurl.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-275)

  Source: [kurl.h:34](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_fb43f7497500e365).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

<a id="purpose-statistical"></a>
## Random and statistical sequences

Generators retain state between samples, distributions transform random values, and HMM routines use model parameters. Set initial state explicitly for reproducible examples.

| Arguments | Meaning and use |
| --- | --- |
| `hp`, `rng`, `seed`, `hd`, `stream`, `d`, `r`, `he` | Generator/distribution state and seed, or HMM parameters and an observation sequence. Low/high sets the sampling range; matrix dimensions are separate arguments. |

- [`seq\calloc2`](../../docs/core_catalog/bindings/seq.lm2#L2812)

  **Call shape [`calloc2`](../../docs/core_catalog/bindings/seq.lm2#L2812):**

  ```lm2
  seq\klib\calloc2(input_n_row input_n_col input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [khmm.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-97)

  Source: [khmm.h:97](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_97684286baa2bfe7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: calloc2](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L97)

- [`seq\crand32_from`](../../docs/core_catalog/bindings/seq.lm2#L7394)

  **Call shape [`crand32_from`](../../docs/core_catalog/bindings/seq.lm2#L7394):**

  ```lm2
  seq\stc\crand32_from(input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [random.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-185)

  Source: [random.h:185](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L185)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_588cc6a864b59ec6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand32_from](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L185)

- [`seq\crand32_make_uniform`](../../docs/core_catalog/bindings/seq.lm2#L6187)

  **Call shape [`crand32_make_uniform`](../../docs/core_catalog/bindings/seq.lm2#L6187):**

  ```lm2
  seq\stc\crand32_make_uniform(input_low input_high)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [random.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-202)

  Source: [random.h:202](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L202)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_ba45c3005f8eb2ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand32_make_uniform](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L202)

- [`seq\crand32_real`](../../docs/core_catalog/bindings/seq.lm2#L7056)

  **Call shape [`crand32_real`](../../docs/core_catalog/bindings/seq.lm2#L7056):**

  ```lm2
  seq\stc\crand32_real()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [random.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-191)

  Source: [random.h:191](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L191)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_69c44d1a57682945).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand32_real](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L191)

- [`seq\crand32_real_r`](../../docs/core_catalog/bindings/seq.lm2#L6762)

  **Call shape [`crand32_real_r`](../../docs/core_catalog/bindings/seq.lm2#L6762):**

  ```lm2
  seq\stc\crand32_real_r(input_rng input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [random.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-174)

  Source: [random.h:174](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_a1d020e6e48bc2c1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand32_real_r](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L174)

- [`seq\crand32_seed`](../../docs/core_catalog/bindings/seq.lm2#L7402)

  **Call shape [`crand32_seed`](../../docs/core_catalog/bindings/seq.lm2#L7402):**

  ```lm2
  seq\stc\crand32_seed(input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [random.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-182)

  Source: [random.h:182](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L182)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_a502f5810dcd5c8a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand32_seed](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L182)

- [`seq\crand32_seed_r`](../../docs/core_catalog/bindings/seq.lm2#L6751)

  **Call shape [`crand32_seed_r`](../../docs/core_catalog/bindings/seq.lm2#L6751):**

  ```lm2
  seq\stc\crand32_seed_r(input_rng input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [random.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-156)

  Source: [random.h:156](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L156)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_2db2a89c1ea677e6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand32_seed_r](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L156)

- [`seq\crand32_uint`](../../docs/core_catalog/bindings/seq.lm2#L7069)

  **Call shape [`crand32_uint`](../../docs/core_catalog/bindings/seq.lm2#L7069):**

  ```lm2
  seq\stc\crand32_uint()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [random.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-188)

  Source: [random.h:188](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L188)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_dada9cb43f6a0463).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand32_uint](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L188)

- [`seq\crand32_uint_r`](../../docs/core_catalog/bindings/seq.lm2#L6774)

  Minimum period length 2^32 per stream. 2^31 streams (odd numbers only)

  **Call shape [`crand32_uint_r`](../../docs/core_catalog/bindings/seq.lm2#L6774):**

  ```lm2
  seq\stc\crand32_uint_r(input_rng input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [random.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-165)

  Source: [random.h:164](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L164) · [random.h:165](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_077602592beeda33).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand32_uint_r](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L165)

- [`seq\crand32_uniform`](../../docs/core_catalog/bindings/seq.lm2#L7278)

  **Call shape [`crand32_uniform`](../../docs/core_catalog/bindings/seq.lm2#L7278):**

  ```lm2
  seq\stc\crand32_uniform(input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [random.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-217)

  Source: [random.h:217](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_434330eb371ca80d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand32_uniform](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L217)

- [`seq\crand32_uniform_r`](../../docs/core_catalog/bindings/seq.lm2#L6788)

  **Call shape [`crand32_uniform_r`](../../docs/core_catalog/bindings/seq.lm2#L6788):**

  ```lm2
  seq\stc\crand32_uniform_r(input_rng input_stream input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [random.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-209)

  Source: [random.h:209](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L209)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_e0ff6eab63085cf2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand32_uniform_r](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L209)

- [`seq\crand64_from`](../../docs/core_catalog/bindings/seq.lm2#L7412)

  **Call shape [`crand64_from`](../../docs/core_catalog/bindings/seq.lm2#L7412):**

  ```lm2
  seq\stc\crand64_from(input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [random.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-102)

  Source: [random.h:102](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_baf3789147a850db).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand64_from](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L102)

- [`seq\crand64_make_uniform`](../../docs/core_catalog/bindings/seq.lm2#L6199)

  **Call shape [`crand64_make_uniform`](../../docs/core_catalog/bindings/seq.lm2#L6199):**

  ```lm2
  seq\stc\crand64_make_uniform(input_low input_high)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [random.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-119)

  Source: [random.h:119](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_97f2b1aa7b0b2db4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand64_make_uniform](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L119)

- [`seq\crand64_normal`](../../docs/core_catalog/bindings/seq.lm2#L7288)

  **Call shape [`crand64_normal`](../../docs/core_catalog/bindings/seq.lm2#L7288):**

  ```lm2
  seq\stc\crand64_normal(input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [random.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-246)

  Source: [random.h:43](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_79bc13c6d1ef2fbe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand64_normal](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L43)

- [`seq\crand64_normal_r`](../../docs/core_catalog/bindings/seq.lm2#L6836)

  **Call shape [`crand64_normal_r`](../../docs/core_catalog/bindings/seq.lm2#L6836):**

  ```lm2
  seq\stc\crand64_normal_r(input_rng input_stream input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [random.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-230)

  Source: [random.h:44](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_0dd2972a7f0ae055).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand64_normal_r](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L44)

- [`seq\crand64_real`](../../docs/core_catalog/bindings/seq.lm2#L7061)

  **Call shape [`crand64_real`](../../docs/core_catalog/bindings/seq.lm2#L7061):**

  ```lm2
  seq\stc\crand64_real()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [random.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-108)

  Source: [random.h:108](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_7aff763c7397aa02).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand64_real](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L108)

- [`seq\crand64_real_r`](../../docs/core_catalog/bindings/seq.lm2#L6810)

  **Call shape [`crand64_real_r`](../../docs/core_catalog/bindings/seq.lm2#L6810):**

  ```lm2
  seq\stc\crand64_real_r(input_rng input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [random.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-91)

  Source: [random.h:91](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_94196b470a5677e0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand64_real_r](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L91)

- [`seq\crand64_seed`](../../docs/core_catalog/bindings/seq.lm2#L7420)

  **Call shape [`crand64_seed`](../../docs/core_catalog/bindings/seq.lm2#L7420):**

  ```lm2
  seq\stc\crand64_seed(input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [random.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-99)

  Source: [random.h:99](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_6e08cc81b5c9709b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand64_seed](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L99)

- [`seq\crand64_seed_r`](../../docs/core_catalog/bindings/seq.lm2#L6799)

  **Call shape [`crand64_seed_r`](../../docs/core_catalog/bindings/seq.lm2#L6799):**

  ```lm2
  seq\stc\crand64_seed_r(input_rng input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [random.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-73)

  Source: [random.h:73](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_42d1258d700e3319).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand64_seed_r](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L73)

- [`seq\crand64_uint`](../../docs/core_catalog/bindings/seq.lm2#L7077)

  **Call shape [`crand64_uint`](../../docs/core_catalog/bindings/seq.lm2#L7077):**

  ```lm2
  seq\stc\crand64_uint()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [random.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-105)

  Source: [random.h:105](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_705e426e5cdd70df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand64_uint](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L105)

- [`seq\crand64_uint_r`](../../docs/core_catalog/bindings/seq.lm2#L6822)

  Minimum period length 2^64 per stream. 2^63 streams (odd numbers only)

  **Call shape [`crand64_uint_r`](../../docs/core_catalog/bindings/seq.lm2#L6822):**

  ```lm2
  seq\stc\crand64_uint_r(input_rng input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [random.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-82)

  Source: [random.h:81](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L81) · [random.h:82](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_0453ddda334a88dd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand64_uint_r](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L82)

- [`seq\crand64_uniform`](../../docs/core_catalog/bindings/seq.lm2#L7298)

  **Call shape [`crand64_uniform`](../../docs/core_catalog/bindings/seq.lm2#L7298):**

  ```lm2
  seq\stc\crand64_uniform(input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [random.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-149)

  Source: [random.h:149](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L149)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_011466c0fa53977e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand64_uniform](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L149)

- [`seq\crand64_uniform_r`](../../docs/core_catalog/bindings/seq.lm2#L6850)

  **Call shape [`crand64_uniform_r`](../../docs/core_catalog/bindings/seq.lm2#L6850):**

  ```lm2
  seq\stc\crand64_uniform_r(input_rng input_stream input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [random.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-139)

  Source: [random.h:139](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L139)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_e00bcec216e13b67).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand64_uniform_r](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L139)

- [`seq\hmm_Q`](../../docs/core_catalog/bindings/seq.lm2#L3786)

  the Q function that should be maximized in EM

  **Call shape [`hmm_Q`](../../docs/core_catalog/bindings/seq.lm2#L3786):**

  ```lm2
  seq\klib\hmm_Q(input_hp input_he)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [khmm.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-363)

  Source: [khmm.c:361](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L361) · [khmm.h:88](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_38d28ecff2186262).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: hmm_Q](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L89)

- [`seq\hmm_Q0`](../../docs/core_catalog/bindings/seq.lm2#L3836)

  **Call shape [`hmm_Q0`](../../docs/core_catalog/bindings/seq.lm2#L3836):**

  ```lm2
  seq\klib\hmm_Q0(input_hp input_he)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [khmm.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-326)

  Source: [khmm.h:90](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_8ab9b8dd7b27c47c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: hmm_Q0](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L90)

- [`seq\hmm_Viterbi`](../../docs/core_catalog/bindings/seq.lm2#L3799)

  Viterbi, forward and backward algorithms

  **Call shape [`hmm_Viterbi`](../../docs/core_catalog/bindings/seq.lm2#L3799):**

  ```lm2
  seq\klib\hmm_Viterbi(input_hp input_hd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [khmm.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-83)

  Source: [khmm.c:81](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L81) · [khmm.h:73](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_4d0108a8a1c8b39a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: hmm_Viterbi](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L74)

- [`seq\hmm_add_expect`](../../docs/core_catalog/bindings/seq.lm2#L3730)

  add he0 counts to he1 counts

  **Call shape [`hmm_add_expect`](../../docs/core_catalog/bindings/seq.lm2#L3730):**

  ```lm2
  seq\klib\hmm_add_expect(input_he0 input_he1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [khmm.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-346)

  Source: [khmm.c:344](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L344) · [khmm.h:86](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_cdb1f0d3d77383c2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: hmm_add_expect](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L87)

- [`seq\hmm_backward`](../../docs/core_catalog/bindings/seq.lm2#L3810)

  backward algorithm

  **Call shape [`hmm_backward`](../../docs/core_catalog/bindings/seq.lm2#L3810):**

  ```lm2
  seq\klib\hmm_backward(input_hp input_hd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [khmm.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-210)

  Source: [khmm.c:208](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L208) · [khmm.h:77](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_0606e983e49f42ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: hmm_backward](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L77)

- [`seq\hmm_delete_data`](../../docs/core_catalog/bindings/seq.lm2#L4429)

  **Call shape [`hmm_delete_data`](../../docs/core_catalog/bindings/seq.lm2#L4429):**

  ```lm2
  seq\klib\hmm_delete_data(input_hd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [khmm.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-46)

  Source: [khmm.h:69](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_a34e58252f35fa8b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: hmm_delete_data](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L69)

- [`seq\hmm_delete_exp`](../../docs/core_catalog/bindings/seq.lm2#L4438)

  **Call shape [`hmm_delete_exp`](../../docs/core_catalog/bindings/seq.lm2#L4438):**

  ```lm2
  seq\klib\hmm_delete_exp(input_he)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [khmm.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-71)

  Source: [khmm.h:72](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_b4ecf8377bdac2a5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: hmm_delete_exp](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L72)

- [`seq\hmm_delete_par`](../../docs/core_catalog/bindings/seq.lm2#L4447)

  **Call shape [`hmm_delete_par`](../../docs/core_catalog/bindings/seq.lm2#L4447):**

  ```lm2
  seq\klib\hmm_delete_par(input_hp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [khmm.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-24)

  Source: [khmm.h:66](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_7fcbac7ebdf22e16).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: hmm_delete_par](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L66)

- [`seq\hmm_expect`](../../docs/core_catalog/bindings/seq.lm2#L3756)

  expected counts of transitions and emissions

  **Call shape [`hmm_expect`](../../docs/core_catalog/bindings/seq.lm2#L3756):**

  ```lm2
  seq\klib\hmm_expect(input_hp input_hd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [khmm.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-297)

  Source: [khmm.c:295](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L295) · [khmm.h:84](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_52e3a753c87ca7f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: hmm_expect](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L85)

- [`seq\hmm_forward`](../../docs/core_catalog/bindings/seq.lm2#L3817)

  forward algorithm

  **Call shape [`hmm_forward`](../../docs/core_catalog/bindings/seq.lm2#L3817):**

  ```lm2
  seq\klib\hmm_forward(input_hp input_hd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [khmm.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-145)

  Source: [khmm.c:143](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L143) · [khmm.h:76](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_8389c1ec5280e5e2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: hmm_forward](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L76)

- [`seq\hmm_lk`](../../docs/core_catalog/bindings/seq.lm2#L4361)

  log-likelihood of the observations (natural based)

  **Call shape [`hmm_lk`](../../docs/core_catalog/bindings/seq.lm2#L4361):**

  ```lm2
  seq\klib\hmm_lk(input_hd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [khmm.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-245)

  Source: [khmm.c:243](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L243) · [khmm.h:78](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_f29b7270c41e4a0e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: hmm_lk](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L79)

- [`seq\hmm_new_data`](../../docs/core_catalog/bindings/seq.lm2#L3334)

  initialize and destroy hmm_data_t

  **Call shape [`hmm_new_data`](../../docs/core_catalog/bindings/seq.lm2#L3334):**

  ```lm2
  seq\klib\hmm_new_data(input_L input_seq input_hp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [khmm.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-37)

  Source: [khmm.c:35](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L35) · [khmm.h:67](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_56c17ecfddd8f7d6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: hmm_new_data](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L68)

- [`seq\hmm_new_exp`](../../docs/core_catalog/bindings/seq.lm2#L4372)

  initialize and destroy hmm_exp_t

  **Call shape [`hmm_new_exp`](../../docs/core_catalog/bindings/seq.lm2#L4372):**

  ```lm2
  seq\klib\hmm_new_exp(input_hp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [khmm.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-60)

  Source: [khmm.c:58](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L58) · [khmm.h:70](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_eef47ff45daf158f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: hmm_new_exp](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L71)

- [`seq\hmm_new_par`](../../docs/core_catalog/bindings/seq.lm2#L2799)

  initialize and destroy hmm_par_t

  **Call shape [`hmm_new_par`](../../docs/core_catalog/bindings/seq.lm2#L2799):**

  ```lm2
  seq\klib\hmm_new_par(input_m input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [khmm.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-10)

  Source: [khmm.c:8](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L8) · [khmm.h:64](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_146269dc5da7c7de).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: hmm_new_par](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L65)

- [`seq\hmm_post_decode`](../../docs/core_catalog/bindings/seq.lm2#L3824)

  posterior decoding

  **Call shape [`hmm_post_decode`](../../docs/core_catalog/bindings/seq.lm2#L3824):**

  ```lm2
  seq\klib\hmm_post_decode(input_hp input_hd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [khmm.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-264)

  Source: [khmm.c:262](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L262) · [khmm.h:82](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_896d6db68f4a1387).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: hmm_post_decode](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L83)

- [`seq\hmm_post_state`](../../docs/core_catalog/bindings/seq.lm2#L3773)

  posterior probability at the position on the sequence

  **Call shape [`hmm_post_state`](../../docs/core_catalog/bindings/seq.lm2#L3773):**

  ```lm2
  seq\klib\hmm_post_state(input_hp input_hd input_u input_prob)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [khmm.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-286)

  Source: [khmm.c:284](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L284) · [khmm.h:80](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_d49a601b24731755).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: hmm_post_state](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L81)

- [`seq\hmm_pre_backward`](../../docs/core_catalog/bindings/seq.lm2#L4453)

  precalculate hp->ae

  **Call shape [`hmm_pre_backward`](../../docs/core_catalog/bindings/seq.lm2#L4453):**

  ```lm2
  seq\klib\hmm_pre_backward(input_hp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [khmm.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-194)

  Source: [khmm.c:192](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L192) · [khmm.h:75](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_4fb2bac07983c619).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: hmm_pre_backward](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L75)

- [`seq\hmm_simulate`](../../docs/core_catalog/bindings/seq.lm2#L3743)

  simulate sequences

  **Call shape [`hmm_simulate`](../../docs/core_catalog/bindings/seq.lm2#L3743):**

  ```lm2
  seq\klib\hmm_simulate(input_hp input_L)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [khmm.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-386)

  Source: [khmm.c:384](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L384) · [khmm.h:91](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_d936d36d9ec5b7c2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: hmm_simulate](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L92)

- [`seq\kr_drand_r`](../../docs/core_catalog/bindings/seq.lm2#L4502)

  **Call shape [`kr_drand_r`](../../docs/core_catalog/bindings/seq.lm2#L4502):**

  ```lm2
  seq\klib\kr_drand_r(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [krng.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=en#line-47)

  Source: [krng.h:47](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/krng.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_e04f1401b500c272).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kr_rand_r`](../../docs/core_catalog/bindings/seq.lm2#L4511)

  **Call shape [`kr_rand_r`](../../docs/core_catalog/bindings/seq.lm2#L4511):**

  ```lm2
  seq\klib\kr_rand_r(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [krng.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=en#line-16)

  Source: [krng.h:16](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/krng.h#L16)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_4bd0f812a24298f5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kr_srand_r`](../../docs/core_catalog/bindings/seq.lm2#L4053)

  **Call shape [`kr_srand_r`](../../docs/core_catalog/bindings/seq.lm2#L4053):**

  ```lm2
  seq\klib\kr_srand_r(input_r input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [krng.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=en#line-41)

  Source: [krng.h:41](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/krng.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_876368020a19db7b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\stbds_rand_seed`](../../docs/core_catalog/bindings/seq.lm2#L5758)

  for security against attackers, seed the library with a random number, at least time() but stronger is better

  **Call shape [`stbds_rand_seed`](../../docs/core_catalog/bindings/seq.lm2#L5758):**

  ```lm2
  seq\stb\stbds_rand_seed(input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_ds.h:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-907)

  Source: [stb_ds.h:514](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L514) · [stb_ds.h:515](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L515)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_5bd3b03bb8fc2135).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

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

# Sequences

Sequences — the Apache APR, Apache APR-util, Embedded Artistry libc, gb, klib, netCDF, SDL 3, stb and STC libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `seq`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| klib | [Help](../../docs/core_catalog/bindings/base_klib.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_klib.md#example) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L2488) | Containers, hash tables, strings, sorting and numerical utilities. |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_stb.md#example) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L5483) | Image loading and processing, fonts, geometry and utility containers. |
| STC | [Help](../../docs/core_catalog/bindings/base_stc.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_stc.md#example) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L5724) | Typed containers, strings, views and regular expressions. |
| Embedded Artistry libc | [Help](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#example) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L2251) | Strings, memory and portable standard-library operations. |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#example) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L2349) | Memory, strings, containers, files and system services. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr.md#example) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L12) | Arrays, tables and hash tables associated with APR memory pools. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L812) | Additional APR services: encoding, containers, XML and data access. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L5003) | Typed property tables, sorting and element lookup. |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#example) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L4817) | Reading and writing scientific arrays, dimensions, variables and metadata. |

## Standard methods

<a id="map-many"></a>
### Sequence transformations

`map` applies a method to each element of a single sequence. To process pairs, `zipWith` takes one element from each of two sequences. `mapMany` accepts any number of sequences. All three methods proceed in order and stop at the end of the shortest sequence.

Suppose each order line has a unit price, a quantity and a discount on the whole line. To calculate the line totals, pass the three lists in the order of the inputs declared by `amount`.

```lmx
OrderLine:
    int: price
    int: quantity
    int: discount
    return: int
    amount:
        return: price * quantity - discount

Order:
    return: @
    totals:
        throws: copy(@seq\mapMany\throws)
        []int: prices [10 20 30]
        []int: quantities [2 3]
        []int: discounts [1 4 9]
        return: seq\mapMany((prices; quantities; discounts), @OrderLine\amount)
```

[LMX example](../../docs/spec/examples/sequences/map_many.lm3) · [`seq\mapMany`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L54)

The first call to `amount` receives `10`, `2` and `1`. The first line costs `10 × 2 − 1 = 19` and the second costs `20 × 3 − 4 = 56`. There is no third quantity, so `Order\totals()` returns two records with values `19` and `56`.

If any list is empty, the result is empty. Passing an empty group of lists raises `FxArity`. A nested list within one source is passed to the method as a single element.

| Method | Form | Action |
| --- | --- | --- |
| [`seq\filter`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L80) | `filter(items, accepts)` | Keep elements accepted by a predicate in source order and storage profile. |
| [`seq\foldl`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L108) | `foldl(items, seed, step)` | Accumulate from left to right starting with the supplied seed. |
| [`seq\groupBy`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L259) | `groupBy(items, keyOf, sameKey)` | Group elements by keys while preserving group and element order. Defaults: `keyOf` — `0`, `sameKey` — `0`. |
| [`seq\map`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L68) | `map(items, transform)` | Apply a method to each element in order and collect the results. |
| [`seq\mapMany`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L54) | `mapMany(sources, transform)` | Pass one element per source to the method and collect the results. |
| [`seq\scanl`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L167) | `scanl(items, seed, step)` | Return the seed and every intermediate left-to-right accumulation result. |
| [`seq\transpose`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L218) | `transpose(rows)` | Transpose a rectangular Structure of rows. |
| [`seq\traverse`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L193) | `traverse(items, next)` | Collect present Maybe results and stop at the first absence. |
| [`seq\zip`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L132) | `zip(first, second)` | Pair corresponding elements up to the shorter sequence's length. |
| [`seq\zipWith`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L154) | `zipWith(first, second, combine)` | Apply a binary method to corresponding elements of two sequences. |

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

- [`seq\ClearProperty`](../../docs/core_catalog/bindings/seq.lm2#L5154)

  Clear a property from a group of properties.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_ClearProperty`](../../docs/core_catalog/bindings/seq.lm2#L5154):**

  ```lm2
  seq\sdl\ClearProperty(input_props input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_properties.c:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-732)

  Source: [SDL_properties.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-497) · [LMX adapter: seq.lm2:5145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5145) · [SDL_properties.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-509) · [LMX adapter: seq.lm2:5145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5145)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c164360972172d71).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ClearProperty](https://wiki.libsdl.org/SDL3/SDL_ClearProperty) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\CopyProperties`](../../docs/core_catalog/bindings/seq.lm2#L5091)

  Copy a group of properties.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_CopyProperties`](../../docs/core_catalog/bindings/seq.lm2#L5091):**

  ```lm2
  seq\sdl\CopyProperties(input_src input_dst)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Copy all the properties from one group of properties to another, with the
  exception of properties requiring cleanup (set using
  SDL_SetPointerPropertyWithCleanup()), which will not be copied. Any
  property that already exists on `dst` will be overwritten.

  threadsafety: It is safe to call this function from any thread. This
  function acquires simultaneous mutex locks on both the source
  and destination property sets.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_properties.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-251)

  Source: [SDL_properties.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-136) · [LMX adapter: seq.lm2:5082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5082) · [SDL_properties.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-155) · [LMX adapter: seq.lm2:5082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5082)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_886bf223744e56fb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CopyProperties](https://wiki.libsdl.org/SDL3/SDL_CopyProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\CreateProperties`](../../docs/core_catalog/bindings/seq.lm2#L5426)

  Create a group of properties.

  **Result:** an ID for a new group of properties, or 0 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_CreateProperties`](../../docs/core_catalog/bindings/seq.lm2#L5426):**

  ```lm2
  seq\sdl\CreateProperties()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  All properties are automatically destroyed when SDL_Quit() is called.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_DestroyProperties

  </details>

  **C implementation:** [SDL_properties.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-156)

  Source: [SDL_properties.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-120) · [LMX adapter: seq.lm2:5419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5419) · [SDL_properties.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-134) · [LMX adapter: seq.lm2:5419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5419)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_904be658aca3f19d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateProperties](https://wiki.libsdl.org/SDL3/SDL_CreateProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\DestroyProperties`](../../docs/core_catalog/bindings/seq.lm2#L5072)

  Destroy a group of properties.

  **Call shape [`SDL_DestroyProperties`](../../docs/core_catalog/bindings/seq.lm2#L5072):**

  ```lm2
  seq\sdl\DestroyProperties(input_props)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  All properties are deleted and their cleanup functions will be called, if
  any.

  threadsafety: This function should not be called while these properties are
  locked or other threads might be setting or getting values
  from these properties.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateProperties

  </details>

  **C implementation:** [SDL_properties.c:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-812)

  Source: [SDL_properties.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-548) · [LMX adapter: seq.lm2:5067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5067) · [SDL_properties.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-564) · [LMX adapter: seq.lm2:5067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5067)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d714b83cbbedec7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_DestroyProperties](https://wiki.libsdl.org/SDL3/SDL_DestroyProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\EnumerateProperties`](../../docs/core_catalog/bindings/seq.lm2#L5127)

  Enumerate the properties contained in a group of properties.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_EnumerateProperties`](../../docs/core_catalog/bindings/seq.lm2#L5127):**

  ```lm2
  seq\sdl\EnumerateProperties(input_props input_callback input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The callback function is called for each property in the group of
  properties. The properties are locked during enumeration.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_properties.c:754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-754)

  Source: [SDL_properties.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-530) · [LMX adapter: seq.lm2:5116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5116) · [SDL_properties.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-546) · [LMX adapter: seq.lm2:5116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5116)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8190e5286692f2db).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_EnumerateProperties](https://wiki.libsdl.org/SDL3/SDL_EnumerateProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\GetBooleanProperty`](../../docs/core_catalog/bindings/seq.lm2#L5271)

  Get a boolean property from a group of properties.

  **Result:** the value of the property, or `default_value` if it is not set or
  not a boolean property.

  **Call shape [`SDL_GetBooleanProperty`](../../docs/core_catalog/bindings/seq.lm2#L5271):**

  ```lm2
  seq\sdl\GetBooleanProperty(input_props input_name input_default_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You can use SDL_GetPropertyType() to query whether the property exists and
  is a boolean property.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetPropertyType
  sa: SDL_HasProperty
  sa: SDL_SetBooleanProperty

  </details>

  **C implementation:** [SDL_properties.c:688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-688)

  Source: [SDL_properties.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-475) · [LMX adapter: seq.lm2:5260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5260) · [SDL_properties.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-495) · [LMX adapter: seq.lm2:5260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5260)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a6ee594c3da79c2b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetBooleanProperty](https://wiki.libsdl.org/SDL3/SDL_GetBooleanProperty) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\GetFloatProperty`](../../docs/core_catalog/bindings/seq.lm2#L5240)

  Get a floating point property from a group of properties.

  **Result:** the value of the property, or `default_value` if it is not set or
  not a float property.

  **Call shape [`SDL_GetFloatProperty`](../../docs/core_catalog/bindings/seq.lm2#L5240):**

  ```lm2
  seq\sdl\GetFloatProperty(input_props input_name input_default_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You can use SDL_GetPropertyType() to query whether the property exists and
  is a floating point property.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetPropertyType
  sa: SDL_HasProperty
  sa: SDL_SetFloatProperty

  </details>

  **C implementation:** [SDL_properties.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-644)

  Source: [SDL_properties.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-453) · [LMX adapter: seq.lm2:5229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5229) · [SDL_properties.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-473) · [LMX adapter: seq.lm2:5229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5229)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_23d0705623d0841a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetFloatProperty](https://wiki.libsdl.org/SDL3/SDL_GetFloatProperty) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\GetGlobalProperties`](../../docs/core_catalog/bindings/seq.lm2#L5433)

  Get the global SDL properties.

  **Result:** a valid property ID on success or 0 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetGlobalProperties`](../../docs/core_catalog/bindings/seq.lm2#L5433):**

  ```lm2
  seq\sdl\GetGlobalProperties()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_properties.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-142)

  Source: [SDL_properties.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-108) · [LMX adapter: seq.lm2:5419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5419) · [SDL_properties.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-118) · [LMX adapter: seq.lm2:5419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5419)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bef45b345cdc9803).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGlobalProperties](https://wiki.libsdl.org/SDL3/SDL_GetGlobalProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\GetNumberProperty`](../../docs/core_catalog/bindings/seq.lm2#L5178)

  Get a number property from a group of properties.

  **Result:** the value of the property, or `default_value` if it is not set or
  not a number property.

  **Call shape [`SDL_GetNumberProperty`](../../docs/core_catalog/bindings/seq.lm2#L5178):**

  ```lm2
  seq\sdl\GetNumberProperty(input_props input_name input_default_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You can use SDL_GetPropertyType() to query whether the property exists and
  is a number property.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetPropertyType
  sa: SDL_HasProperty
  sa: SDL_SetNumberProperty

  </details>

  **C implementation:** [SDL_properties.c:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-600)

  Source: [SDL_properties.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-431) · [LMX adapter: seq.lm2:5167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5167) · [SDL_properties.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-451) · [LMX adapter: seq.lm2:5167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5167)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_49639e86b91acb45).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetNumberProperty](https://wiki.libsdl.org/SDL3/SDL_GetNumberProperty) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\GetPointerProperty`](../../docs/core_catalog/bindings/seq.lm2#L5302)

  Get a pointer property from a group of properties.

  **Result:** the value of the property, or `default_value` if it is not set or
  not a pointer property.

  **Call shape [`SDL_GetPointerProperty`](../../docs/core_catalog/bindings/seq.lm2#L5302):**

  ```lm2
  seq\sdl\GetPointerProperty(input_props input_name input_default_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  By convention, the names of properties that SDL exposes on objects will
  start with "SDL.", and properties that SDL uses internally will start with
  "SDL.internal.". These should be considered read-only and should not be
  modified by applications.

  threadsafety: It is safe to call this function from any thread, although
  the data returned is not protected and could potentially be
  freed if you call SDL_SetPointerProperty() or
  SDL_ClearProperty() on these properties from another thread.
  If you need to avoid this, use SDL_LockProperties() and
  SDL_UnlockProperties().

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetBooleanProperty
  sa: SDL_GetFloatProperty
  sa: SDL_GetNumberProperty
  sa: SDL_GetPropertyType
  sa: SDL_GetStringProperty
  sa: SDL_HasProperty
  sa: SDL_SetPointerProperty

  </details>

  **C implementation:** [SDL_properties.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-508)

  Source: [SDL_properties.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-374) · [LMX adapter: seq.lm2:5291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5291) · [SDL_properties.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-405) · [LMX adapter: seq.lm2:5291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5291)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_487a4063721ab5d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetPointerProperty](https://wiki.libsdl.org/SDL3/SDL_GetPointerProperty) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\GetPropertyType`](../../docs/core_catalog/bindings/seq.lm2#L5141)

  Get the type of a property in a group of properties.

  **Result:** the type of the property, or SDL_PROPERTY_TYPE_INVALID if it is
  not set.

  **Call shape [`SDL_GetPropertyType`](../../docs/core_catalog/bindings/seq.lm2#L5141):**

  ```lm2
  seq\sdl\GetPropertyType(input_props input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_HasProperty

  </details>

  **C implementation:** [SDL_properties.c:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-479)

  Source: [SDL_properties.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-358) · [LMX adapter: seq.lm2:5132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5132) · [SDL_properties.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-372) · [LMX adapter: seq.lm2:5132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5132)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e00a8ba6c3d0a9cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetPropertyType](https://wiki.libsdl.org/SDL3/SDL_GetPropertyType) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\HasProperty`](../../docs/core_catalog/bindings/seq.lm2#L5162)

  Return whether a property exists in a group of properties.

  **Result:** true if the property exists, or false if it doesn't.

  **Call shape [`SDL_HasProperty`](../../docs/core_catalog/bindings/seq.lm2#L5162):**

  ```lm2
  seq\sdl\HasProperty(input_props input_name)
  ```

  <a id="worked-capi_41335ad8b39f8ea0"></a>
  **LMX example · `SDL_HasProperty`**

  Record the answer from `HasProperty` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := seq\sdl\HasProperty(props name)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetPropertyType

  </details>

  **C implementation:** [SDL_properties.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-474)

  Source: [SDL_properties.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-343) · [LMX adapter: seq.lm2:5145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5145) · [SDL_properties.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-356) · [LMX adapter: seq.lm2:5145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5145)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_41335ad8b39f8ea0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_HasProperty](https://wiki.libsdl.org/SDL3/SDL_HasProperty) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\LockProperties`](../../docs/core_catalog/bindings/seq.lm2#L5063)

  Lock a group of properties.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_LockProperties`](../../docs/core_catalog/bindings/seq.lm2#L5063):**

  ```lm2
  seq\sdl\LockProperties(input_props)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Obtain a multi-threaded lock for these properties. Other threads will wait
  while trying to lock these properties until they are unlocked. Properties
  must be unlocked before they are destroyed.

  The lock is automatically taken when setting individual properties, this
  function is only needed when you want to set several properties atomically
  or want to guarantee that properties being queried aren't freed in another
  thread.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_UnlockProperties

  </details>

  **C implementation:** [SDL_properties.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-286)

  Source: [SDL_properties.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-157) · [LMX adapter: seq.lm2:5056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5056) · [SDL_properties.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-179) · [LMX adapter: seq.lm2:5056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5056)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_adcd3ba84df2fdbb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_LockProperties](https://wiki.libsdl.org/SDL3/SDL_LockProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\UnlockProperties`](../../docs/core_catalog/bindings/seq.lm2#L5078)

  Unlock a group of properties.

  **Call shape [`SDL_UnlockProperties`](../../docs/core_catalog/bindings/seq.lm2#L5078):**

  ```lm2
  seq\sdl\UnlockProperties(input_props)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_LockProperties

  </details>

  **C implementation:** [SDL_properties.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-303)

  Source: [SDL_properties.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-181) · [LMX adapter: seq.lm2:5067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5067) · [SDL_properties.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-192) · [LMX adapter: seq.lm2:5067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5067)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d75e0e3ad3d4acc5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_UnlockProperties](https://wiki.libsdl.org/SDL3/SDL_UnlockProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\array_append`](../../docs/core_catalog/bindings/seq.lm2#L322)

  Append one array to the end of another, creating a new array in the process.

  **Result:** A new array containing the data from the two arrays passed in.

  **Call shape [`apr_array_append`](../../docs/core_catalog/bindings/seq.lm2#L322):**

  ```lm2
  seq\apr\array_append(input_p input_first input_second)
  ```

  **C implementation:** [apr_tables.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-213)

  Source: [apr_tables.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-199) · [LMX adapter: seq.lm2:311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-311) · [apr_tables.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-206) · [LMX adapter: seq.lm2:311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-311)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_12f730edb47f9831).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\array_cat`](../../docs/core_catalog/bindings/seq.lm2#L136)

  Concatenate two arrays together.

  **Call shape [`apr_array_cat`](../../docs/core_catalog/bindings/seq.lm2#L136):**

  ```lm2
  seq\apr\array_cat(input_dst input_src)
  ```

  **C implementation:** [apr_tables.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-143)

  Source: [apr_tables.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-168) · [LMX adapter: seq.lm2:129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-129) · [apr_tables.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-174) · [LMX adapter: seq.lm2:129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-129)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a806ec14dcd21d8c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\array_clear`](../../docs/core_catalog/bindings/seq.lm2#L602)

  Remove all elements from an array. As the underlying storage is allocated from a pool, no memory is freed by this operation, but is available for reuse.

  **Call shape [`apr_array_clear`](../../docs/core_catalog/bindings/seq.lm2#L602):**

  ```lm2
  seq\apr\array_clear(input_arr)
  ```

  **C implementation:** [apr_tables.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-93)

  Source: [apr_tables.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-160) · [LMX adapter: seq.lm2:596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-596) · [apr_tables.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-166) · [LMX adapter: seq.lm2:596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-596)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d8495f5f495dc06a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\array_copy`](../../docs/core_catalog/bindings/seq.lm2#L279)

  Copy the entire array. The alternate apr_array_copy_hdr() copies only the header, and arranges for the elements to be copied if (and only if) the code subsequently does a push or arraycat.

  **Result:** An exact copy of the array passed in

  **Call shape [`apr_array_copy`](../../docs/core_catalog/bindings/seq.lm2#L279):**

  ```lm2
  seq\apr\array_copy(input_p input_arr)
  ```

  **C implementation:** [apr_tables.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-168)

  Source: [apr_tables.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-177) · [LMX adapter: seq.lm2:269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-269) · [apr_tables.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-186) · [LMX adapter: seq.lm2:269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-269)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_6ce4f2cbf944e471).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\array_copy_hdr`](../../docs/core_catalog/bindings/seq.lm2#L288)

  Copy the headers of the array, and arrange for the elements to be copied if and only if the code subsequently does a push or arraycat. The alternate apr_array_copy() copies the *entire* array.

  **Result:** An exact copy of the array passed in

  **Call shape [`apr_array_copy_hdr`](../../docs/core_catalog/bindings/seq.lm2#L288):**

  ```lm2
  seq\apr\array_copy_hdr(input_p input_arr)
  ```

  **C implementation:** [apr_tables.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-199)

  Source: [apr_tables.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-188) · [LMX adapter: seq.lm2:269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-269) · [apr_tables.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-196) · [LMX adapter: seq.lm2:269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-269)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f93fd254360b10e0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\array_make`](../../docs/core_catalog/bindings/seq.lm2#L247)

  Create an array.

  **Result:** The new array

  **Call shape [`apr_array_make`](../../docs/core_catalog/bindings/seq.lm2#L247):**

  ```lm2
  seq\apr\array_make(input_p input_nelts input_elt_size)
  ```

  **C implementation:** [apr_tables.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-83)

  Source: [apr_tables.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-114) · [LMX adapter: seq.lm2:236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-236) · [apr_tables.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-121) · [LMX adapter: seq.lm2:236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-236)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ec8178bedba39003).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\array_pop`](../../docs/core_catalog/bindings/seq.lm2#L584)

  Remove an element from an array (as a first-in, last-out stack). If there are no elements in the array, NULL is returned.

  **Result:** Location of the element in the array.

  **Call shape [`apr_array_pop`](../../docs/core_catalog/bindings/seq.lm2#L584):**

  ```lm2
  seq\apr\array_pop(input_arr)
  ```

  **C implementation:** [apr_tables.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-98)

  Source: [apr_tables.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-152) · [LMX adapter: seq.lm2:576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-576) · [apr_tables.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-158) · [LMX adapter: seq.lm2:576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-576)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_08bc17debf0c4d3b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\array_push`](../../docs/core_catalog/bindings/seq.lm2#L592)

  Add a new element to an array (as a first-in, last-out stack). If there are no free spots in the array, then this function will allocate new space for the new element.

  **Result:** Location for the new element in the array.

  **Call shape [`apr_array_push`](../../docs/core_catalog/bindings/seq.lm2#L592):**

  ```lm2
  seq\apr\array_push(input_arr)
  ```

  **C implementation:** [apr_tables.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-107)

  Source: [apr_tables.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-124) · [LMX adapter: seq.lm2:576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-576) · [apr_tables.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-131) · [LMX adapter: seq.lm2:576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-576)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a65f7b06606b0c65).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\is_empty_array`](../../docs/core_catalog/bindings/seq.lm2#L702)

  Determine if the array is empty (either NULL or having no elements).

  **Result:** True if empty, False otherwise

  **Call shape [`apr_is_empty_array`](../../docs/core_catalog/bindings/seq.lm2#L702):**

  ```lm2
  seq\apr\is_empty_array(input_a)
  ```

  **C implementation:** [apr_tables.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-78)

  Source: [apr_tables.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-107) · [LMX adapter: seq.lm2:695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-695) · [apr_tables.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-112) · [LMX adapter: seq.lm2:695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-695)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_694533da2ba3c66f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\is_empty_table`](../../docs/core_catalog/bindings/seq.lm2#L714)

  Determine if the table is empty (either NULL or having no elements).

  **Result:** True if empty, False otherwise

  **Call shape [`apr_is_empty_table`](../../docs/core_catalog/bindings/seq.lm2#L714):**

  ```lm2
  seq\apr\is_empty_table(input_t)
  ```

  **C implementation:** [apr_tables.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-395)

  Source: [apr_tables.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-100) · [LMX adapter: seq.lm2:707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-707) · [apr_tables.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-105) · [LMX adapter: seq.lm2:707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-707)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4a9e6d7a999572b9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_add`](../../docs/core_catalog/bindings/seq.lm2#L481)

  Add data to a table, regardless of whether there is another element with the same key. When adding data, this function makes a copy of both the key and the value.

  **Call shape [`apr_table_add`](../../docs/core_catalog/bindings/seq.lm2#L481):**

  ```lm2
  seq\apr\table_add(input_t input_key input_val)
  ```

  **C implementation:** [apr_tables.c:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-790)

  Source: [apr_tables.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-338) · [LMX adapter: seq.lm2:471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-471) · [apr_tables.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-347) · [LMX adapter: seq.lm2:471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-471)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0b186a7aa0028107).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_addn`](../../docs/core_catalog/bindings/seq.lm2#L491)

  Add data to a table, regardless of whether there is another element with the same key. When adding data, this function does not make a copy of the key or the value, so care should be taken to ensure that the values will not change after they have been added.

  **Call shape [`apr_table_addn`](../../docs/core_catalog/bindings/seq.lm2#L491):**

  ```lm2
  seq\apr\table_addn(input_t input_key input_val)
  ```

  **C implementation:** [apr_tables.c:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-810)

  Source: [apr_tables.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-350) · [LMX adapter: seq.lm2:471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-471) · [apr_tables.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-360) · [LMX adapter: seq.lm2:471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-471)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_1d86e2408ff87add).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_clear`](../../docs/core_catalog/bindings/seq.lm2#L690)

  Delete all of the elements from a table.

  **Call shape [`apr_table_clear`](../../docs/core_catalog/bindings/seq.lm2#L690):**

  ```lm2
  seq\apr\table_clear(input_t)
  ```

  **C implementation:** [apr_tables.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-465)

  Source: [apr_tables.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-255) · [LMX adapter: seq.lm2:685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-685) · [apr_tables.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-259) · [LMX adapter: seq.lm2:685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-685)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_dc7a9d5abbebe46a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_clone`](../../docs/core_catalog/bindings/seq.lm2#L392)

  Create a new table whose contents are deep copied from the given table. A deep copy operation copies all fields, and makes copies of dynamically allocated memory pointed to by the fields.

  **Result:** A deep copy of the table passed in

  **Call shape [`apr_table_clone`](../../docs/core_catalog/bindings/seq.lm2#L392):**

  ```lm2
  seq\apr\table_clone(input_p input_t)
  ```

  **C implementation:** [apr_tables.c:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-434)

  Source: [apr_tables.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-244) · [LMX adapter: seq.lm2:382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-382) · [apr_tables.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-252) · [LMX adapter: seq.lm2:382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-382)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_baf2ce631863eb23).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_compress`](../../docs/core_catalog/bindings/seq.lm2#L557)

  Eliminate redundant entries in a table by either overwriting or merging duplicates.

  **Call shape [`apr_table_compress`](../../docs/core_catalog/bindings/seq.lm2#L557):**

  ```lm2
  seq\apr\table_compress(input_t input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  When merging duplicates, the two values are concatenated,
  separated by the string ", ".

  </details>

  **C implementation:** [apr_tables.c:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-1096)

  Source: [apr_tables.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-488) · [LMX adapter: seq.lm2:549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-549) · [apr_tables.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-499) · [LMX adapter: seq.lm2:549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-549)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c9b8fa503766bb28).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_copy`](../../docs/core_catalog/bindings/seq.lm2#L400)

  Create a new table and copy another table into it.

  **Result:** A copy of the table passed in

  **Call shape [`apr_table_copy`](../../docs/core_catalog/bindings/seq.lm2#L400):**

  ```lm2
  seq\apr\table_copy(input_p input_t)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: The table keys and respective values are not copied

  </details>

  **C implementation:** [apr_tables.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-412)

  Source: [apr_tables.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-234) · [LMX adapter: seq.lm2:382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-382) · [apr_tables.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-241) · [LMX adapter: seq.lm2:382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-382)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ff482533b6a62fc5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_do`](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_bd5e5f28cadf9be7)

  Iterate over a table running the provided function once for every element in the table. The varargs array must be a list of zero or more (char *) keys followed by a NULL pointer. If zero keys are given, the `comp` function will be invoked for every element in the table. Otherwise, the function is invoked only for those elements matching the keys specified.

  **Result:** FALSE if one of the comp() iterations returned zero; TRUE if all
  iterations returned non-zero

  **Call form `apr_table_do`:** variadic arguments require a finite typed specialization

  <details>
  <summary>Details from the library documentation</summary>

  If an invocation of the `comp` function returns zero,
  iteration will continue using the next specified key, if any.

  ... A varargs array of zero or more (char *) keys followed by NULL

  see: apr_table_do_callback_fn_t @see apr_table_vdo

  </details>

  **C implementation:** [apr_tables.c:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-918)

  Source: [apr_tables.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-388) · [LMX description: platform_extra_apr.lmx:776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr.lmx&lang=en#line-776) · [apr_tables.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-407) · [LMX description: platform_extra_apr.lmx:776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr.lmx&lang=en#line-776)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_bd5e5f28cadf9be7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_elts`](../../docs/core_catalog/bindings/seq.lm2#L725)

  Get the elements from a table.

  **Result:** An array containing the contents of the table

  **Call shape [`apr_table_elts`](../../docs/core_catalog/bindings/seq.lm2#L725):**

  ```lm2
  seq\apr\table_elts(input_t)
  ```

  **C implementation:** [apr_tables.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-390)

  Source: [apr_tables.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-93) · [LMX adapter: seq.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-718) · [apr_tables.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-98) · [LMX adapter: seq.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-718)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_23f6e39c03c5bfdf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_get`](../../docs/core_catalog/bindings/seq.lm2#L571)

  Get the value associated with a given key from the table. After this call, the data is still in the table.

  **Result:** The value associated with the key, or NULL if the key does not exist.

  **Call shape [`apr_table_get`](../../docs/core_catalog/bindings/seq.lm2#L571):**

  ```lm2
  seq\apr\table_get(input_t input_key)
  ```

  **C implementation:** [apr_tables.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-471)

  Source: [apr_tables.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-261) · [LMX adapter: seq.lm2:562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-562) · [apr_tables.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-268) · [LMX adapter: seq.lm2:562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-562)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a57c5c75fb227616).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_getm`](../../docs/core_catalog/bindings/seq.lm2#L417)

  Get values associated with a given key from the table. If more than one value exists, return a comma separated list of values. After this call, the data is still in the table.

  **Result:** The value associated with the key, or NULL if the key does not exist.

  **Call shape [`apr_table_getm`](../../docs/core_catalog/bindings/seq.lm2#L417):**

  ```lm2
  seq\apr\table_getm(input_p input_t input_key)
  ```

  **C implementation:** [apr_tables.c:1280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-1280)

  Source: [apr_tables.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-270) · [LMX adapter: seq.lm2:405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-405) · [apr_tables.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-279) · [LMX adapter: seq.lm2:405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-405)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_156197f95e4362cc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_make`](../../docs/core_catalog/bindings/seq.lm2#L231)

  Make a new table.

  **Result:** The new table.

  **Call shape [`apr_table_make`](../../docs/core_catalog/bindings/seq.lm2#L231):**

  ```lm2
  seq\apr\table_make(input_p input_nelts)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: This table can only store text data

  </details>

  **C implementation:** [apr_tables.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-400)

  Source: [apr_tables.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-225) · [LMX adapter: seq.lm2:222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-222) · [apr_tables.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-232) · [LMX adapter: seq.lm2:222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-222)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_87a7fbc53448997b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_merge`](../../docs/core_catalog/bindings/seq.lm2#L501)

  Add data to a table by merging the value with data that has already been stored. The merging is done by concatenating the two values, separated by the string ", ". If the key is not found, then this function acts like apr_table_add()

  **Call shape [`apr_table_merge`](../../docs/core_catalog/bindings/seq.lm2#L501):**

  ```lm2
  seq\apr\table_merge(input_t input_key input_val)
  ```

  **C implementation:** [apr_tables.c:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-698)

  Source: [apr_tables.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-314) · [LMX adapter: seq.lm2:471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-471) · [apr_tables.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-323) · [LMX adapter: seq.lm2:471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-471)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_01847e0abbc1806d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_mergen`](../../docs/core_catalog/bindings/seq.lm2#L511)

  Add data to a table by merging the value with data that has already been stored. The merging is done by concatenating the two values, separated by the string ", ". If the key is not found, then this function acts like apr_table_addn()

  **Call shape [`apr_table_mergen`](../../docs/core_catalog/bindings/seq.lm2#L511):**

  ```lm2
  seq\apr\table_mergen(input_t input_key input_val)
  ```

  **C implementation:** [apr_tables.c:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-735)

  Source: [apr_tables.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-326) · [LMX adapter: seq.lm2:471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-471) · [apr_tables.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-335) · [LMX adapter: seq.lm2:471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-471)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_97036fed819452a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_overlap`](../../docs/core_catalog/bindings/seq.lm2#L544)

  Conceptually, apr_table_overlap does this:

  **Call shape [`apr_table_overlap`](../../docs/core_catalog/bindings/seq.lm2#L544):**

  ```lm2
  seq\apr\table_overlap(input_a input_b input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  apr_array_header_t *barr = apr_table_elts(b);
  apr_table_entry_t *belt = (apr_table_entry_t *)barr->elts;
  int i;

  for (i = 0; i < barr->nelts; ++i) {
  if (flags & APR_OVERLAP_TABLES_MERGE) {
  apr_table_mergen(a, belt[i].key, belt[i].val);
  }
  else if (flags & APR_OVERLAP_TABLES_ADD) {
  apr_table_addn(a, belt[i].key, belt[i].val);
  }
  else {
  apr_table_setn(a, belt[i].key, belt[i].val);
  }
  }

  Except that it is more efficient (less space and cpu-time) especially
  when b has many elements.

  Notice the assumptions on the keys and values in b -- they must be
  in an ancestor of a's pool.  In practice b and a are usually from
  the same pool.

  </details>

  **C implementation:** [apr_tables.c:1233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-1233)

  Source: [apr_tables.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-456) · [LMX adapter: seq.lm2:534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-534) · [apr_tables.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-485) · [LMX adapter: seq.lm2:534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-534)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b6d9e668c8bd83cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_overlay`](../../docs/core_catalog/bindings/seq.lm2#L433)

  Merge two tables into one new table.

  **Result:** A new table containing all of the data from the two passed in

  **Call shape [`apr_table_overlay`](../../docs/core_catalog/bindings/seq.lm2#L433):**

  ```lm2
  seq\apr\table_overlay(input_p input_overlay input_base)
  ```

  **C implementation:** [apr_tables.c:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-843)

  Source: [apr_tables.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-363) · [LMX adapter: seq.lm2:422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-422) · [apr_tables.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-370) · [LMX adapter: seq.lm2:422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-422)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3d45fa020f8cf79a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_set`](../../docs/core_catalog/bindings/seq.lm2#L520)

  Add a key/value pair to a table. If another element already exists with the same key, this will overwrite the old data. When adding data, this function makes a copy of both the key and the value.

  **Call shape [`apr_table_set`](../../docs/core_catalog/bindings/seq.lm2#L520):**

  ```lm2
  seq\apr\table_set(input_t input_key input_val)
  ```

  **C implementation:** [apr_tables.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-500)

  Source: [apr_tables.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-282) · [LMX adapter: seq.lm2:471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-471) · [apr_tables.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-291) · [LMX adapter: seq.lm2:471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-471)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_456a6b06fd8aa13f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_setn`](../../docs/core_catalog/bindings/seq.lm2#L529)

  Add a key/value pair to a table. If another element already exists with the same key, this will overwrite the old data.

  **Call shape [`apr_table_setn`](../../docs/core_catalog/bindings/seq.lm2#L529):**

  ```lm2
  seq\apr\table_setn(input_t input_key input_val)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: When adding data, this function does not make a copy of the key or
  the value, so care should be taken to ensure that the values will
  not change after they have been added..

  </details>

  **C implementation:** [apr_tables.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-572)

  Source: [apr_tables.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-294) · [LMX adapter: seq.lm2:471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-471) · [apr_tables.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-304) · [LMX adapter: seq.lm2:471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-471)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_9ab1abdeab615ef7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_unset`](../../docs/core_catalog/bindings/seq.lm2#L466)

  Remove data from the table.

  **Call shape [`apr_table_unset`](../../docs/core_catalog/bindings/seq.lm2#L466):**

  ```lm2
  seq\apr\table_unset(input_t input_key)
  ```

  **C implementation:** [apr_tables.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-644)

  Source: [apr_tables.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-307) · [LMX adapter: seq.lm2:459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-459) · [apr_tables.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-312) · [LMX adapter: seq.lm2:459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-459)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_6464c2e6aeb95325).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_vdo`](../../docs/core_catalog/bindings/seq.lm2#L454)

  Iterate over a table running the provided function once for every element in the table. The `vp` varargs parameter must be a list of zero or more (char *) keys followed by a NULL pointer. If zero keys are given, the `comp` function will be invoked for every element in the table. Otherwise, the function is invoked only for those elements matching the keys specified.

  **Result:** FALSE if one of the comp() iterations returned zero; TRUE if all
  iterations returned non-zero

  **Call shape [`apr_table_vdo`](../../docs/core_catalog/bindings/seq.lm2#L454):**

  ```lm2
  seq\apr\table_vdo(input_comp input_rec input_t input_vp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If an invocation of the `comp` function returns zero,
  iteration will continue using the next specified key, if any.

  see: apr_table_do_callback_fn_t @see apr_table_do

  </details>

  **C implementation:** [apr_tables.c:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-961)

  Source: [apr_tables.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-414) · [LMX adapter: seq.lm2:438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-438) · [apr_tables.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-433) · [LMX adapter: seq.lm2:438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-438)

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

- [`seq\SetBooleanProperty`](../../docs/core_catalog/bindings/seq.lm2#L5286)

  Set a boolean property in a group of properties.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetBooleanProperty`](../../docs/core_catalog/bindings/seq.lm2#L5286):**

  ```lm2
  seq\sdl\SetBooleanProperty(input_props input_name input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetBooleanProperty

  </details>

  **C implementation:** [SDL_properties.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-463)

  Source: [SDL_properties.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-326) · [LMX adapter: seq.lm2:5275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5275) · [SDL_properties.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-341) · [LMX adapter: seq.lm2:5275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5275)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d62ff2c14628e7f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetBooleanProperty](https://wiki.libsdl.org/SDL3/SDL_SetBooleanProperty) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\SetFloatProperty`](../../docs/core_catalog/bindings/seq.lm2#L5255)

  Set a floating point property in a group of properties.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetFloatProperty`](../../docs/core_catalog/bindings/seq.lm2#L5255):**

  ```lm2
  seq\sdl\SetFloatProperty(input_props input_name input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetFloatProperty

  </details>

  **C implementation:** [SDL_properties.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-452)

  Source: [SDL_properties.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-309) · [LMX adapter: seq.lm2:5244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5244) · [SDL_properties.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-324) · [LMX adapter: seq.lm2:5244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5244)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f0d57304edf41b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetFloatProperty](https://wiki.libsdl.org/SDL3/SDL_SetFloatProperty) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\SetNumberProperty`](../../docs/core_catalog/bindings/seq.lm2#L5193)

  Set an integer property in a group of properties.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetNumberProperty`](../../docs/core_catalog/bindings/seq.lm2#L5193):**

  ```lm2
  seq\sdl\SetNumberProperty(input_props input_name input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetNumberProperty

  </details>

  **C implementation:** [SDL_properties.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-441)

  Source: [SDL_properties.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-292) · [LMX adapter: seq.lm2:5182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5182) · [SDL_properties.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-307) · [LMX adapter: seq.lm2:5182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5182)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_453eeb780529228d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetNumberProperty](https://wiki.libsdl.org/SDL3/SDL_SetNumberProperty) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\SetPointerProperty`](../../docs/core_catalog/bindings/seq.lm2#L5317)

  Set a pointer property in a group of properties.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetPointerProperty`](../../docs/core_catalog/bindings/seq.lm2#L5317):**

  ```lm2
  seq\sdl\SetPointerProperty(input_props input_name input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetPointerProperty
  sa: SDL_HasProperty
  sa: SDL_SetBooleanProperty
  sa: SDL_SetFloatProperty
  sa: SDL_SetNumberProperty
  sa: SDL_SetPointerPropertyWithCleanup
  sa: SDL_SetStringProperty

  </details>

  **C implementation:** [SDL_properties.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-381)

  Source: [SDL_properties.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-249) · [LMX adapter: seq.lm2:5306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5306) · [SDL_properties.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-270) · [LMX adapter: seq.lm2:5306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5306)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4b705258b5d0e42d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetPointerProperty](https://wiki.libsdl.org/SDL3/SDL_SetPointerProperty) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\SetPointerPropertyWithCleanup`](../../docs/core_catalog/bindings/seq.lm2#L5339)

  Set a pointer property in a group of properties with a cleanup function that is called when the property is deleted.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetPointerPropertyWithCleanup`](../../docs/core_catalog/bindings/seq.lm2#L5339):**

  ```lm2
  seq\sdl\SetPointerPropertyWithCleanup(input_props input_name input_value input_cleanup input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The cleanup function is also called if setting the property fails for any
  reason.

  For simply setting basic data types, like numbers, bools, or strings, use
  SDL_SetNumberProperty, SDL_SetBooleanProperty, or SDL_SetStringProperty
  instead, as those functions will handle cleanup on your behalf. This
  function is only for more complex, custom data.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetPointerProperty
  sa: SDL_SetPointerProperty
  sa: SDL_CleanupPropertyCallback

  </details>

  **C implementation:** [SDL_properties.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-355)

  Source: [SDL_properties.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-218) · [LMX adapter: seq.lm2:5322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5322) · [SDL_properties.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-247) · [LMX adapter: seq.lm2:5322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5322)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e8f06e1bf0c2fd07).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetPointerPropertyWithCleanup](https://wiki.libsdl.org/SDL3/SDL_SetPointerPropertyWithCleanup) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\SetStringProperty`](../../docs/core_catalog/bindings/seq.lm2#L5224)

  Set a string property in a group of properties.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetStringProperty`](../../docs/core_catalog/bindings/seq.lm2#L5224):**

  ```lm2
  seq\sdl\SetStringProperty(input_props input_name input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function makes a copy of the string; the caller does not have to
  preserve the data after this call completes.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetStringProperty

  </details>

  **C implementation:** [SDL_properties.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-420)

  Source: [SDL_properties.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-272) · [LMX adapter: seq.lm2:5213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5213) · [SDL_properties.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-290) · [LMX adapter: seq.lm2:5213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5213)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_46eac1d90749d2e4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetStringProperty](https://wiki.libsdl.org/SDL3/SDL_SetStringProperty) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\bucket_file_set_buf_size`](../../docs/core_catalog/bindings/seq.lm2#L1152)

  Set the size of the read buffer allocated by a FILE bucket (default is `APR_BUCKET_BUFF_SIZE`) memory-mapping is disabled only) Relevant/used only when memory-mapping is disabled (@see apr_bucket_file_enable_mmap)

  **Result:** APR_SUCCESS normally, or an error code if the operation fails

  **Call shape [`apr_bucket_file_set_buf_size`](../../docs/core_catalog/bindings/seq.lm2#L1152):**

  ```lm2
  seq\apr_util\bucket_file_set_buf_size(input_b input_size)
  ```

  **C implementation:** [apr_buckets_file.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_file.c&lang=en#line-199)

  Source: [apr_buckets.h:1582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1582) · [LMX adapter: seq.lm2:1142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1142) · [apr_buckets.h:1592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1592) · [LMX adapter: seq.lm2:1142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1142)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_58719e0168f97e21).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\hash_clear`](../../docs/core_catalog/bindings/seq.lm2#L668)

  Clear any key/value pairs in the hash table.

  **Call shape [`apr_hash_clear`](../../docs/core_catalog/bindings/seq.lm2#L668):**

  ```lm2
  seq\apr\hash_clear(input_ht)
  ```

  **C implementation:** [apr_hash.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=en#line-407)

  Source: [apr_hash.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=en#line-198) · [LMX adapter: seq.lm2:663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-663) · [apr_hash.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=en#line-202) · [LMX adapter: seq.lm2:663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-663)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ae0e1cb0f7483546).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_copy`](../../docs/core_catalog/bindings/seq.lm2#L336)

  Make a copy of a hash table Makes a shallow copy

  **Result:** The hash table just created

  **Call shape [`apr_hash_copy`](../../docs/core_catalog/bindings/seq.lm2#L336):**

  ```lm2
  seq\apr\hash_copy(input_pool input_h)
  ```

  **C implementation:** [apr_hash.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=en#line-324)

  Source: [apr_hash.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=en#line-89) · [LMX adapter: seq.lm2:327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-327) · [apr_hash.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=en#line-96) · [LMX adapter: seq.lm2:327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-327)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_8040cde72831c5c5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_count`](../../docs/core_catalog/bindings/seq.lm2#L659)

  Get the number of key/value pairs in the hash table.

  **Result:** The number of key/value pairs in the hash table.

  **Call shape [`apr_hash_count`](../../docs/core_catalog/bindings/seq.lm2#L659):**

  ```lm2
  seq\apr\hash_count(input_ht)
  ```

  **C implementation:** [apr_hash.c:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=en#line-402)

  Source: [apr_hash.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=en#line-191) · [LMX adapter: seq.lm2:652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-652) · [apr_hash.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=en#line-196) · [LMX adapter: seq.lm2:652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-652)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3abbbeae1e474cb4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_do`](../../docs/core_catalog/bindings/seq.lm2#L153)

  Iterate over a hash table running the provided function once for every element in the hash table. The `comp` function will be invoked for every element in the hash table.

  **Result:** FALSE if one of the comp() iterations returned zero; TRUE if all
  iterations returned non-zero

  **Call shape [`apr_hash_do`](../../docs/core_catalog/bindings/seq.lm2#L153):**

  ```lm2
  seq\apr\hash_do(input_comp input_rec input_ht)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: apr_hash_do_callback_fn_t

  </details>

  **C implementation:** [apr_hash.c:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=en#line-527)

  Source: [apr_hash.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=en#line-257) · [LMX adapter: seq.lm2:141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-141) · [apr_hash.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=en#line-269) · [LMX adapter: seq.lm2:141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-141)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_72cffc27c1115af5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_first`](../../docs/core_catalog/bindings/seq.lm2#L264)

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

  **Call shape [`apr_hash_first`](../../docs/core_catalog/bindings/seq.lm2#L264):**

  ```lm2
  seq\apr\hash_first(input_p input_ht)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Example:

  </details>

  **C implementation:** [apr_hash.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=en#line-140)

  Source: [apr_hash.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=en#line-121) · [LMX adapter: seq.lm2:252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-252) · [apr_hash.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=en#line-148) · [LMX adapter: seq.lm2:252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-252)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4d92d2fd83c6a60e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_get`](../../docs/core_catalog/bindings/seq.lm2#L186)

  Look up the value associated with a key in a hash table.

  **Result:** Returns NULL if the key is not present.

  **Call shape [`apr_hash_get`](../../docs/core_catalog/bindings/seq.lm2#L186):**

  ```lm2
  seq\apr\hash_get(input_ht input_key input_klen)
  ```

  **C implementation:** [apr_hash.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=en#line-362)

  Source: [apr_hash.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=en#line-111) · [LMX adapter: seq.lm2:175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-175) · [apr_hash.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=en#line-118) · [LMX adapter: seq.lm2:175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-175)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ca121922ef57bf4f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_make`](../../docs/core_catalog/bindings/seq.lm2#L680)

  Create a hash table.

  **Result:** The hash table just created

  **Call shape [`apr_hash_make`](../../docs/core_catalog/bindings/seq.lm2#L680):**

  ```lm2
  seq\apr\hash_make(input_pool)
  ```

  **C implementation:** [apr_hash.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=en#line-96)

  Source: [apr_hash.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=en#line-73) · [LMX adapter: seq.lm2:673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-673) · [apr_hash.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=en#line-78) · [LMX adapter: seq.lm2:673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-673)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_beac14c3a147531e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_make_custom`](../../docs/core_catalog/bindings/seq.lm2#L217)

  Create a hash table with a custom hash function

  **Result:** The hash table just created

  **Call shape [`apr_hash_make_custom`](../../docs/core_catalog/bindings/seq.lm2#L217):**

  ```lm2
  seq\apr\hash_make_custom(input_pool input_hash_func)
  ```

  **C implementation:** [apr_hash.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=en#line-114)

  Source: [apr_hash.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=en#line-80) · [LMX adapter: seq.lm2:208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-208) · [apr_hash.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=en#line-86) · [LMX adapter: seq.lm2:208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-208)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f5b411137a6b1ad1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_merge`](../../docs/core_catalog/bindings/seq.lm2#L377)

  Merge two hash tables into one new hash table. If the same key is present in both tables, call the supplied merge function to produce a merged value for the key in the new table. Both hash tables must use the same hash function.

  **Result:** A new hash table containing all of the data from the two passed in

  **Call shape [`apr_hash_merge`](../../docs/core_catalog/bindings/seq.lm2#L377):**

  ```lm2
  seq\apr\hash_merge(input_p input_h1 input_h2 input_merger input_data)
  ```

  **C implementation:** [apr_hash.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=en#line-421)

  Source: [apr_hash.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=en#line-217) · [LMX adapter: seq.lm2:358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-358) · [apr_hash.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=en#line-231) · [LMX adapter: seq.lm2:358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-358)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_54ec0da7d783f923).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_next`](../../docs/core_catalog/bindings/seq.lm2#L614)

  Continue iterating over the entries in a hash table.

  **Result:** a pointer to the updated iteration state.  NULL if there are no more
  entries.

  **Call shape [`apr_hash_next`](../../docs/core_catalog/bindings/seq.lm2#L614):**

  ```lm2
  seq\apr\hash_next(input_hi)
  ```

  **C implementation:** [apr_hash.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=en#line-127)

  Source: [apr_hash.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=en#line-150) · [LMX adapter: seq.lm2:607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-607) · [apr_hash.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=en#line-156) · [LMX adapter: seq.lm2:607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-607)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ed19e17ca820ddc0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_overlay`](../../docs/core_catalog/bindings/seq.lm2#L353)

  Merge two hash tables into one new hash table. The values of the overlay hash override the values of the base if both have the same key. Both hash tables must use the same hash function.

  **Result:** A new hash table containing all of the data from the two passed in

  **Call shape [`apr_hash_overlay`](../../docs/core_catalog/bindings/seq.lm2#L353):**

  ```lm2
  seq\apr\hash_overlay(input_p input_overlay input_base)
  ```

  **C implementation:** [apr_hash.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=en#line-414)

  Source: [apr_hash.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=en#line-204) · [LMX adapter: seq.lm2:341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-341) · [apr_hash.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=en#line-213) · [LMX adapter: seq.lm2:341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-341)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f9f4864d3b10d2f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_set`](../../docs/core_catalog/bindings/seq.lm2#L203)

  Associate a value with a key in a hash table. If the value is NULL the hash entry is deleted. The key is stored as is, and so must have a lifetime at least as long as the hash table's pool.

  **Call shape [`apr_hash_set`](../../docs/core_catalog/bindings/seq.lm2#L203):**

  ```lm2
  seq\apr\hash_set(input_ht input_key input_klen input_val)
  ```

  **C implementation:** [apr_hash.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=en#line-374)

  Source: [apr_hash.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=en#line-99) · [LMX adapter: seq.lm2:191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-191) · [apr_hash.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=en#line-108) · [LMX adapter: seq.lm2:191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-191)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_7b5b408b917fc627).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_this`](../../docs/core_catalog/bindings/seq.lm2#L170)

  Get the current entry's details from the iteration state. The return pointers should point to a variable that will be set to the corresponding data, or they may be NULL if the data isn't interesting.

  **Call shape [`apr_hash_this`](../../docs/core_catalog/bindings/seq.lm2#L170):**

  ```lm2
  seq\apr\hash_this(input_hi input_key input_klen input_val)
  ```

  **C implementation:** [apr_hash.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=en#line-155)

  Source: [apr_hash.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=en#line-158) · [LMX adapter: seq.lm2:158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-158) · [apr_hash.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=en#line-167) · [LMX adapter: seq.lm2:158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-158)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_169e0646294fbf4d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_this_key`](../../docs/core_catalog/bindings/seq.lm2#L636)

  Get the current entry's key from the iteration state.

  **Result:** The pointer to the key

  **Call shape [`apr_hash_this_key`](../../docs/core_catalog/bindings/seq.lm2#L636):**

  ```lm2
  seq\apr\hash_this_key(input_hi)
  ```

  **C implementation:** [apr_hash.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=en#line-165)

  Source: [apr_hash.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=en#line-170) · [LMX adapter: seq.lm2:629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-629) · [apr_hash.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=en#line-175) · [LMX adapter: seq.lm2:629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-629)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_45b03df6b0cd8b54).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_this_key_len`](../../docs/core_catalog/bindings/seq.lm2#L625)

  Get the current entry's key length from the iteration state.

  **Result:** The key length

  **Call shape [`apr_hash_this_key_len`](../../docs/core_catalog/bindings/seq.lm2#L625):**

  ```lm2
  seq\apr\hash_this_key_len(input_hi)
  ```

  <a id="worked-capi_7c0ae68a74e0cf63"></a>
  **LMX example · `apr_hash_this_key_len`**

  Collect the inputs of `hash_this_key_len` in one method description.

  ```lm2
  ReadHashThisKeyLen:
      @seq\apr\apr_hash_index_t: hi
      return: seq\apr\apr_ssize_t
      run:
          return: seq\apr\hash_this_key_len(hi)
  ```

  Calling `run` yields a `apr_ssize_t` value that another method of the same input type can receive.

  **C implementation:** [apr_hash.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=en#line-173)

  Source: [apr_hash.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=en#line-177) · [LMX adapter: seq.lm2:618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-618) · [apr_hash.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=en#line-182) · [LMX adapter: seq.lm2:618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-618)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_7c0ae68a74e0cf63).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_this_val`](../../docs/core_catalog/bindings/seq.lm2#L647)

  Get the current entry's value from the iteration state.

  **Result:** The pointer to the value

  **Call shape [`apr_hash_this_val`](../../docs/core_catalog/bindings/seq.lm2#L647):**

  ```lm2
  seq\apr\hash_this_val(input_hi)
  ```

  **C implementation:** [apr_hash.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=en#line-181)

  Source: [apr_hash.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=en#line-184) · [LMX adapter: seq.lm2:640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-640) · [apr_hash.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=en#line-189) · [LMX adapter: seq.lm2:640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-640)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_e08e2974b22f92b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hashfunc_default`](../../docs/core_catalog/bindings/seq.lm2#L124)

  The default hash function.

  **Call shape [`apr_hashfunc_default`](../../docs/core_catalog/bindings/seq.lm2#L124):**

  ```lm2
  seq\apr\hashfunc_default(input_key input_klen)
  ```

  **C implementation:** [apr_hash.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=en#line-270)

  Source: [apr_hash.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=en#line-67) · [LMX adapter: seq.lm2:115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-115) · [apr_hash.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=en#line-70) · [LMX adapter: seq.lm2:115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-115)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d934674398779f9b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\bgzf_set_cache_size`](../../docs/core_catalog/bindings/seq.lm2#L3455)

  Set the cache size. Only effective when compiled with -DBGZF_CACHE.

  **Call shape [`bgzf_set_cache_size`](../../docs/core_catalog/bindings/seq.lm2#L3455):**

  ```lm2
  seq\klib\bgzf_set_cache_size(input_fp input_size)
  ```

  **C implementation:** [bgzf.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-455)

  Source: [bgzf.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-157) · [LMX adapter: seq.lm2:3448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3448) · [bgzf.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-163) · [LMX adapter: seq.lm2:3448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3448)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_c133e6ae9c5c5404).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: bgzf.h:163 (klib: bgzf_set_cache_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-163) · [LMX adapter: seq.lm2:3448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3448)

- [`seq\c_basehash_n`](../../docs/core_catalog/bindings/seq.lm2#L6228)

  General functions

  **Call shape [`c_basehash_n`](../../docs/core_catalog/bindings/seq.lm2#L6228):**

  ```lm2
  seq\stc\c_basehash_n(input_key input_len)
  ```

  **Implementation in header:** [common.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=en#line-240) · [LMX adapter: seq.lm2:6220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6220)

  Source: [common.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=en#line-238) · [LMX adapter: seq.lm2:6220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6220) · [common.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=en#line-240) · [LMX adapter: seq.lm2:6220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6220)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_38783cc945abaa7f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\c_hash_n`](../../docs/core_catalog/bindings/seq.lm2#L6234)

  **Call shape [`c_hash_n`](../../docs/core_catalog/bindings/seq.lm2#L6234):**

  ```lm2
  seq\stc\c_hash_n(input_key input_len)
  ```

  **Implementation in header:** [common.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=en#line-254) · [LMX adapter: seq.lm2:6220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6220)

  Source: [common.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=en#line-254) · [LMX adapter: seq.lm2:6220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6220)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_51fdf6d81b52c5ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\c_hash_str`](../../docs/core_catalog/bindings/seq.lm2#L5803)

  **Call shape [`c_hash_str`](../../docs/core_catalog/bindings/seq.lm2#L5803):**

  ```lm2
  seq\stc\c_hash_str(input_str)
  ```

  **Implementation in header:** [common.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=en#line-263) · [LMX adapter: seq.lm2:5798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5798)

  Source: [common.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=en#line-263) · [LMX adapter: seq.lm2:5798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5798)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_df58763885a12638).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cbits_set_all`](../../docs/core_catalog/bindings/seq.lm2#L6444)

  **Call shape [`cbits_set_all`](../../docs/core_catalog/bindings/seq.lm2#L6444):**

  ```lm2
  seq\stc\cbits_set_all(input_self input_value)
  ```

  **Implementation in header:** [cbits.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-251) · [LMX adapter: seq.lm2:6438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6438)

  Source: [cbits.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-200) · [LMX adapter: seq.lm2:6438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6438)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_fdef4e120a886653).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cbits_set_pattern`](../../docs/core_catalog/bindings/seq.lm2#L6455)

  **Call shape [`cbits_set_pattern`](../../docs/core_catalog/bindings/seq.lm2#L6455):**

  ```lm2
  seq\stc\cbits_set_pattern(input_self input_pattern)
  ```

  **Implementation in header:** [cbits.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-254) · [LMX adapter: seq.lm2:6449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6449)

  Source: [cbits.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-201) · [LMX adapter: seq.lm2:6449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6449)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_15f6c44e5086d162).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\csview_hash`](../../docs/core_catalog/bindings/seq.lm2#L7045)

  **Call shape [`csview_hash`](../../docs/core_catalog/bindings/seq.lm2#L7045):**

  ```lm2
  seq\stc\csview_hash(input_self)
  ```

  **Implementation in header:** [csview.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-58) · [LMX adapter: seq.lm2:7040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7040)

  Source: [csview.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-58) · [LMX adapter: seq.lm2:7040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7040)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_9ca189933ffa8260).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:58 (stc: csview_hash)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-58) · [LMX adapter: seq.lm2:7040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7040)

- [`seq\ke_set_default_func`](../../docs/core_catalog/bindings/seq.lm2#L4406)

  set default math functions

  **Call shape [`ke_set_default_func`](../../docs/core_catalog/bindings/seq.lm2#L4406):**

  ```lm2
  seq\klib\ke_set_default_func(input_ke)
  ```

  **C implementation:** [kexpr.c:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-494)

  Source: [kexpr.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-50) · [LMX adapter: seq.lm2:4400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4400) · [kexpr.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-51) · [LMX adapter: seq.lm2:4400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4400)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_c079b72b7b7175ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_set_int`](../../docs/core_catalog/bindings/seq.lm2#L3911)

  set a variable to integer value and return the occurrence of the variable

  **Call shape [`ke_set_int`](../../docs/core_catalog/bindings/seq.lm2#L3911):**

  ```lm2
  seq\klib\ke_set_int(input_ke input_var input_x)
  ```

  **C implementation:** [kexpr.c:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-432)

  Source: [kexpr.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-37) · [LMX adapter: seq.lm2:3901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3901) · [kexpr.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-38) · [LMX adapter: seq.lm2:3901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3901)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_c7f2bd29dd19f81a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_set_real`](../../docs/core_catalog/bindings/seq.lm2#L3896)

  set a variable to real value and return the occurrence of the variable

  **Call shape [`ke_set_real`](../../docs/core_catalog/bindings/seq.lm2#L3896):**

  ```lm2
  seq\klib\ke_set_real(input_ke input_var input_x)
  ```

  **C implementation:** [kexpr.c:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-444)

  Source: [kexpr.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-40) · [LMX adapter: seq.lm2:3886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3886) · [kexpr.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-41) · [LMX adapter: seq.lm2:3886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3886)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_2152d7fcafceb936).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_set_real_func1`](../../docs/core_catalog/bindings/seq.lm2#L3926)

  set a user-defined function

  **Call shape [`ke_set_real_func1`](../../docs/core_catalog/bindings/seq.lm2#L3926):**

  ```lm2
  seq\klib\ke_set_real_func1(input_ke input_name input_func)
  ```

  **C implementation:** [kexpr.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-472)

  Source: [kexpr.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-46) · [LMX adapter: seq.lm2:3916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3916) · [kexpr.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-47) · [LMX adapter: seq.lm2:3916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3916)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_d01f5fe0eed0132d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_set_real_func2`](../../docs/core_catalog/bindings/seq.lm2#L3940)

  **Call shape [`ke_set_real_func2`](../../docs/core_catalog/bindings/seq.lm2#L3940):**

  ```lm2
  seq\klib\ke_set_real_func2(input_ke input_name input_func)
  ```

  **C implementation:** [kexpr.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-483)

  Source: [kexpr.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-48) · [LMX adapter: seq.lm2:3931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3931)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_17fe4aa4dcc1f7e2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_set_str`](../../docs/core_catalog/bindings/seq.lm2#L3881)

  set a variable to string value and return the occurrence of the variable

  **Call shape [`ke_set_str`](../../docs/core_catalog/bindings/seq.lm2#L3881):**

  ```lm2
  seq\klib\ke_set_str(input_ke input_var input_x)
  ```

  **C implementation:** [kexpr.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-456)

  Source: [kexpr.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-43) · [LMX adapter: seq.lm2:3871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3871) · [kexpr.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-44) · [LMX adapter: seq.lm2:3871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3871)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_2801ef6b87b2af61).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kh_hash_bytes`](../../docs/core_catalog/bindings/seq.lm2#L3254)

  **Call shape [`kh_hash_bytes`](../../docs/core_catalog/bindings/seq.lm2#L3254):**

  ```lm2
  seq\klib\kh_hash_bytes(input_len input_s)
  ```

  **Implementation in header:** [khashl.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhashl.h&lang=en#line-474) · [LMX adapter: seq.lm2:3247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3247)

  Source: [khashl.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhashl.h&lang=en#line-474) · [LMX adapter: seq.lm2:3247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3247)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_c84aa7525d610f03).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kh_hash_str`](../../docs/core_catalog/bindings/seq.lm2#L2778)

  **Call shape [`kh_hash_str`](../../docs/core_catalog/bindings/seq.lm2#L2778):**

  ```lm2
  seq\klib\kh_hash_str(input_s)
  ```

  **Implementation in header:** [khashl.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhashl.h&lang=en#line-466) · [LMX adapter: seq.lm2:2773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2773)

  Source: [khashl.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhashl.h&lang=en#line-466) · [LMX adapter: seq.lm2:2773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2773)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_fb4d44cf84051e59).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kh_hash_uint32`](../../docs/core_catalog/bindings/seq.lm2#L2829)

  *********************************** Common hash and equality functions * ************************************

  **Call shape [`kh_hash_uint32`](../../docs/core_catalog/bindings/seq.lm2#L2829):**

  ```lm2
  seq\klib\kh_hash_uint32(input_x)
  ```

  **Implementation in header:** [khashl.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhashl.h&lang=en#line-448) · [LMX adapter: seq.lm2:2823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2823)

  Source: [khashl.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhashl.h&lang=en#line-440) · [LMX adapter: seq.lm2:2823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2823) · [khashl.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhashl.h&lang=en#line-448) · [LMX adapter: seq.lm2:2823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2823)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_595e61d227a3a7d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kh_hash_uint64`](../../docs/core_catalog/bindings/seq.lm2#L2808)

  **Call shape [`kh_hash_uint64`](../../docs/core_catalog/bindings/seq.lm2#L2808):**

  ```lm2
  seq\klib\kh_hash_uint64(input_x)
  ```

  **Implementation in header:** [khashl.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhashl.h&lang=en#line-457) · [LMX adapter: seq.lm2:2803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2803)

  Source: [khashl.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhashl.h&lang=en#line-457) · [LMX adapter: seq.lm2:2803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2803)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_59fb101745a9a391).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\stbds_hash_bytes`](../../docs/core_catalog/bindings/seq.lm2#L5591)

  these are the hash functions used internally if you want to test them or use them for other purposes

  **Call shape [`stbds_hash_bytes`](../../docs/core_catalog/bindings/seq.lm2#L5591):**

  ```lm2
  seq\stb\stbds_hash_bytes(input_p input_len input_seed)
  ```

  **Implementation in header:** [stb_ds.h:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1173) · [LMX adapter: seq.lm2:5581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5581)

  Source: [stb_ds.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-517) · [LMX adapter: seq.lm2:5581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5581) · [stb_ds.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-518) · [LMX adapter: seq.lm2:5581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5581)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_6211526ca91c9657).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`seq\stbds_hash_string`](../../docs/core_catalog/bindings/seq.lm2#L5620)

  **Call shape [`stbds_hash_string`](../../docs/core_catalog/bindings/seq.lm2#L5620):**

  ```lm2
  seq\stb\stbds_hash_string(input_str input_seed)
  ```

  **Implementation in header:** [stb_ds.h:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1072) · [LMX adapter: seq.lm2:5613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5613)

  Source: [stb_ds.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-519) · [LMX adapter: seq.lm2:5613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5613)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_bcca1658f75dc7f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`seq\zsview_hash`](../../docs/core_catalog/bindings/seq.lm2#L7091)

  ---- Container helper functions ----

  **Call shape [`zsview_hash`](../../docs/core_catalog/bindings/seq.lm2#L7091):**

  ```lm2
  seq\stc\zsview_hash(input_self)
  ```

  **Implementation in header:** [zsview.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-141) · [LMX adapter: seq.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7085)

  Source: [zsview.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-139) · [LMX adapter: seq.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7085) · [zsview.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-141) · [LMX adapter: seq.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7085)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_1eadc6a5e8253623).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:141 (stc: zsview_hash)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-141) · [LMX adapter: seq.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7085)

<a id="example-capi_3abbbeae1e474cb4"></a>
### LMX example · `apr_hash_count`

Store values under `alpha` and `beta` in an APR hash table. Use non-null values and keep the keys and memory pool alive.

```lm2
DictionarySize:
    @seq\apr\apr_hash_t: dictionary
    return: uint
    run:
        return: seq\apr\hash_count(dictionary)
```

Two distinct keys give two entries. Replacing a value at an existing key will leave the count unchanged.

[`apr_hash_count`](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3abbbeae1e474cb4) · [Reference inputs](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2#L48) · [Call check](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2#L61)

**Practical examples**

- [Store settings in an APR pool hash table](../../docs/core_catalog/bindings/help/platform_extra_apr.md#scenario-more_systems_apr_hash_pool)

<a id="purpose-queues"></a>
## Queues, lists and resource pools

A queue transfers elements between producers and consumers. Blocking and try operations differ in waiting behavior; bucket objects separately describe memory or stream-data blocks.

| Arguments | Meaning and use |
| --- | --- |
| `reslist`, `queue`, `plist`, `list`, `b`, `a` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `data`, `resource`, `pool`, `free_func`, `datap`, `queue_capacity`, `min`, `smax` | The transferred item/resource, queue/pool capacity and wait time. Con/de creates and destroys a resource using params. |
| `buf`, `key`, `mp`, `nbyte`, `length`, `size`, `sizep`, `p` | A buffer/memory pool with its size, list key/value or clone source item. Sizep/keyp/valuep receive the corresponding container item information. |

- [`seq\bucket_heap_create`](../../docs/core_catalog/bindings/seq.lm2#L1054)

  Create a bucket referring to memory on the heap. If the caller asks for the data to be copied, this function always allocates 4K of memory so that more data can be added to the bucket without requiring another allocation. Therefore not all the data may be put into the bucket. If copying is not requested then the bucket takes over responsibility for free()ing the memory.

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_heap_create`](../../docs/core_catalog/bindings/seq.lm2#L1054):**

  ```lm2
  seq\apr_util\bucket_heap_create(input_buf input_nbyte input_free_func input_list)
  ```

  **C implementation:** [apr_buckets_heap.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_heap.c&lang=en#line-76)

  Source: [apr_buckets.h:1416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1416) · [LMX adapter: seq.lm2:1038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1038) · [apr_buckets.h:1430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1430) · [LMX adapter: seq.lm2:1038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1038)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_bb4b1b2cbd3241ef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_heap_make`](../../docs/core_catalog/bindings/seq.lm2#L1481)

  Make the bucket passed in a bucket refer to heap data

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_heap_make`](../../docs/core_catalog/bindings/seq.lm2#L1481):**

  ```lm2
  seq\apr_util\bucket_heap_make(input_b input_buf input_nbyte input_free_func)
  ```

  **C implementation:** [apr_buckets_heap.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_heap.c&lang=en#line-43)

  Source: [apr_buckets.h:1434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1434) · [LMX adapter: seq.lm2:1467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1467) · [apr_buckets.h:1443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1443) · [LMX adapter: seq.lm2:1467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1467)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_28aed4ba2b764747).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_pool_create`](../../docs/core_catalog/bindings/seq.lm2#L1097)

  Create a bucket referring to memory allocated from a pool.

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_pool_create`](../../docs/core_catalog/bindings/seq.lm2#L1097):**

  ```lm2
  seq\apr_util\bucket_pool_create(input_buf input_length input_pool input_list)
  ```

  **C implementation:** [apr_buckets_pool.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_pool.c&lang=en#line-122)

  Source: [apr_buckets.h:1447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1447) · [LMX adapter: seq.lm2:1084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1084) · [apr_buckets.h:1456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1456) · [LMX adapter: seq.lm2:1084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1084)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_5238a5162854a807).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_pool_make`](../../docs/core_catalog/bindings/seq.lm2#L1499)

  Make the bucket passed in a bucket refer to pool data

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_pool_make`](../../docs/core_catalog/bindings/seq.lm2#L1499):**

  ```lm2
  seq\apr_util\bucket_pool_make(input_b input_buf input_length input_pool)
  ```

  **C implementation:** [apr_buckets_pool.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_pool.c&lang=en#line-93)

  Source: [apr_buckets.h:1461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1461) · [LMX adapter: seq.lm2:1486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1486) · [apr_buckets.h:1469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1469) · [LMX adapter: seq.lm2:1486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1486)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_5d399f3896f3f0c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\queue_create`](../../docs/core_catalog/bindings/seq.lm2#L1872)

  create a FIFO queue

  **Call shape [`apr_queue_create`](../../docs/core_catalog/bindings/seq.lm2#L1872):**

  ```lm2
  seq\apr_util\queue_create(input_queue input_queue_capacity input_a)
  ```

  **C implementation:** [apr_queue.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=en#line-101)

  Source: [apr_queue.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=en#line-49) · [LMX adapter: seq.lm2:1862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1862) · [apr_queue.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=en#line-55) · [LMX adapter: seq.lm2:1862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1862)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_878aec08cbfda9c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\queue_interrupt_all`](../../docs/core_catalog/bindings/seq.lm2#L2054)

  interrupt all the threads blocking on this queue.

  **Call shape [`apr_queue_interrupt_all`](../../docs/core_catalog/bindings/seq.lm2#L2054):**

  ```lm2
  seq\apr_util\queue_interrupt_all(input_queue)
  ```

  **C implementation:** [apr_queue.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=en#line-362)

  Source: [apr_queue.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=en#line-115) · [LMX adapter: seq.lm2:2048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2048) · [apr_queue.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=en#line-120) · [LMX adapter: seq.lm2:2048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2048)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_ccd478834ba21042).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\queue_pop`](../../docs/core_catalog/bindings/seq.lm2#L1772)

  pop/get an object from the queue, blocking if the queue is already empty

  **Result:** APR_EINTR the blocking was interrupted (try again)
  APR_EOF if the queue has been terminated
  APR_SUCCESS on a successful pop

  **Call shape [`apr_queue_pop`](../../docs/core_catalog/bindings/seq.lm2#L1772):**

  ```lm2
  seq\apr_util\queue_pop(input_queue input_data)
  ```

  **C implementation:** [apr_queue.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=en#line-261)

  Source: [apr_queue.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=en#line-70) · [LMX adapter: seq.lm2:1762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1762) · [apr_queue.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=en#line-79) · [LMX adapter: seq.lm2:1762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1762)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_cdbe1f6b87177fbf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\queue_push`](../../docs/core_catalog/bindings/seq.lm2#L1748)

  push/add an object to the queue, blocking if the queue is already full

  **Result:** APR_EINTR the blocking was interrupted (try again)
  APR_EOF the queue has been terminated
  APR_SUCCESS on a successful push

  **Call shape [`apr_queue_push`](../../docs/core_catalog/bindings/seq.lm2#L1748):**

  ```lm2
  seq\apr_util\queue_push(input_queue input_data)
  ```

  **C implementation:** [apr_queue.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=en#line-148)

  Source: [apr_queue.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=en#line-59) · [LMX adapter: seq.lm2:1738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1738) · [apr_queue.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=en#line-68) · [LMX adapter: seq.lm2:1738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1738)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_1b945eb1c646749e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\queue_size`](../../docs/core_catalog/bindings/seq.lm2#L2071)

  returns the size of the queue.

  **Result:** the size of the queue

  **Call shape [`apr_queue_size`](../../docs/core_catalog/bindings/seq.lm2#L2071):**

  ```lm2
  seq\apr_util\queue_size(input_queue)
  ```

  <a id="worked-capi_abec617f584ee888"></a>
  **LMX example · `apr_queue_size`**

  Compare the result of `queue_size` with a threshold of 16, including the boundary.

  ```lm2
  uint: measured := seq\apr_util\queue_size(queue)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  <details>
  <summary>Details from the library documentation</summary>

  warning: this is not threadsafe, and is intended for reporting/monitoring
  of the queue.

  </details>

  **C implementation:** [apr_queue.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=en#line-251)

  Source: [apr_queue.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=en#line-105) · [LMX adapter: seq.lm2:2064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2064) · [apr_queue.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=en#line-113) · [LMX adapter: seq.lm2:2064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2064)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_abec617f584ee888).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\queue_term`](../../docs/core_catalog/bindings/seq.lm2#L2060)

  terminate the queue, sending an interrupt to all the blocking threads

  **Call shape [`apr_queue_term`](../../docs/core_catalog/bindings/seq.lm2#L2060):**

  ```lm2
  seq\apr_util\queue_term(input_queue)
  ```

  **C implementation:** [apr_queue.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=en#line-379)

  Source: [apr_queue.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=en#line-122) · [LMX adapter: seq.lm2:2048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2048) · [apr_queue.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=en#line-128) · [LMX adapter: seq.lm2:2048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2048)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_ac23af31f64b6cf7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\queue_trypop`](../../docs/core_catalog/bindings/seq.lm2#L1781)

  pop/get an object to the queue, returning immediately if the queue is empty

  **Result:** APR_EINTR the blocking operation was interrupted (try again)
  APR_EAGAIN the queue is empty
  APR_EOF the queue has been terminated
  APR_SUCCESS on a successful pop

  **Call shape [`apr_queue_trypop`](../../docs/core_catalog/bindings/seq.lm2#L1781):**

  ```lm2
  seq\apr_util\queue_trypop(input_queue input_data)
  ```

  **C implementation:** [apr_queue.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=en#line-325)

  Source: [apr_queue.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=en#line-93) · [LMX adapter: seq.lm2:1762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1762) · [apr_queue.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=en#line-103) · [LMX adapter: seq.lm2:1762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1762)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_6a50a9805998f358).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\queue_trypush`](../../docs/core_catalog/bindings/seq.lm2#L1757)

  push/add an object to the queue, returning immediately if the queue is full

  **Result:** APR_EINTR the blocking operation was interrupted (try again)
  APR_EAGAIN the queue is full
  APR_EOF the queue has been terminated
  APR_SUCCESS on a successful push

  **Call shape [`apr_queue_trypush`](../../docs/core_catalog/bindings/seq.lm2#L1757):**

  ```lm2
  seq\apr_util\queue_trypush(input_queue input_data)
  ```

  **C implementation:** [apr_queue.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=en#line-211)

  Source: [apr_queue.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=en#line-81) · [LMX adapter: seq.lm2:1738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1738) · [apr_queue.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=en#line-91) · [LMX adapter: seq.lm2:1738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1738)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_1db793b2cc6401a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\reslist_acquire`](../../docs/core_catalog/bindings/seq.lm2#L1843)

  Retrieve a resource from the list, creating a new one if necessary. If we have met our maximum number of resources, we will block until one becomes available.

  **Call shape [`apr_reslist_acquire`](../../docs/core_catalog/bindings/seq.lm2#L1843):**

  ```lm2
  seq\apr_util\reslist_acquire(input_reslist input_resource)
  ```

  **C implementation:** [apr_reslist.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=en#line-330)

  Source: [apr_reslist.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=en#line-110) · [LMX adapter: seq.lm2:1834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1834) · [apr_reslist.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=en#line-118) · [LMX adapter: seq.lm2:1834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1834)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_7721f189dbafa6bc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\reslist_acquired_count`](../../docs/core_catalog/bindings/seq.lm2#L2102)

  Return the number of outstanding resources.

  **Call shape [`apr_reslist_acquired_count`](../../docs/core_catalog/bindings/seq.lm2#L2102):**

  ```lm2
  seq\apr_util\reslist_acquired_count(input_reslist)
  ```

  **C implementation:** [apr_reslist.c:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=en#line-439)

  Source: [apr_reslist.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=en#line-138) · [LMX adapter: seq.lm2:2096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2096) · [apr_reslist.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=en#line-142) · [LMX adapter: seq.lm2:2096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2096)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_4d40a2e59ee3ad70).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\reslist_cleanup_order_set`](../../docs/core_catalog/bindings/seq.lm2#L1808)

  Set reslist cleanup order. If APR_RESLIST_CLEANUP_FIRST is used the destructors will be called before child pools of the pool used to create the reslist are destroyed. This allows to explicitly destroy the child pools inside reslist destructors.

  **Call shape [`apr_reslist_cleanup_order_set`](../../docs/core_catalog/bindings/seq.lm2#L1808):**

  ```lm2
  seq\apr_util\reslist_cleanup_order_set(input_reslist input_mode)
  ```

  **C implementation:** [apr_reslist.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=en#line-470)

  Source: [apr_reslist.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=en#line-161) · [LMX adapter: seq.lm2:1798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1798) · [apr_reslist.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=en#line-174) · [LMX adapter: seq.lm2:1798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1798)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_0c984ed69b916d02).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\reslist_create`](../../docs/core_catalog/bindings/seq.lm2#L1904)

  Create a new resource list with the following parameters: If APR has been compiled without thread support, hmax will be automatically set to 1 and values of min and smax will be forced to 1 for any non-zero value.

  **Call shape [`apr_reslist_create`](../../docs/core_catalog/bindings/seq.lm2#L1904):**

  ```lm2
  seq\apr_util\reslist_create(input_reslist input_min input_smax input_hmax input_ttl input_con input_de input_params input_pool)
  ```

  **C implementation:** [apr_reslist.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=en#line-255)

  Source: [apr_reslist.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=en#line-66) · [LMX adapter: seq.lm2:1877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1877) · [apr_reslist.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=en#line-89) · [LMX adapter: seq.lm2:1877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1877)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_ae5ebb2e4509d7b5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\reslist_destroy`](../../docs/core_catalog/bindings/seq.lm2#L2085)

  Destroy the given resource list and all resources controlled by this list. FIXME: Should this block until all resources become available, or maybe just destroy all the free ones, or maybe destroy them even though they might be in use by something else? Currently it will abort if there are resources that haven't been released, so there is an assumption that all resources have been released to the list before calling this function.

  **Call shape [`apr_reslist_destroy`](../../docs/core_catalog/bindings/seq.lm2#L2085):**

  ```lm2
  seq\apr_util\reslist_destroy(input_reslist)
  ```

  **C implementation:** [apr_reslist.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=en#line-325)

  Source: [apr_reslist.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=en#line-97) · [LMX adapter: seq.lm2:2076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2076) · [apr_reslist.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=en#line-108) · [LMX adapter: seq.lm2:2076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2076)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_d49dd64f5abbecab).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\reslist_invalidate`](../../docs/core_catalog/bindings/seq.lm2#L1822)

  Invalidate a resource in the pool - e.g. a database connection that returns a "lost connection" error and can't be restored. Use this instead of apr_reslist_release if the resource is bad.

  **Call shape [`apr_reslist_invalidate`](../../docs/core_catalog/bindings/seq.lm2#L1822):**

  ```lm2
  seq\apr_util\reslist_invalidate(input_reslist input_resource)
  ```

  **C implementation:** [apr_reslist.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=en#line-454)

  Source: [apr_reslist.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=en#line-144) · [LMX adapter: seq.lm2:1813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1813) · [apr_reslist.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=en#line-151) · [LMX adapter: seq.lm2:1813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1813)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_6a292ae0fc583572).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\reslist_maintain`](../../docs/core_catalog/bindings/seq.lm2#L2092)

  Perform routine maintenance on the resource list. This call may instantiate new resources or expire old resources.

  **Call shape [`apr_reslist_maintain`](../../docs/core_catalog/bindings/seq.lm2#L2092):**

  ```lm2
  seq\apr_util\reslist_maintain(input_reslist)
  ```

  **C implementation:** [apr_reslist.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=en#line-178)

  Source: [apr_reslist.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=en#line-154) · [LMX adapter: seq.lm2:2076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2076) · [apr_reslist.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=en#line-159) · [LMX adapter: seq.lm2:2076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2076)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_07e13cec6174dec1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\reslist_release`](../../docs/core_catalog/bindings/seq.lm2#L1829)

  Return a resource back to the list of available resources.

  **Call shape [`apr_reslist_release`](../../docs/core_catalog/bindings/seq.lm2#L1829):**

  ```lm2
  seq\apr_util\reslist_release(input_reslist input_resource)
  ```

  **C implementation:** [apr_reslist.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=en#line-414)

  Source: [apr_reslist.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=en#line-121) · [LMX adapter: seq.lm2:1813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1813) · [apr_reslist.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=en#line-126) · [LMX adapter: seq.lm2:1813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1813)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_0c913bd736cb83e6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\reslist_timeout_set`](../../docs/core_catalog/bindings/seq.lm2#L1793)

  Set the timeout the acquire will wait for a free resource when the maximum number of resources is exceeded.

  **Call shape [`apr_reslist_timeout_set`](../../docs/core_catalog/bindings/seq.lm2#L1793):**

  ```lm2
  seq\apr_util\reslist_timeout_set(input_reslist input_timeout)
  ```

  **C implementation:** [apr_reslist.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=en#line-433)

  Source: [apr_reslist.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=en#line-129) · [LMX adapter: seq.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1786) · [apr_reslist.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=en#line-135) · [LMX adapter: seq.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1786)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_5fe60ccf3a413a16).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\kmp_alloc`](../../docs/core_catalog/bindings/seq.lm2#L4222)

  **Call shape [`kmp_alloc`](../../docs/core_catalog/bindings/seq.lm2#L4222):**

  ```lm2
  seq\klib\kmp_alloc(input_mp)
  ```

  **C implementation:** [kmempool.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmempool.c&lang=en#line-51)

  Source: [kmempool.h:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmempool.h&lang=en#line-10) · [LMX adapter: seq.lm2:4217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4217)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_6443aff1768f9e84).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kmp_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4240)

  **Call shape [`kmp_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4240):**

  ```lm2
  seq\klib\kmp_destroy(input_mp)
  ```

  **C implementation:** [kmempool.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmempool.c&lang=en#line-42)

  Source: [kmempool.h:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmempool.h&lang=en#line-9) · [LMX adapter: seq.lm2:4236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4236)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_e8c7a248698c2b49).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kmp_free`](../../docs/core_catalog/bindings/seq.lm2#L4232)

  **Call shape [`kmp_free`](../../docs/core_catalog/bindings/seq.lm2#L4232):**

  ```lm2
  seq\klib\kmp_free(input_mp input_p)
  ```

  **C implementation:** [kmempool.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmempool.c&lang=en#line-65)

  Source: [kmempool.h:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmempool.h&lang=en#line-11) · [LMX adapter: seq.lm2:4226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4226)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_e12d0dc607dc2dd2).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kmp_init`](../../docs/core_catalog/bindings/seq.lm2#L4519)

  **Call shape [`kmp_init`](../../docs/core_catalog/bindings/seq.lm2#L4519):**

  ```lm2
  seq\klib\kmp_init(input_sz)
  ```

  **C implementation:** [kmempool.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmempool.c&lang=en#line-37)

  Source: [kmempool.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmempool.h&lang=en#line-8) · [LMX adapter: seq.lm2:4514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4514)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_ac11ad4c97cc8455).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kt_forpool`](../../docs/core_catalog/bindings/seq.lm2#L3532)

  **Call shape [`kt_forpool`](../../docs/core_catalog/bindings/seq.lm2#L3532):**

  ```lm2
  seq\klib\kt_forpool(input__fp input_func input_data input_n)
  ```

  **C implementation:** [kthread.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.c&lang=en#line-158)

  Source: [kthread.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.h&lang=en#line-13) · [LMX adapter: seq.lm2:3521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3521)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_78ce89e770030eef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kt_forpool_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4161)

  **Call shape [`kt_forpool_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4161):**

  ```lm2
  seq\klib\kt_forpool_destroy(input__fp)
  ```

  **C implementation:** [kthread.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.c&lang=en#line-145)

  Source: [kthread.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.h&lang=en#line-12) · [LMX adapter: seq.lm2:4157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4157)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_747c463067d38bd6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kt_forpool_init`](../../docs/core_catalog/bindings/seq.lm2#L2708)

  **Call shape [`kt_forpool_init`](../../docs/core_catalog/bindings/seq.lm2#L2708):**

  ```lm2
  seq\klib\kt_forpool_init(input_n_threads)
  ```

  **C implementation:** [kthread.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.c&lang=en#line-126)

  Source: [kthread.h:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.h&lang=en#line-11) · [LMX adapter: seq.lm2:2703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2703)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_070b45324d58ab3a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ncproplistadd`](../../docs/core_catalog/bindings/seq.lm2#L4907)

  Insert properties

  **Result:** >= 0 if succeed, < 0 if fail

  **Call shape [`ncproplistadd`](../../docs/core_catalog/bindings/seq.lm2#L4907):**

  ```lm2
  seq\netcdf\ncproplistadd(input_plist input_key input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Add an NCP_CONST  entry to the property list

  </details>

  **C implementation:** [ncproplist.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=en#line-142)

  Source: [ncproplist.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=en#line-134) · [ncproplist.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncproplist.h&lang=en#line-103) · [LMX adapter: seq.lm2:4896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4896)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_131c08cf61302f81).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`seq\ncproplistaddbytes`](../../docs/core_catalog/bindings/seq.lm2#L4869)

  Insert an instance of type NCP_BYTES

  **Result:** >= 0 if succeed, < 0 if fail

  **Call shape [`ncproplistaddbytes`](../../docs/core_catalog/bindings/seq.lm2#L4869):**

  ```lm2
  seq\netcdf\ncproplistaddbytes(input_plist input_key input_value input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Add a byte string to the property list.
  The proplist takes control of the value => do not free.

  </details>

  **C implementation:** [ncproplist.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=en#line-171)

  Source: [ncproplist.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=en#line-161) · [ncproplist.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncproplist.h&lang=en#line-107) · [LMX adapter: seq.lm2:4856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4856)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e69dc69d7ab0bd27).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`seq\ncproplistaddx`](../../docs/core_catalog/bindings/seq.lm2#L4891)

  Add instance of a complex type

  **Result:** >= 0 if succeed, < 0 otherwise.

  **Call shape [`ncproplistaddx`](../../docs/core_catalog/bindings/seq.lm2#L4891):**

  ```lm2
  seq\netcdf\ncproplistaddx(input_plist input_key input_value input_size input_userdata input_typefcn)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Most general case for adding a property.
  The value is always a ptr to some arbitrary complex structure.
  The proplist takes control of the value => do not free.

  </details>

  **C implementation:** [ncproplist.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=en#line-223)

  Source: [ncproplist.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=en#line-210) · [ncproplist.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncproplist.h&lang=en#line-110) · [LMX adapter: seq.lm2:4874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4874)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4479b77529462f0c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`seq\ncproplistclone`](../../docs/core_catalog/bindings/seq.lm2#L4939)

  clone; keys are copies and values are copied using the NCPtypefcn

  **Call shape [`ncproplistclone`](../../docs/core_catalog/bindings/seq.lm2#L4939):**

  ```lm2
  seq\netcdf\ncproplistclone(input_src input_clone)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Clone using the NCtypefcn to copy values

  </details>

  **C implementation:** [ncproplist.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=en#line-247)

  Source: [ncproplist.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=en#line-245) · [ncproplist.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncproplist.h&lang=en#line-113) · [LMX adapter: seq.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4931)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_d95d211b6bf80eba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`seq\ncproplistfree`](../../docs/core_catalog/bindings/seq.lm2#L4982)

  Reclaim memory used by a property list

  **Result:** >= 0 if succeed, < 0 if fail

  **Call shape [`ncproplistfree`](../../docs/core_catalog/bindings/seq.lm2#L4982):**

  ```lm2
  seq\netcdf\ncproplistfree(input_arg1)
  ```

  **C implementation:** [ncproplist.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=en#line-123)

  Source: [ncproplist.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=en#line-117) · [ncproplist.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncproplist.h&lang=en#line-101) · [LMX adapter: seq.lm2:4975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4975)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_2cbf45b1a479efe5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`seq\ncproplistget`](../../docs/core_catalog/bindings/seq.lm2#L4926)

  Lookup key and return value.

  **Result:** ::NC_NOERR if found ::NC_EINVAL otherwise; returns the data in datap if !null

  NC_NOERR if key found, NC_ENOOBJECT if key not found; NC_EXXX otherwise

  **Call shape [`ncproplistget`](../../docs/core_catalog/bindings/seq.lm2#L4926):**

  ```lm2
  seq\netcdf\ncproplistget(input_arg1 input_key input_datap input_sizep)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Lookup key and return value and size

  </details>

  **C implementation:** [ncproplist.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=en#line-309)

  Source: [ncproplist.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=en#line-300) · [ncproplist.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncproplist.h&lang=en#line-116) · [LMX adapter: seq.lm2:4912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4912)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ee0fd6dc1ce5c0a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`seq\ncproplistith`](../../docs/core_catalog/bindings/seq.lm2#L4959)

  get the ith key+value

  **Result:** NC_NOERR if success, NC_EINVAL otherwise

  **Call shape [`ncproplistith`](../../docs/core_catalog/bindings/seq.lm2#L4959):**

  ```lm2
  seq\netcdf\ncproplistith(input_arg1 input_i input_keyp input_valuep input_sizep)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get the ith key+value.a

  </details>

  **C implementation:** [ncproplist.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=en#line-343)

  Source: [ncproplist.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=en#line-333) · [ncproplist.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncproplist.h&lang=en#line-127) · [LMX adapter: seq.lm2:4944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4944)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_20e5392d6fbe37a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`seq\ncproplistnew`](../../docs/core_catalog/bindings/seq.lm2#L4970)

  Create, free, etc.

  **Result:** pointer to the created property list.

  **Call shape [`ncproplistnew`](../../docs/core_catalog/bindings/seq.lm2#L4970):**

  ```lm2
  seq\netcdf\ncproplistnew()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create new empty property list

  </details>

  **C implementation:** [ncproplist.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=en#line-74)

  Source: [ncproplist.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=en#line-69) · [ncproplist.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncproplist.h&lang=en#line-99) · [LMX adapter: seq.lm2:4963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4963)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f41262d052a68150).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

<a id="purpose-sorting"></a>
## Sorting and search

Sorting orders elements through comparison or key digits. Binary search requires data already sorted under the same comparison rule.

| Arguments | Meaning and use |
| --- | --- |
| `base`, `count`, `size`, `compare`, `items`, `temp`, `nmemb`, `key` | An array, element count/size, workspace and comparison with user context. Key is the search value in an ordered array. |

- [`seq\bsearch`](../../docs/core_catalog/bindings/seq.lm2#L5359)

  Perform a binary search on a previously sorted array.

  **Result:** a pointer to the matching element in the array, or NULL if not
  found.

  **Call shape [`SDL_bsearch`](../../docs/core_catalog/bindings/seq.lm2#L5359):**

  ```lm2
  seq\sdl\bsearch(input_key input_base input_nmemb input_size input_compare)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  For example:

  ```c
  typedef struct {
  int key;
  const char *string;
  } data;

  int SDLCALL compare(const void *a, const void *b)
  {
  const data *A = (const data *)a;
  const data *B = (const data *)b;

  if (A->n < B->n) {
  return -1;
  } else if (B->n < A->n) {
  return 1;
  } else {
  return 0;
  }
  }

  data values[] = {
  { 1, "first" }, { 2, "second" }, { 3, "third" }
  };
  data key = { 2, NULL };

  data *result = SDL_bsearch(&key, values, SDL_arraysize(values), sizeof(values[0]), compare);
  ```

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_bsearch_r
  sa: SDL_qsort

  </details>

  **C implementation:** [SDL_qsort.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_qsort.c&lang=en#line-572)

  Source: [SDL_stdinc.h:1933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1933) · [LMX adapter: seq.lm2:5344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5344) · [SDL_stdinc.h:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1981) · [LMX adapter: seq.lm2:5344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5344)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bac64a8eef051d64).

  **Further reading:** [DevDocs: bsearch (related C operation)](https://devdocs.io/c/algorithm/bsearch) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_bsearch](https://wiki.libsdl.org/SDL3/SDL_bsearch) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\bsearch_r`](../../docs/core_catalog/bindings/seq.lm2#L5381)

  Perform a binary search on a previously sorted array, passing a userdata pointer to the compare function.

  **Result:** a pointer to the matching element in the array, or NULL if not
  found.

  **Call shape [`SDL_bsearch_r`](../../docs/core_catalog/bindings/seq.lm2#L5381):**

  ```lm2
  seq\sdl\bsearch_r(input_key input_base input_nmemb input_size input_compare input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  For example:

  ```c
  typedef enum {
  sort_increasing,
  sort_decreasing,
  } sort_method;

  typedef struct {
  int key;
  const char *string;
  } data;

  int SDLCALL compare(const void *userdata, const void *a, const void *b)
  {
  sort_method method = (sort_method)(uintptr_t)userdata;
  const data *A = (const data *)a;
  const data *B = (const data *)b;

  if (A->key < B->key) {
  return (method == sort_increasing) ? -1 : 1;
  } else if (B->key < A->key) {
  return (method == sort_increasing) ? 1 : -1;
  } else {
  return 0;
  }
  }

  data values[] = {
  { 1, "first" }, { 2, "second" }, { 3, "third" }
  };
  data key = { 2, NULL };

  data *result = SDL_bsearch_r(&key, values, SDL_arraysize(values), sizeof(values[0]), compare, (const void *)(uintptr_t)sort_increasing);
  ```

  Don't use the C runtime for such a simple function, since we want to allow SDLCALL callbacks and userdata.
  SDL's replacement: Taken from the Public Domain C Library (PDCLib):
  Permission is granted to use, modify, and / or redistribute at will.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_bsearch
  sa: SDL_qsort_r

  </details>

  **C implementation:** [SDL_qsort.c:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_qsort.c&lang=en#line-547)

  Source: [SDL_qsort.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_qsort.c&lang=en#line-544) · [SDL_stdinc.h:2053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-2053) · [LMX adapter: seq.lm2:5364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5364)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7e89d77f2bc56972).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_bsearch_r](https://wiki.libsdl.org/SDL3/SDL_bsearch_r) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\qsort`](../../docs/core_catalog/bindings/seq.lm2#L5397)

  Sort an array.

  **Call shape [`SDL_qsort`](../../docs/core_catalog/bindings/seq.lm2#L5397):**

  ```lm2
  seq\sdl\qsort(input_base input_nmemb input_size input_compare)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  For example:

  ```c
  typedef struct {
  int key;
  const char *string;
  } data;

  int SDLCALL compare(const void *a, const void *b)
  {
  const data *A = (const data *)a;
  const data *B = (const data *)b;

  if (A->n < B->n) {
  return -1;
  } else if (B->n < A->n) {
  return 1;
  } else {
  return 0;
  }
  }

  data values[] = {
  { 3, "third" }, { 1, "first" }, { 2, "second" }
  };

  SDL_qsort(values, SDL_arraysize(values), sizeof(values[0]), compare);
  ```

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_bsearch
  sa: SDL_qsort_r

  </details>

  **C implementation:** [SDL_qsort.c:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_qsort.c&lang=en#line-539)

  Source: [SDL_stdinc.h:1887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1887) · [LMX adapter: seq.lm2:5386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5386) · [SDL_stdinc.h:1931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1931) · [LMX adapter: seq.lm2:5386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5386)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6a204ba3f61235ee).

  **Further reading:** [DevDocs: qsort (related C operation)](https://devdocs.io/c/algorithm/qsort) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_qsort](https://wiki.libsdl.org/SDL3/SDL_qsort) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\qsort_r`](../../docs/core_catalog/bindings/seq.lm2#L5415)

  Sort an array, passing a userdata pointer to the compare function.

  **Call shape [`SDL_qsort_r`](../../docs/core_catalog/bindings/seq.lm2#L5415):**

  ```lm2
  seq\sdl\qsort_r(input_base input_nmemb input_size input_compare input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  For example:

  ```c
  typedef enum {
  sort_increasing,
  sort_decreasing,
  } sort_method;

  typedef struct {
  int key;
  const char *string;
  } data;

  int SDLCALL compare(const void *userdata, const void *a, const void *b)
  {
  sort_method method = (sort_method)(uintptr_t)userdata;
  const data *A = (const data *)a;
  const data *B = (const data *)b;

  if (A->key < B->key) {
  return (method == sort_increasing) ? -1 : 1;
  } else if (B->key < A->key) {
  return (method == sort_increasing) ? 1 : -1;
  } else {
  return 0;
  }
  }

  data values[] = {
  { 3, "third" }, { 1, "first" }, { 2, "second" }
  };

  SDL_qsort_r(values, SDL_arraysize(values), sizeof(values[0]), compare, (const void *)(uintptr_t)sort_increasing);
  ```

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_bsearch_r
  sa: SDL_qsort

  </details>

  **C implementation:** [SDL_qsort.c:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_qsort.c&lang=en#line-521)

  Source: [SDL_stdinc.h:2000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-2000) · [LMX adapter: seq.lm2:5402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5402) · [SDL_stdinc.h:2051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-2051) · [LMX adapter: seq.lm2:5402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5402)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a08d2eedce8698a0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_qsort_r](https://wiki.libsdl.org/SDL3/SDL_qsort_r) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\radix_sort_u16`](../../docs/core_catalog/bindings/seq.lm2#L2396)

  **Call shape [`gb_radix_sort_u16`](../../docs/core_catalog/bindings/seq.lm2#L2396):**

  ```lm2
  seq\gb\radix_sort_u16(input_items input_temp input_count)
  ```

  Source: [gb.h:1331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1331) · [LMX adapter: seq.lm2:2388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2388)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_499c875eab45e1ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1331 (gb: gb_radix_sort_u16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1331) · [LMX adapter: seq.lm2:2388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2388)

- [`seq\radix_sort_u32`](../../docs/core_catalog/bindings/seq.lm2#L2409)

  **Call shape [`gb_radix_sort_u32`](../../docs/core_catalog/bindings/seq.lm2#L2409):**

  ```lm2
  seq\gb\radix_sort_u32(input_items input_temp input_count)
  ```

  Source: [gb.h:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1332) · [LMX adapter: seq.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2401)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_607f282d424fad30).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1332 (gb: gb_radix_sort_u32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1332) · [LMX adapter: seq.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2401)

- [`seq\radix_sort_u64`](../../docs/core_catalog/bindings/seq.lm2#L2422)

  **Call shape [`gb_radix_sort_u64`](../../docs/core_catalog/bindings/seq.lm2#L2422):**

  ```lm2
  seq\gb\radix_sort_u64(input_items input_temp input_count)
  ```

  Source: [gb.h:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1333) · [LMX adapter: seq.lm2:2414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2414)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_525271138957a106).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1333 (gb: gb_radix_sort_u64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1333) · [LMX adapter: seq.lm2:2414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2414)

- [`seq\radix_sort_u8`](../../docs/core_catalog/bindings/seq.lm2#L2435)

  **Call shape [`gb_radix_sort_u8`](../../docs/core_catalog/bindings/seq.lm2#L2435):**

  ```lm2
  seq\gb\radix_sort_u8(input_items input_temp input_count)
  ```

  Source: [gb.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1330) · [LMX adapter: seq.lm2:2427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2427)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_8c185bfe8960a726).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1330 (gb: gb_radix_sort_u8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1330) · [LMX adapter: seq.lm2:2427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2427)

- [`seq\sort`](../../docs/core_catalog/bindings/seq.lm2#L2383)

  Better sorting algorithms NOTE(bill): Uses quick sort for large arrays but insertion sort for small

  **Call shape [`gb_sort`](../../docs/core_catalog/bindings/seq.lm2#L2383):**

  ```lm2
  seq\gb\sort(input_base input_count input_size input_compare_proc)
  ```

  **Implementation in header:** [gb.h:5862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5862) · [LMX adapter: seq.lm2:2372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2372)

  Source: [gb.h:1321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1321) · [LMX adapter: seq.lm2:2372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2372) · [gb.h:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1324) · [LMX adapter: seq.lm2:2372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2372)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_3010a1a4b04d877e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1324 (gb: gb_sort)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1324) · [LMX adapter: seq.lm2:2372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2372)

- [`seq\kson_by_index`](../../docs/core_catalog/bindings/seq.lm2#L3843)

  **Call shape [`kson_by_index`](../../docs/core_catalog/bindings/seq.lm2#L3843):**

  ```lm2
  seq\klib\kson_by_index(input_p input_i)
  ```

  **Implementation in header:** [kson.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.h&lang=en#line-58) · [LMX adapter: seq.lm2:3836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3836)

  Source: [kson.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.h&lang=en#line-58) · [LMX adapter: seq.lm2:3836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3836)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_d6d933ac736dd654).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kson_by_key`](../../docs/core_catalog/bindings/seq.lm2#L3831)

  **Call shape [`kson_by_key`](../../docs/core_catalog/bindings/seq.lm2#L3831):**

  ```lm2
  seq\klib\kson_by_key(input_p input_key)
  ```

  **Implementation in header:** [kson.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.h&lang=en#line-46) · [LMX adapter: seq.lm2:3824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3824)

  Source: [kson.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.h&lang=en#line-46) · [LMX adapter: seq.lm2:3824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3824)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_3d3fc868c10ca42c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kson_by_path`](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_6a6994a7b0ac0713)

  **Call form `kson_by_path`:** variadic arguments require a finite typed specialization

  **C implementation:** [kson.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.c&lang=en#line-138)

  Source: [kson.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.h&lang=en#line-37) · [LMX description: base_klib.lmx:480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_klib.lmx&lang=en#line-480)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_6a6994a7b0ac0713).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kson_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4461)

  **Call shape [`kson_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4461):**

  ```lm2
  seq\klib\kson_destroy(input_kson)
  ```

  **C implementation:** [kson.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.c&lang=en#line-111)

  Source: [kson.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.h&lang=en#line-36) · [LMX adapter: seq.lm2:4457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4457)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_bc0a0cca7795359b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kson_format`](../../docs/core_catalog/bindings/seq.lm2#L4321)

  **Call shape [`kson_format`](../../docs/core_catalog/bindings/seq.lm2#L4321):**

  ```lm2
  seq\klib\kson_format(input_root)
  ```

  **C implementation:** [kson.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.c&lang=en#line-186)

  Source: [kson.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.h&lang=en#line-38) · [LMX adapter: seq.lm2:4317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4317)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_65c59da2d3e09df6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kson_parse`](../../docs/core_catalog/bindings/seq.lm2#L2539)

  **Call shape [`kson_parse`](../../docs/core_catalog/bindings/seq.lm2#L2539):**

  ```lm2
  seq\klib\kson_parse(input_json)
  ```

  <a id="worked-capi_0425f146f2569bbb"></a>
  **LMX example · `kson_parse`**

  Save the address returned by `kson_parse` and check it before accessing the data.

  ```lm2
  @seq\klib\kson_t: address := seq\klib\kson_parse(json)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [kson.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.c&lang=en#line-121)

  Source: [kson.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.h&lang=en#line-35) · [LMX adapter: seq.lm2:2534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2534)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_0425f146f2569bbb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\lmx_ea_bsearch`](../../docs/core_catalog/bindings/seq.lm2#L2268)

  **Call shape [`lmx_ea_bsearch`](../../docs/core_catalog/bindings/seq.lm2#L2268):**

  ```lm2
  seq\ea_libc\lmx_ea_bsearch(input_key input_base input_count input_size input_compare)
  ```

  **C implementation:** [bsearch.c:49 (bsearch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fbsearch.c&lang=en#line-49)

  Source: [lmx_ea_libc.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-59) · [LMX adapter: seq.lm2:2254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2254)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_582f7d6d42446691).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`seq\lmx_ea_heapsort`](../../docs/core_catalog/bindings/seq.lm2#L2285)

  **Call shape [`lmx_ea_heapsort`](../../docs/core_catalog/bindings/seq.lm2#L2285):**

  ```lm2
  seq\ea_libc\lmx_ea_heapsort(input_base input_count input_size input_compare)
  ```

  **C implementation:** [heapsort.c:142 (heapsort)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fheapsort.c&lang=en#line-142)

  Source: [lmx_ea_libc.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-62) · [LMX adapter: seq.lm2:2273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2273)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_5469bac945ea6632).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`seq\lmx_ea_heapsort_r`](../../docs/core_catalog/bindings/seq.lm2#L2319)

  **Call shape [`lmx_ea_heapsort_r`](../../docs/core_catalog/bindings/seq.lm2#L2319):**

  ```lm2
  seq\ea_libc\lmx_ea_heapsort_r(input_base input_count input_size input_context input_compare)
  ```

  **C implementation:** [heapsort_r.c:142 (heapsort_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fheapsort_r.c&lang=en#line-142)

  Source: [lmx_ea_libc.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-63) · [LMX adapter: seq.lm2:2305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2305)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_4c1457398634b472).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`seq\lmx_ea_qsort`](../../docs/core_catalog/bindings/seq.lm2#L2300)

  **Call shape [`lmx_ea_qsort`](../../docs/core_catalog/bindings/seq.lm2#L2300):**

  ```lm2
  seq\ea_libc\lmx_ea_qsort(input_base input_count input_size input_compare)
  ```

  **C implementation:** [qsort.c:255 (qsort)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fqsort.c&lang=en#line-255)

  Source: [lmx_ea_libc.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-60) · [LMX adapter: seq.lm2:2289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2289)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_2b8cc9503a024faf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`seq\lmx_ea_qsort_r`](../../docs/core_catalog/bindings/seq.lm2#L2336)

  **Call shape [`lmx_ea_qsort_r`](../../docs/core_catalog/bindings/seq.lm2#L2336):**

  ```lm2
  seq\ea_libc\lmx_ea_qsort_r(input_base input_count input_size input_context input_compare)
  ```

  Source: [lmx_ea_libc.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-61) · [LMX adapter: seq.lm2:2323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2323)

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

- [`seq\cco_make_timer_sec`](../../docs/core_catalog/bindings/seq.lm2#L6030)

  **Call shape [`cco_make_timer_sec`](../../docs/core_catalog/bindings/seq.lm2#L6030):**

  ```lm2
  seq\stc\cco_make_timer_sec(input_sec)
  ```

  **Implementation in header:** [coroutine.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-405) · [LMX adapter: seq.lm2:6025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6025)

  Source: [coroutine.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-405) · [LMX adapter: seq.lm2:6025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6025)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_ea927c0bef9072f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\kbi_DNAcount64`](../../docs/core_catalog/bindings/seq.lm2#L4116)

  **Call shape [`kbi_DNAcount64`](../../docs/core_catalog/bindings/seq.lm2#L4116):**

  ```lm2
  seq\klib\kbi_DNAcount64(input_y input_c)
  ```

  **Implementation in header:** [kbit.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbit.h&lang=en#line-13) · [LMX adapter: seq.lm2:4109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4109)

  Source: [kbit.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbit.h&lang=en#line-13) · [LMX adapter: seq.lm2:4109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4109)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_7df32c931ac1efdd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kbi_popcount64`](../../docs/core_catalog/bindings/seq.lm2#L4538)

  **Call shape [`kbi_popcount64`](../../docs/core_catalog/bindings/seq.lm2#L4538):**

  ```lm2
  seq\klib\kbi_popcount64(input_y)
  ```

  <a id="worked-capi_b4d0dbe3a1b44fd8"></a>
  **LMX example · `kbi_popcount64`**

  Compare the result of `kbi_popcount64` with a threshold of 16, including the boundary.

  ```lm2
  uint64_t: measured := seq\klib\kbi_popcount64(y)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **Implementation in header:** [kbit.h:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbit.h&lang=en#line-6) · [LMX adapter: seq.lm2:4533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4533)

  Source: [kbit.h:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbit.h&lang=en#line-6) · [LMX adapter: seq.lm2:4533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4533)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_b4d0dbe3a1b44fd8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_core_sstq`](../../docs/core_catalog/bindings/seq.lm2#L3348)

  Compute eigenvalues and eigenvectors for a tridiagonal matrix

  **Result:** 0 on success; KE_EXCESS_ITER if too many iterations

  **Call shape [`ke_core_sstq`](../../docs/core_catalog/bindings/seq.lm2#L3348):**

  ```lm2
  seq\klib\ke_core_sstq(input_n input_b input_c input_q input_cal_ev input_eps input_l)
  ```

  **C implementation:** [keigen.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkeigen.c&lang=en#line-79)

  Source: [keigen.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkeigen.h&lang=en#line-34) · [LMX adapter: seq.lm2:3329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3329) · [keigen.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkeigen.h&lang=en#line-47) · [LMX adapter: seq.lm2:3329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3329)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_bb652c4c124466ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_core_strq`](../../docs/core_catalog/bindings/seq.lm2#L3324)

  Transform a real symmetric matrix to a tridiagonal matrix

  **Call shape [`ke_core_strq`](../../docs/core_catalog/bindings/seq.lm2#L3324):**

  ```lm2
  seq\klib\ke_core_strq(input_n input_q input_b input_c)
  ```

  **C implementation:** [keigen.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkeigen.c&lang=en#line-5)

  Source: [keigen.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkeigen.h&lang=en#line-24) · [LMX adapter: seq.lm2:3313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3313) · [keigen.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkeigen.h&lang=en#line-32) · [LMX adapter: seq.lm2:3313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3313)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_151dd692a6911762).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4415)

  free memory allocated during parsing

  **Call shape [`ke_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4415):**

  ```lm2
  seq\klib\ke_destroy(input_ke)
  ```

  **C implementation:** [kexpr.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-421)

  Source: [kexpr.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-34) · [LMX adapter: seq.lm2:4410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4410) · [kexpr.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-35) · [LMX adapter: seq.lm2:4410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4410)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_7a7904e9de8bd086).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_eigen_sd`](../../docs/core_catalog/bindings/seq.lm2#L3308)

  Compute eigenvalues/vectors for a dense symmetric matrix

  **Result:** 0 on success; KE_EXCESS_ITER if too many iterations

  **Call shape [`ke_eigen_sd`](../../docs/core_catalog/bindings/seq.lm2#L3308):**

  ```lm2
  seq\klib\ke_eigen_sd(input_n input_a input_v input_cal_ev input_eps input_max_iter)
  ```

  **C implementation:** [keigen.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkeigen.c&lang=en#line-175)

  Source: [keigen.h:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkeigen.h&lang=en#line-10) · [LMX adapter: seq.lm2:3291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3291) · [keigen.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkeigen.h&lang=en#line-22) · [LMX adapter: seq.lm2:3291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3291)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_dfbe229775c63c57).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_eval`](../../docs/core_catalog/bindings/seq.lm2#L3806)

  evaluate expression; return error code; final value is returned via pointers

  **Call shape [`ke_eval`](../../docs/core_catalog/bindings/seq.lm2#L3806):**

  ```lm2
  seq\klib\ke_eval(input_ke input__i input__r input__s input_ret_type)
  ```

  **C implementation:** [kexpr.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-366)

  Source: [kexpr.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-56) · [LMX adapter: seq.lm2:3792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3792) · [kexpr.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-57) · [LMX adapter: seq.lm2:3792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3792)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_54aa953f83028ec5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_eval_int`](../../docs/core_catalog/bindings/seq.lm2#L3787)

  **Call shape [`ke_eval_int`](../../docs/core_catalog/bindings/seq.lm2#L3787):**

  ```lm2
  seq\klib\ke_eval_int(input_ke input_err)
  ```

  **C implementation:** [kexpr.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-401)

  Source: [kexpr.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-58) · [LMX adapter: seq.lm2:3780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3780)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_204bff263cf8d2cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_eval_real`](../../docs/core_catalog/bindings/seq.lm2#L3776)

  **Call shape [`ke_eval_real`](../../docs/core_catalog/bindings/seq.lm2#L3776):**

  ```lm2
  seq\klib\ke_eval_real(input_ke input_err)
  ```

  **C implementation:** [kexpr.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-411)

  Source: [kexpr.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-59) · [LMX adapter: seq.lm2:3769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3769)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_c4c2774230082fc6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_parse`](../../docs/core_catalog/bindings/seq.lm2#L3075)

  parse an expression and return errors in $err

  **Call shape [`ke_parse`](../../docs/core_catalog/bindings/seq.lm2#L3075):**

  ```lm2
  seq\klib\ke_parse(input__s input_err)
  ```

  **C implementation:** [kexpr.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-354)

  Source: [kexpr.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-31) · [LMX adapter: seq.lm2:3067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3067) · [kexpr.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-32) · [LMX adapter: seq.lm2:3067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3067)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_fad7a63f20eb6de0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_print`](../../docs/core_catalog/bindings/seq.lm2#L4312)

  print the expression in Reverse Polish notation (RPN)

  **Call shape [`ke_print`](../../docs/core_catalog/bindings/seq.lm2#L4312):**

  ```lm2
  seq\klib\ke_print(input_ke)
  ```

  **C implementation:** [kexpr.c:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-517)

  Source: [kexpr.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-61) · [LMX adapter: seq.lm2:4307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4307) · [kexpr.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-62) · [LMX adapter: seq.lm2:4307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4307)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_3315d02ab00bf953).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_unset`](../../docs/core_catalog/bindings/seq.lm2#L4396)

  mark all variable as unset

  **Call shape [`ke_unset`](../../docs/core_catalog/bindings/seq.lm2#L4396):**

  ```lm2
  seq\klib\ke_unset(input_e)
  ```

  **C implementation:** [kexpr.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-508)

  Source: [kexpr.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-53) · [LMX adapter: seq.lm2:4391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4391) · [kexpr.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-54) · [LMX adapter: seq.lm2:4391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4391)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_02e4f818aba28355).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kurl_buflen`](../../docs/core_catalog/bindings/seq.lm2#L4048)

  **Call shape [`kurl_buflen`](../../docs/core_catalog/bindings/seq.lm2#L4048):**

  ```lm2
  seq\klib\kurl_buflen(input_ku input_len)
  ```

  **C implementation:** [kurl.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-209)

  Source: [kurl.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.h&lang=en#line-32) · [LMX adapter: seq.lm2:4041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4041)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_561dd46dd2579bcd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kurl_close`](../../docs/core_catalog/bindings/seq.lm2#L4498)

  **Call shape [`kurl_close`](../../docs/core_catalog/bindings/seq.lm2#L4498):**

  ```lm2
  seq\klib\kurl_close(input_ku)
  ```

  **C implementation:** [kurl.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-127)

  Source: [kurl.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.h&lang=en#line-29) · [LMX adapter: seq.lm2:4493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4493)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_419fcb1ef4a5e3a0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kurl_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4152)

  **Call shape [`kurl_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4152):**

  ```lm2
  seq\klib\kurl_destroy()
  ```

  **C implementation:** [kurl.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-48)

  Source: [kurl.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.h&lang=en#line-25) · [LMX adapter: seq.lm2:4148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4148)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_4939f5d3b5eb24e3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kurl_dopen`](../../docs/core_catalog/bindings/seq.lm2#L2674)

  **Call shape [`kurl_dopen`](../../docs/core_catalog/bindings/seq.lm2#L2674):**

  ```lm2
  seq\klib\kurl_dopen(input_fd)
  ```

  **C implementation:** [kurl.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-195)

  Source: [kurl.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.h&lang=en#line-28) · [LMX adapter: seq.lm2:2669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2669)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_641b0b47e6c3d65c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kurl_eof`](../../docs/core_catalog/bindings/seq.lm2#L4331)

  **Call shape [`kurl_eof`](../../docs/core_catalog/bindings/seq.lm2#L4331):**

  ```lm2
  seq\klib\kurl_eof(input_ku)
  ```

  **C implementation:** [kurl.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-281)

  Source: [kurl.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.h&lang=en#line-35) · [LMX adapter: seq.lm2:4326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4326)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_f8e0bd2d1d84c821).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kurl_error`](../../docs/core_catalog/bindings/seq.lm2#L4336)

  **Call shape [`kurl_error`](../../docs/core_catalog/bindings/seq.lm2#L4336):**

  ```lm2
  seq\klib\kurl_error(input_ku)
  ```

  **C implementation:** [kurl.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-293)

  Source: [kurl.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.h&lang=en#line-37) · [LMX adapter: seq.lm2:4326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4326)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_75a1e06a63d62b87).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kurl_fileno`](../../docs/core_catalog/bindings/seq.lm2#L4341)

  **Call shape [`kurl_fileno`](../../docs/core_catalog/bindings/seq.lm2#L4341):**

  ```lm2
  seq\klib\kurl_fileno(input_ku)
  ```

  **C implementation:** [kurl.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-287)

  Source: [kurl.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.h&lang=en#line-36) · [LMX adapter: seq.lm2:4326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4326)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_bd8691a0e231a6d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kurl_init`](../../docs/core_catalog/bindings/seq.lm2#L4137)

  **Call shape [`kurl_init`](../../docs/core_catalog/bindings/seq.lm2#L4137):**

  ```lm2
  seq\klib\kurl_init()
  ```

  **C implementation:** [kurl.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-43)

  Source: [kurl.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.h&lang=en#line-24) · [LMX adapter: seq.lm2:4132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4132)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_7a4ddbf7679d72cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kurl_open`](../../docs/core_catalog/bindings/seq.lm2#L3124)

  **Call shape [`kurl_open`](../../docs/core_catalog/bindings/seq.lm2#L3124):**

  ```lm2
  seq\klib\kurl_open(input_url input_opt)
  ```

  **C implementation:** [kurl.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-141)

  Source: [kurl.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.h&lang=en#line-27) · [LMX adapter: seq.lm2:3117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3117)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_0cca500a4b08c221).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kurl_read`](../../docs/core_catalog/bindings/seq.lm2#L4076)

  **Call shape [`kurl_read`](../../docs/core_catalog/bindings/seq.lm2#L4076):**

  ```lm2
  seq\klib\kurl_read(input_ku input_buf input_nbytes)
  ```

  **C implementation:** [kurl.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-219)

  Source: [kurl.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.h&lang=en#line-30) · [LMX adapter: seq.lm2:4067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4067)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_b90ee98781deacbf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kurl_seek`](../../docs/core_catalog/bindings/seq.lm2#L4062)

  **Call shape [`kurl_seek`](../../docs/core_catalog/bindings/seq.lm2#L4062):**

  ```lm2
  seq\klib\kurl_seek(input_ku input_offset input_whence)
  ```

  **C implementation:** [kurl.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-241)

  Source: [kurl.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.h&lang=en#line-31) · [LMX adapter: seq.lm2:4053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4053)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_23c9c8d4325d88b7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kurl_tell`](../../docs/core_catalog/bindings/seq.lm2#L4350)

  **Call shape [`kurl_tell`](../../docs/core_catalog/bindings/seq.lm2#L4350):**

  ```lm2
  seq\klib\kurl_tell(input_ku)
  ```

  **C implementation:** [kurl.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-275)

  Source: [kurl.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.h&lang=en#line-34) · [LMX adapter: seq.lm2:4345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4345)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_fb43f7497500e365).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

<a id="purpose-statistical"></a>
## Random and statistical sequences

Generators retain state between samples, distributions transform random values, and HMM routines use model parameters. Set initial state explicitly for reproducible examples.

| Arguments | Meaning and use |
| --- | --- |
| `hp`, `rng`, `seed`, `hd`, `stream`, `d`, `r`, `he` | Generator/distribution state and seed, or HMM parameters and an observation sequence. Low/high sets the sampling range; matrix dimensions are separate arguments. |

- [`seq\calloc2`](../../docs/core_catalog/bindings/seq.lm2#L2699)

  **Call shape [`calloc2`](../../docs/core_catalog/bindings/seq.lm2#L2699):**

  ```lm2
  seq\klib\calloc2(input_n_row input_n_col input_size)
  ```

  **Implementation in header:** [khmm.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-97) · [LMX adapter: seq.lm2:2690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2690)

  Source: [khmm.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-97) · [LMX adapter: seq.lm2:2690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2690)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_97684286baa2bfe7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: khmm.h:97 (klib: calloc2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-97) · [LMX adapter: seq.lm2:2690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2690)

- [`seq\crand32_from`](../../docs/core_catalog/bindings/seq.lm2#L7268)

  **Call shape [`crand32_from`](../../docs/core_catalog/bindings/seq.lm2#L7268):**

  ```lm2
  seq\stc\crand32_from(input_seed)
  ```

  **Implementation in header:** [random.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-185) · [LMX adapter: seq.lm2:7263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7263)

  Source: [random.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-185) · [LMX adapter: seq.lm2:7263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7263)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_588cc6a864b59ec6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:185 (stc: crand32_from)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-185) · [LMX adapter: seq.lm2:7263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7263)

- [`seq\crand32_make_uniform`](../../docs/core_catalog/bindings/seq.lm2#L6050)

  **Call shape [`crand32_make_uniform`](../../docs/core_catalog/bindings/seq.lm2#L6050):**

  ```lm2
  seq\stc\crand32_make_uniform(input_low input_high)
  ```

  **Implementation in header:** [random.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-202) · [LMX adapter: seq.lm2:6043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6043)

  Source: [random.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-202) · [LMX adapter: seq.lm2:6043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6043)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_ba45c3005f8eb2ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:202 (stc: crand32_make_uniform)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-202) · [LMX adapter: seq.lm2:6043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6043)

- [`seq\crand32_real`](../../docs/core_catalog/bindings/seq.lm2#L6928)

  **Call shape [`crand32_real`](../../docs/core_catalog/bindings/seq.lm2#L6928):**

  ```lm2
  seq\stc\crand32_real()
  ```

  <a id="worked-capi_69c44d1a57682945"></a>
  **LMX example · `crand32_real`**

  Measure how far the result of `crand32_real` lies from `reference`.

  ```lm2
  double: observed := seq\stc\crand32_real()
  double: difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **Implementation in header:** [random.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-191) · [LMX adapter: seq.lm2:6917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6917)

  Source: [random.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-191) · [LMX adapter: seq.lm2:6917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6917)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_69c44d1a57682945).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:191 (stc: crand32_real)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-191) · [LMX adapter: seq.lm2:6917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6917)

- [`seq\crand32_real_r`](../../docs/core_catalog/bindings/seq.lm2#L6632)

  **Call shape [`crand32_real_r`](../../docs/core_catalog/bindings/seq.lm2#L6632):**

  ```lm2
  seq\stc\crand32_real_r(input_rng input_stream)
  ```

  **Implementation in header:** [random.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-174) · [LMX adapter: seq.lm2:6625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6625)

  Source: [random.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-174) · [LMX adapter: seq.lm2:6625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6625)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_a1d020e6e48bc2c1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:174 (stc: crand32_real_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-174) · [LMX adapter: seq.lm2:6625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6625)

- [`seq\crand32_seed`](../../docs/core_catalog/bindings/seq.lm2#L7276)

  **Call shape [`crand32_seed`](../../docs/core_catalog/bindings/seq.lm2#L7276):**

  ```lm2
  seq\stc\crand32_seed(input_seed)
  ```

  **Implementation in header:** [random.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-182) · [LMX adapter: seq.lm2:7272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7272)

  Source: [random.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-182) · [LMX adapter: seq.lm2:7272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7272)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_a502f5810dcd5c8a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:182 (stc: crand32_seed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-182) · [LMX adapter: seq.lm2:7272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7272)

- [`seq\crand32_seed_r`](../../docs/core_catalog/bindings/seq.lm2#L6621)

  **Call shape [`crand32_seed_r`](../../docs/core_catalog/bindings/seq.lm2#L6621):**

  ```lm2
  seq\stc\crand32_seed_r(input_rng input_seed)
  ```

  **Implementation in header:** [random.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-156) · [LMX adapter: seq.lm2:6615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6615)

  Source: [random.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-156) · [LMX adapter: seq.lm2:6615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6615)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_2db2a89c1ea677e6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:156 (stc: crand32_seed_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-156) · [LMX adapter: seq.lm2:6615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6615)

- [`seq\crand32_uint`](../../docs/core_catalog/bindings/seq.lm2#L6941)

  **Call shape [`crand32_uint`](../../docs/core_catalog/bindings/seq.lm2#L6941):**

  ```lm2
  seq\stc\crand32_uint()
  ```

  **Implementation in header:** [random.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-188) · [LMX adapter: seq.lm2:6936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6936)

  Source: [random.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-188) · [LMX adapter: seq.lm2:6936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6936)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_dada9cb43f6a0463).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:188 (stc: crand32_uint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-188) · [LMX adapter: seq.lm2:6936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6936)

- [`seq\crand32_uint_r`](../../docs/core_catalog/bindings/seq.lm2#L6644)

  Minimum period length 2^32 per stream. 2^31 streams (odd numbers only)

  **Call shape [`crand32_uint_r`](../../docs/core_catalog/bindings/seq.lm2#L6644):**

  ```lm2
  seq\stc\crand32_uint_r(input_rng input_stream)
  ```

  **Implementation in header:** [random.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-165) · [LMX adapter: seq.lm2:6636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6636)

  Source: [random.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-164) · [LMX adapter: seq.lm2:6636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6636) · [random.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-165) · [LMX adapter: seq.lm2:6636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6636)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_077602592beeda33).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:165 (stc: crand32_uint_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-165) · [LMX adapter: seq.lm2:6636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6636)

- [`seq\crand32_uniform`](../../docs/core_catalog/bindings/seq.lm2#L7151)

  **Call shape [`crand32_uniform`](../../docs/core_catalog/bindings/seq.lm2#L7151):**

  ```lm2
  seq\stc\crand32_uniform(input_d)
  ```

  **Implementation in header:** [random.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-217) · [LMX adapter: seq.lm2:7145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7145)

  Source: [random.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-217) · [LMX adapter: seq.lm2:7145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7145)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_434330eb371ca80d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:217 (stc: crand32_uniform)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-217) · [LMX adapter: seq.lm2:7145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7145)

- [`seq\crand32_uniform_r`](../../docs/core_catalog/bindings/seq.lm2#L6659)

  **Call shape [`crand32_uniform_r`](../../docs/core_catalog/bindings/seq.lm2#L6659):**

  ```lm2
  seq\stc\crand32_uniform_r(input_rng input_stream input_d)
  ```

  **Implementation in header:** [random.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-209) · [LMX adapter: seq.lm2:6649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6649)

  Source: [random.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-209) · [LMX adapter: seq.lm2:6649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6649)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_e0ff6eab63085cf2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:209 (stc: crand32_uniform_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-209) · [LMX adapter: seq.lm2:6649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6649)

- [`seq\crand64_from`](../../docs/core_catalog/bindings/seq.lm2#L7286)

  **Call shape [`crand64_from`](../../docs/core_catalog/bindings/seq.lm2#L7286):**

  ```lm2
  seq\stc\crand64_from(input_seed)
  ```

  **Implementation in header:** [random.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-102) · [LMX adapter: seq.lm2:7281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7281)

  Source: [random.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-102) · [LMX adapter: seq.lm2:7281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7281)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_baf3789147a850db).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:102 (stc: crand64_from)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-102) · [LMX adapter: seq.lm2:7281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7281)

- [`seq\crand64_make_uniform`](../../docs/core_catalog/bindings/seq.lm2#L6062)

  **Call shape [`crand64_make_uniform`](../../docs/core_catalog/bindings/seq.lm2#L6062):**

  ```lm2
  seq\stc\crand64_make_uniform(input_low input_high)
  ```

  **Implementation in header:** [random.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-119) · [LMX adapter: seq.lm2:6055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6055)

  Source: [random.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-119) · [LMX adapter: seq.lm2:6055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6055)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_97f2b1aa7b0b2db4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:119 (stc: crand64_make_uniform)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-119) · [LMX adapter: seq.lm2:6055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6055)

- [`seq\crand64_normal`](../../docs/core_catalog/bindings/seq.lm2#L7161)

  **Call shape [`crand64_normal`](../../docs/core_catalog/bindings/seq.lm2#L7161):**

  ```lm2
  seq\stc\crand64_normal(input_d)
  ```

  **Implementation in header:** [random.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-246) · [LMX adapter: seq.lm2:7156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7156)

  Source: [random.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-43) · [LMX adapter: seq.lm2:7156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7156)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_79bc13c6d1ef2fbe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:43 (stc: crand64_normal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-43) · [LMX adapter: seq.lm2:7156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7156)

- [`seq\crand64_normal_r`](../../docs/core_catalog/bindings/seq.lm2#L6707)

  **Call shape [`crand64_normal_r`](../../docs/core_catalog/bindings/seq.lm2#L6707):**

  ```lm2
  seq\stc\crand64_normal_r(input_rng input_stream input_d)
  ```

  **Implementation in header:** [random.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-230) · [LMX adapter: seq.lm2:6698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6698)

  Source: [random.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-44) · [LMX adapter: seq.lm2:6698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6698)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_0dd2972a7f0ae055).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:44 (stc: crand64_normal_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-44) · [LMX adapter: seq.lm2:6698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6698)

- [`seq\crand64_real`](../../docs/core_catalog/bindings/seq.lm2#L6933)

  **Call shape [`crand64_real`](../../docs/core_catalog/bindings/seq.lm2#L6933):**

  ```lm2
  seq\stc\crand64_real()
  ```

  **Implementation in header:** [random.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-108) · [LMX adapter: seq.lm2:6917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6917)

  Source: [random.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-108) · [LMX adapter: seq.lm2:6917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6917)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_7aff763c7397aa02).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:108 (stc: crand64_real)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-108) · [LMX adapter: seq.lm2:6917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6917)

- [`seq\crand64_real_r`](../../docs/core_catalog/bindings/seq.lm2#L6681)

  **Call shape [`crand64_real_r`](../../docs/core_catalog/bindings/seq.lm2#L6681):**

  ```lm2
  seq\stc\crand64_real_r(input_rng input_stream)
  ```

  **Implementation in header:** [random.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-91) · [LMX adapter: seq.lm2:6674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6674)

  Source: [random.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-91) · [LMX adapter: seq.lm2:6674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6674)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_94196b470a5677e0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:91 (stc: crand64_real_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-91) · [LMX adapter: seq.lm2:6674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6674)

- [`seq\crand64_seed`](../../docs/core_catalog/bindings/seq.lm2#L7294)

  **Call shape [`crand64_seed`](../../docs/core_catalog/bindings/seq.lm2#L7294):**

  ```lm2
  seq\stc\crand64_seed(input_seed)
  ```

  **Implementation in header:** [random.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-99) · [LMX adapter: seq.lm2:7290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7290)

  Source: [random.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-99) · [LMX adapter: seq.lm2:7290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7290)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_6e08cc81b5c9709b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:99 (stc: crand64_seed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-99) · [LMX adapter: seq.lm2:7290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7290)

- [`seq\crand64_seed_r`](../../docs/core_catalog/bindings/seq.lm2#L6670)

  **Call shape [`crand64_seed_r`](../../docs/core_catalog/bindings/seq.lm2#L6670):**

  ```lm2
  seq\stc\crand64_seed_r(input_rng input_seed)
  ```

  **Implementation in header:** [random.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-73) · [LMX adapter: seq.lm2:6664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6664)

  Source: [random.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-73) · [LMX adapter: seq.lm2:6664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6664)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_42d1258d700e3319).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:73 (stc: crand64_seed_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-73) · [LMX adapter: seq.lm2:6664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6664)

- [`seq\crand64_uint`](../../docs/core_catalog/bindings/seq.lm2#L6949)

  **Call shape [`crand64_uint`](../../docs/core_catalog/bindings/seq.lm2#L6949):**

  ```lm2
  seq\stc\crand64_uint()
  ```

  **Implementation in header:** [random.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-105) · [LMX adapter: seq.lm2:6944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6944)

  Source: [random.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-105) · [LMX adapter: seq.lm2:6944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6944)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_705e426e5cdd70df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:105 (stc: crand64_uint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-105) · [LMX adapter: seq.lm2:6944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6944)

- [`seq\crand64_uint_r`](../../docs/core_catalog/bindings/seq.lm2#L6693)

  Minimum period length 2^64 per stream. 2^63 streams (odd numbers only)

  **Call shape [`crand64_uint_r`](../../docs/core_catalog/bindings/seq.lm2#L6693):**

  ```lm2
  seq\stc\crand64_uint_r(input_rng input_stream)
  ```

  **Implementation in header:** [random.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-82) · [LMX adapter: seq.lm2:6685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6685)

  Source: [random.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-81) · [LMX adapter: seq.lm2:6685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6685) · [random.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-82) · [LMX adapter: seq.lm2:6685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6685)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_0453ddda334a88dd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:82 (stc: crand64_uint_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-82) · [LMX adapter: seq.lm2:6685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6685)

- [`seq\crand64_uniform`](../../docs/core_catalog/bindings/seq.lm2#L7172)

  **Call shape [`crand64_uniform`](../../docs/core_catalog/bindings/seq.lm2#L7172):**

  ```lm2
  seq\stc\crand64_uniform(input_d)
  ```

  **Implementation in header:** [random.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-149) · [LMX adapter: seq.lm2:7166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7166)

  Source: [random.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-149) · [LMX adapter: seq.lm2:7166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7166)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_011466c0fa53977e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:149 (stc: crand64_uniform)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-149) · [LMX adapter: seq.lm2:7166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7166)

- [`seq\crand64_uniform_r`](../../docs/core_catalog/bindings/seq.lm2#L6722)

  **Call shape [`crand64_uniform_r`](../../docs/core_catalog/bindings/seq.lm2#L6722):**

  ```lm2
  seq\stc\crand64_uniform_r(input_rng input_stream input_d)
  ```

  **Implementation in header:** [random.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-139) · [LMX adapter: seq.lm2:6712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6712)

  Source: [random.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-139) · [LMX adapter: seq.lm2:6712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6712)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_e00bcec216e13b67).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:139 (stc: crand64_uniform_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-139) · [LMX adapter: seq.lm2:6712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6712)

- [`seq\hmm_Q`](../../docs/core_catalog/bindings/seq.lm2#L3705)

  the Q function that should be maximized in EM

  **Call shape [`hmm_Q`](../../docs/core_catalog/bindings/seq.lm2#L3705):**

  ```lm2
  seq\klib\hmm_Q(input_hp input_he)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  the EM-Q function

  </details>

  **C implementation:** [khmm.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-363)

  Source: [khmm.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-361) · [khmm.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-88) · [LMX adapter: seq.lm2:3695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3695)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_38d28ecff2186262).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: khmm.h:89 (klib: hmm_Q)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-89) · [LMX adapter: seq.lm2:3695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3695)

- [`seq\hmm_Q0`](../../docs/core_catalog/bindings/seq.lm2#L3764)

  **Call shape [`hmm_Q0`](../../docs/core_catalog/bindings/seq.lm2#L3764):**

  ```lm2
  seq\klib\hmm_Q0(input_hp input_he)
  ```

  **C implementation:** [khmm.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-326)

  Source: [khmm.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-90) · [LMX adapter: seq.lm2:3756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3756)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_8ab9b8dd7b27c47c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: khmm.h:90 (klib: hmm_Q0)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-90) · [LMX adapter: seq.lm2:3756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3756)

- [`seq\hmm_Viterbi`](../../docs/core_catalog/bindings/seq.lm2#L3720)

  Viterbi, forward and backward algorithms

  **Call shape [`hmm_Viterbi`](../../docs/core_catalog/bindings/seq.lm2#L3720):**

  ```lm2
  seq\klib\hmm_Viterbi(input_hp input_hd)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Viterbi algorithm

  </details>

  **C implementation:** [khmm.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-83)

  Source: [khmm.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-81) · [khmm.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-73) · [LMX adapter: seq.lm2:3710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3710)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_4d0108a8a1c8b39a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: khmm.h:74 (klib: hmm_Viterbi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-74) · [LMX adapter: seq.lm2:3710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3710)

- [`seq\hmm_add_expect`](../../docs/core_catalog/bindings/seq.lm2#L3641)

  add he0 counts to he1 counts

  **Call shape [`hmm_add_expect`](../../docs/core_catalog/bindings/seq.lm2#L3641):**

  ```lm2
  seq\klib\hmm_add_expect(input_he0 input_he1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  add he0 to he1

  </details>

  **C implementation:** [khmm.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-346)

  Source: [khmm.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-344) · [khmm.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-86) · [LMX adapter: seq.lm2:3634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3634)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_cdb1f0d3d77383c2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: khmm.h:87 (klib: hmm_add_expect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-87) · [LMX adapter: seq.lm2:3634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3634)

- [`seq\hmm_backward`](../../docs/core_catalog/bindings/seq.lm2#L3733)

  backward algorithm

  **Call shape [`hmm_backward`](../../docs/core_catalog/bindings/seq.lm2#L3733):**

  ```lm2
  seq\klib\hmm_backward(input_hp input_hd)
  ```

  **C implementation:** [khmm.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-210)

  Source: [khmm.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-208) · [khmm.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-77) · [LMX adapter: seq.lm2:3724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3724)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_0606e983e49f42ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: khmm.h:77 (klib: hmm_backward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-77) · [LMX adapter: seq.lm2:3724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3724)

- [`seq\hmm_delete_data`](../../docs/core_catalog/bindings/seq.lm2#L4360)

  **Call shape [`hmm_delete_data`](../../docs/core_catalog/bindings/seq.lm2#L4360):**

  ```lm2
  seq\klib\hmm_delete_data(input_hd)
  ```

  **C implementation:** [khmm.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-46)

  Source: [khmm.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-69) · [LMX adapter: seq.lm2:4355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4355)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_a34e58252f35fa8b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: khmm.h:69 (klib: hmm_delete_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-69) · [LMX adapter: seq.lm2:4355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4355)

- [`seq\hmm_delete_exp`](../../docs/core_catalog/bindings/seq.lm2#L4369)

  **Call shape [`hmm_delete_exp`](../../docs/core_catalog/bindings/seq.lm2#L4369):**

  ```lm2
  seq\klib\hmm_delete_exp(input_he)
  ```

  **C implementation:** [khmm.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-71)

  Source: [khmm.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-72) · [LMX adapter: seq.lm2:4365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4365)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_b4ecf8377bdac2a5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: khmm.h:72 (klib: hmm_delete_exp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-72) · [LMX adapter: seq.lm2:4365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4365)

- [`seq\hmm_delete_par`](../../docs/core_catalog/bindings/seq.lm2#L4379)

  **Call shape [`hmm_delete_par`](../../docs/core_catalog/bindings/seq.lm2#L4379):**

  ```lm2
  seq\klib\hmm_delete_par(input_hp)
  ```

  **C implementation:** [khmm.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-24)

  Source: [khmm.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-66) · [LMX adapter: seq.lm2:4374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4374)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_7fcbac7ebdf22e16).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: khmm.h:66 (klib: hmm_delete_par)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-66) · [LMX adapter: seq.lm2:4374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4374)

- [`seq\hmm_expect`](../../docs/core_catalog/bindings/seq.lm2#L3670)

  expected counts of transitions and emissions

  **Call shape [`hmm_expect`](../../docs/core_catalog/bindings/seq.lm2#L3670):**

  ```lm2
  seq\klib\hmm_expect(input_hp input_hd)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  expected counts

  </details>

  **C implementation:** [khmm.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-297)

  Source: [khmm.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-295) · [khmm.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-84) · [LMX adapter: seq.lm2:3660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3660)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_52e3a753c87ca7f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: khmm.h:85 (klib: hmm_expect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-85) · [LMX adapter: seq.lm2:3660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3660)

- [`seq\hmm_forward`](../../docs/core_catalog/bindings/seq.lm2#L3742)

  forward algorithm

  **Call shape [`hmm_forward`](../../docs/core_catalog/bindings/seq.lm2#L3742):**

  ```lm2
  seq\klib\hmm_forward(input_hp input_hd)
  ```

  **C implementation:** [khmm.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-145)

  Source: [khmm.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-143) · [khmm.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-76) · [LMX adapter: seq.lm2:3724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3724)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_8389c1ec5280e5e2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: khmm.h:76 (klib: hmm_forward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-76) · [LMX adapter: seq.lm2:3724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3724)

- [`seq\hmm_lk`](../../docs/core_catalog/bindings/seq.lm2#L4290)

  log-likelihood of the observations (natural based)

  **Call shape [`hmm_lk`](../../docs/core_catalog/bindings/seq.lm2#L4290):**

  ```lm2
  seq\klib\hmm_lk(input_hd)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  log-likelihood of the observation

  </details>

  **C implementation:** [khmm.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-245)

  Source: [khmm.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-243) · [khmm.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-78) · [LMX adapter: seq.lm2:4283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4283)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_f29b7270c41e4a0e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: khmm.h:79 (klib: hmm_lk)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-79) · [LMX adapter: seq.lm2:4283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4283)

- [`seq\hmm_new_data`](../../docs/core_catalog/bindings/seq.lm2#L3242)

  initialize and destroy hmm_data_t

  **Call shape [`hmm_new_data`](../../docs/core_catalog/bindings/seq.lm2#L3242):**

  ```lm2
  seq\klib\hmm_new_data(input_L input_seq input_hp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  new/delete hmm_data_t

  </details>

  **C implementation:** [khmm.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-37)

  Source: [khmm.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-35) · [khmm.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-67) · [LMX adapter: seq.lm2:3231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3231)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_56c17ecfddd8f7d6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: khmm.h:68 (klib: hmm_new_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-68) · [LMX adapter: seq.lm2:3231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3231)

- [`seq\hmm_new_exp`](../../docs/core_catalog/bindings/seq.lm2#L4302)

  initialize and destroy hmm_exp_t

  **Call shape [`hmm_new_exp`](../../docs/core_catalog/bindings/seq.lm2#L4302):**

  ```lm2
  seq\klib\hmm_new_exp(input_hp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  new/delete hmm_exp_t

  </details>

  **C implementation:** [khmm.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-60)

  Source: [khmm.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-58) · [khmm.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-70) · [LMX adapter: seq.lm2:4295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4295)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_eef47ff45daf158f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: khmm.h:71 (klib: hmm_new_exp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-71) · [LMX adapter: seq.lm2:4295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4295)

- [`seq\hmm_new_par`](../../docs/core_catalog/bindings/seq.lm2#L2686)

  initialize and destroy hmm_par_t

  **Call shape [`hmm_new_par`](../../docs/core_catalog/bindings/seq.lm2#L2686):**

  ```lm2
  seq\klib\hmm_new_par(input_m input_n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  new/delete hmm_par_t

  </details>

  **C implementation:** [khmm.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-10)

  Source: [khmm.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-8) · [khmm.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-64) · [LMX adapter: seq.lm2:2678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2678)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_146269dc5da7c7de).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: khmm.h:65 (klib: hmm_new_par)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-65) · [LMX adapter: seq.lm2:2678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2678)

- [`seq\hmm_post_decode`](../../docs/core_catalog/bindings/seq.lm2#L3751)

  posterior decoding

  **Call shape [`hmm_post_decode`](../../docs/core_catalog/bindings/seq.lm2#L3751):**

  ```lm2
  seq\klib\hmm_post_decode(input_hp input_hd)
  ```

  **C implementation:** [khmm.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-264)

  Source: [khmm.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-262) · [khmm.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-82) · [LMX adapter: seq.lm2:3724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3724)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_896d6db68f4a1387).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: khmm.h:83 (klib: hmm_post_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-83) · [LMX adapter: seq.lm2:3724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3724)

- [`seq\hmm_post_state`](../../docs/core_catalog/bindings/seq.lm2#L3690)

  posterior probability at the position on the sequence

  **Call shape [`hmm_post_state`](../../docs/core_catalog/bindings/seq.lm2#L3690):**

  ```lm2
  seq\klib\hmm_post_state(input_hp input_hd input_u input_prob)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  posterior probability of states

  </details>

  **C implementation:** [khmm.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-286)

  Source: [khmm.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-284) · [khmm.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-80) · [LMX adapter: seq.lm2:3675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3675)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_d49a601b24731755).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: khmm.h:81 (klib: hmm_post_state)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-81) · [LMX adapter: seq.lm2:3675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3675)

- [`seq\hmm_pre_backward`](../../docs/core_catalog/bindings/seq.lm2#L4386)

  precalculate hp->ae

  **Call shape [`hmm_pre_backward`](../../docs/core_catalog/bindings/seq.lm2#L4386):**

  ```lm2
  seq\klib\hmm_pre_backward(input_hp)
  ```

  **C implementation:** [khmm.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-194)

  Source: [khmm.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-192) · [khmm.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-75) · [LMX adapter: seq.lm2:4374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4374)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_4fb2bac07983c619).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: khmm.h:75 (klib: hmm_pre_backward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-75) · [LMX adapter: seq.lm2:4374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4374)

- [`seq\hmm_simulate`](../../docs/core_catalog/bindings/seq.lm2#L3655)

  simulate sequences

  **Call shape [`hmm_simulate`](../../docs/core_catalog/bindings/seq.lm2#L3655):**

  ```lm2
  seq\klib\hmm_simulate(input_hp input_L)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  simulate sequence

  </details>

  **C implementation:** [khmm.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-386)

  Source: [khmm.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-384) · [khmm.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-91) · [LMX adapter: seq.lm2:3646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3646)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_d936d36d9ec5b7c2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: khmm.h:92 (klib: hmm_simulate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-92) · [LMX adapter: seq.lm2:3646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3646)

- [`seq\kr_drand_r`](../../docs/core_catalog/bindings/seq.lm2#L4435)

  **Call shape [`kr_drand_r`](../../docs/core_catalog/bindings/seq.lm2#L4435):**

  ```lm2
  seq\klib\kr_drand_r(input_r)
  ```

  **Implementation in header:** [krng.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=en#line-47) · [LMX adapter: seq.lm2:4430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4430)

  Source: [krng.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=en#line-47) · [LMX adapter: seq.lm2:4430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4430)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_e04f1401b500c272).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kr_rand_r`](../../docs/core_catalog/bindings/seq.lm2#L4444)

  **Call shape [`kr_rand_r`](../../docs/core_catalog/bindings/seq.lm2#L4444):**

  ```lm2
  seq\klib\kr_rand_r(input_r)
  ```

  **Implementation in header:** [krng.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=en#line-16) · [LMX adapter: seq.lm2:4439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4439)

  Source: [krng.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=en#line-16) · [LMX adapter: seq.lm2:4439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4439)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_4bd0f812a24298f5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kr_srand_r`](../../docs/core_catalog/bindings/seq.lm2#L3981)

  **Call shape [`kr_srand_r`](../../docs/core_catalog/bindings/seq.lm2#L3981):**

  ```lm2
  seq\klib\kr_srand_r(input_r input_seed)
  ```

  **Implementation in header:** [krng.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=en#line-41) · [LMX adapter: seq.lm2:3975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3975)

  Source: [krng.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=en#line-41) · [LMX adapter: seq.lm2:3975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3975)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_876368020a19db7b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\stbds_rand_seed`](../../docs/core_catalog/bindings/seq.lm2#L5681)

  for security against attackers, seed the library with a random number, at least time() but stronger is better

  **Call shape [`stbds_rand_seed`](../../docs/core_catalog/bindings/seq.lm2#L5681):**

  ```lm2
  seq\stb\stbds_rand_seed(input_seed)
  ```

  **Implementation in header:** [stb_ds.h:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-907) · [LMX adapter: seq.lm2:5676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5676)

  Source: [stb_ds.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-514) · [LMX adapter: seq.lm2:5676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5676) · [stb_ds.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-515) · [LMX adapter: seq.lm2:5676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5676)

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

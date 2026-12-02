# 107. Dirty Flag

Lazy updating of a derived maximum, combining several writes into one recomputation.

Dirty Flag marks derived data stale when its source changes and updates it when the result is needed. Every mutation path must set the flag. This is the central mechanism in [Nystrom's chapter](https://github.com/munificent/game-programming-patterns/blob/master/book/dirty-flag.markdown).

## Language pair

C++ is characteristic of derived-data caches in an engine; JavaScript is characteristic of interface state and browser visualization. The comparison uses standard maximum search and explicitly shows the cache invalidation boundary.

## Shared contract

The primary data is an arbitrary finite array of integers in the common `int32` range. The derived quantity is the maximum; for an empty array, this scenario defines the result as `0`. This is a convention of this scenario: standard LMX `maximum` still reports `SequenceSize` on an empty array.

Creation and `reset(values)` copy input elements and set `dirty = 1` without recomputing anything. `set(index, value)` changes exactly one position and sets the flag, **including when writing the previous value**. An invalid index yields `InvalidIndex` before any state change. Direct client writes to internal fields are outside the API in every language.

`get()` recomputes the result only when the flag is set, writes `cached`, clears the flag, and increments `rebuilds` by exactly one. A repeated `get()` without data changes returns the cache without a new computation. The counter starts at zero for a new object; `reset` preserves it. An empty array also has one lazy recomputation on its first read. Before the first read, `cached = 0` and is not considered current.

Input arrays are independent of internal storage after creation and `reset`. A `set` error preserves `values`, `cached`, `dirty`, and `rebuilds`. The operation sequence may be empty; if there are no reads, there are no recomputations. The operation count in the comparison domain does not exceed `2147483647`, keeping the counter within the common exact range.

**Reference observation.** For `[3,1,5]`, `get,get,set(0,9),set(2,2),get,get` yields read values `[5,5,9,9]` and counters at reads `[1,1,2,2]`. Two writes between reads cause one recomputation. After resetting to `[-4,-7]`, the maximum is `-4`; after resetting to `[]`, it is `0`.

## LMX: shared mechanism

This file is included exactly once in each selected variant. A complete variant consists of the shared part and one of the two clients below; its boundary is not limited to the client call.

```lmx
CachedMaximum:
    @: values 0
    int: dirty 1
    int: cached 0
    int: rebuilds 0

CacheMake:
    []int: values
    return: @
    make:
        @: state (@: values 0; int: dirty 1; int: cached 0; int: rebuilds 0)
        return: CacheWrite\reset(state; values)

CacheWrite:
    @CachedMaximum: state
    []int: values
    int: index
    int: value
    return: @
    reset:
        []int: owned [copy(values)]
        state\values := @owned
        state\dirty := 1
        return: state
    set:
        throws: InvalidIndex
        if: index < 0 || index >= length(state\values)
            throw: InvalidIndex()
        state\values[index] := value
        state\dirty := 1
        return: state

CacheRead:
    @CachedMaximum: state
    return: int
    get:
        throws: copy(@Maximum\calculate\throws)
        if: state\dirty != 0
            state\cached := Maximum\calculate(state\values)
            state\dirty := 0
            state\rebuilds += 1
        return: state\cached
```

[Shared source](examples/lmx/shared/107_dirty_flag.lm3).

## LMX — procedural

```lmx
Maximum:
    []int: values
    return: int
    calculate:
        throws:
        if: length(values) = 0
            return: 0
        int: result values[0]
        int: i 1
        while: i < length(values)
            if: values[i] > result
                result := values[i]
            i += 1
        return: result
```

[Procedural client](examples/lmx/procedural/107_dirty_flag.lm3) + [shared part](examples/lmx/shared/107_dirty_flag.lm3).

## LMX — functional

```lmx
Maximum:
    []int: values
    return: int
    calculate:
        throws: copy(@maximum\throws)
        if: length(values) = 0
            return: 0
        return: \maximum(values)
```

[Functional client](examples/lmx/107_dirty_flag.lm3) + [shared part](examples/lmx/shared/107_dirty_flag.lm3).

## LMX analysis

The cache policy is defined once in the shared file. Exactly one definition of `Maximum\calculate` is selected for the build: an explicit loop search or a call to the existing generic `maximum`. The cache template does not add a specialized “int-only maximum” to the core.

`CacheRead\get` copies Throws from the selected computation. If the computation fails, assignment to `cached`, flag clearing, and counter increment do not occur; another attempt is still required. A separate catching wrapper for comparing the error is unnecessary.

Operational calls: `@: cache CacheMake\make([3 1 5])`, followed by `CacheRead\get(cache)`. Writing uses named arguments: `CacheWrite\set(state := cache; index := 0; value := 9)`. This matters: `CacheWrite` also declares `values` for `reset`, so three positional arguments for `set` are not shown here. `CacheWrite\reset(cache; [-4 -7])` changes the primary array and defers computation until a read.

## C++

```cpp
#include <algorithm>
#include <stdexcept>
#include <vector>

struct CachedMaximum {
    std::vector<int> values;
    bool dirty = true;
    int cached = 0;
    int rebuilds = 0;
    explicit CachedMaximum(const std::vector<int>& input) : values(input) {}
    void reset(const std::vector<int>& input) {
        values = input;
        dirty = true;
    }
    void set(int index, int value) {
        if (index < 0 || static_cast<std::size_t>(index) >= values.size())
            throw std::out_of_range("InvalidIndex");
        values[index] = value;
        dirty = true;
    }
    int get() {
        if (dirty) {
            cached = values.empty() ? 0 : *std::max_element(values.begin(), values.end());
            ++rebuilds;
            dirty = false;
        }
        return cached;
    }
};
```

[Full source](examples/cpp/107_dirty_flag.cpp).

## JavaScript

```javascript
export class CachedMaximum {
    constructor(values) {
        this.rebuilds = 0;
        this.cached = 0;
        this.reset(values);
    }
    reset(values) {
        this.values = values.slice();
        this.dirty = true;
    }
    set(index, value) {
        if (index < 0 || index >= this.values.length)
            throw new RangeError("InvalidIndex");
        this.values[index] = value;
        this.dirty = true;
    }
    get() {
        if (this.dirty) {
            this.cached = this.values.length === 0 ? 0 :
                this.values.reduce((a, b) => Math.max(a, b));
            ++this.rebuilds;
            this.dirty = false;
        }
        return this.cached;
    }
}
```

[Full source](examples/javascript/107_dirty_flag.mjs).

## Comparison

The functional LMX form, C++ max_element, and JavaScript reduce with Math.max use standard sequence operations. The cache lifecycle itself remains in the code shown for each language. The computation counter distinguishes the pattern from a program that returns the same maximum but repeats the traversal every time. After replacing the previous maximum element, simply updating one sum is insufficient to obtain the maximum; the chosen example shows a real need to rescan.

## Boundary and limitations

One sequential owner. This is a cache of one derived value, not memoization over argument history. There is no background recomputation, concurrent readers, disk persistence, deduplication of equal writes, or speedup measurement. Speedup depends on write and read frequency; the mere presence of a flag does not prove a time benefit.

Calls, test-input parsing, assertions, and result serialization are in test adapters. They are consistently excluded from the boundary of the mechanism being compared. Memory costs and system resource-allocation failures are not compared through a portable error code.

## Validation

[Shared fixtures and expected results](tests/fixture_expectations.json), [executable run](tests/validate.py), [report](tests/validation_results.json). The reference implementations run on the tool versions stated in the report. For the new LMX listings, **parser: NOT_RUN; runtime: NOT_RUN**: the working archive does not provide the LMX parser or runtime. Agreement between sources, Markdown, and JSON is checked separately and is not claimed as syntax validation.

## English explanation

A cached maximum is invalidated by reset and every successful indexed write, including a same-value write. Reads recompute at most once between mutations. Empty input yields the scenario fallback zero. Invalid writes are atomic. Reset copies the caller input and preserves the lifetime rebuild count. Tests inspect cache state and rebuild counts, not only returned maxima.



## Sources

- [Robert Nystrom — Dirty Flag, original author repository](https://github.com/munificent/game-programming-patterns/blob/master/book/dirty-flag.markdown) — A flag for stale derived data and a unified mutation boundary.
- [C++ working draft — minimum and maximum](https://eel.is/c++draft/alg.min.max) — The max_element contract and an empty range.
- [ECMAScript — Array.prototype.reduce](https://tc39.es/ecma262/multipage/indexed-collections.html#sec-array.prototype.reduce) — Sequential folding of array elements.

LMX specification: [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [comparison rules](../COMPARISON_RULES.md). Shared operations used: [collections.lmx](../LMX_Fn_Receivers/src/collections.lmx), [coreStandardFunctional.lmx](../LMX_Fn_Receivers/src/coreStandardFunctional.lmx), [coreStandardNumeric.lmx](../LMX_Fn_Receivers/src/coreStandardNumeric.lmx), [name publication](../LMX_Fn_Receivers/src/public.lmx).

## Complete source size

| Form | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX — procedural | 832 | 53 |
| LMX — functional | 776 | 47 |
| C++ | 555 | 28 |
| JavaScript | <span style="color:#176233"><u>438</u></span> | 26 |

For each LMX form, all of its source_files are counted, including shared definitions exactly once. All declarations and Throws contribute to the size. Green underlining marks the minimum complete comparable listing; equal minima are highlighted together.

# 100. Lower bound / binary boundary search

Find the first position where an element ceases to be less than the key; equal values remain to the right of the boundary.

## Contract and useful result

items is a finite random-access sequence of any valid type; needle is an independent value, not necessarily of the same type. less(element, needle) is a stable, total int predicate that does not modify inputs. For the selected key, the input is already partitioned into a true prefix and a false suffix. The index of the first false position is returned, or n. Sortedness is not checked by a linear pass; equality is never invoked. Empty input yields 0 without calling less. In LMX, needle is passed as a single prepared record `(needle record)`; the existing FxApply supports the actual element and key types. Thus there is no restriction to int or to comparator arguments of the same type.

## Why these languages

C++ represents generic algorithms and an explicit comparator; Python represents ordinary ordered collections and bisect. The main listings on both sides show the binary algorithm, so the size of a ready-made library call is not compared with another language's implementation body.

## Algorithm, sources, and cost

The partition contract and logarithmic number of comparisons are described in the C++ working draft; Python bisect_left returns the left boundary and uses ordering without testing equality.

[C++ working draft: lower_bound](https://eel.is/c++draft/lower.bound); [Python: bisect_left](https://docs.python.org/3/library/bisect.html).

Procedural form: O(log(n+1)) accesses to the random-access input and comparator calls, with O(1) additional values. The functional form recursively narrows the same interval and has O(log(n+1)) call depth without assuming tail-call optimization. Callback cost is accounted for separately.

The existing std::lower_bound and bisect_left APIs already express the domain operation. Its shared LMX equivalent, lowerBound, is included in the core; this page compares implementations. Additional user clients should use the existing APIs consistently on all sides.

## LMX: shared contract of the two forms

Both forms choose the same middle and produce the same sequence of less calls. The canonical procedural source resides in the shared core as FxLowerBound; the file under procedural is only a fixture alias and does not replace the body for measurement. The functional form shows a standalone recursive implementation without while.

Before the callback, both forms explicitly save the required references and bounds in CODE-local fields: comparator reentry into the same DATA owner does not change the continuation of the outer search. An empty LowerBoundStep range returns the saved lower bound before reading items, needle, and less. The top-level run returns 0 for an empty Array before reading needle/less; this is an explicit demand boundary of this implementation, not automatic argument freezing.

| Style | Ordinary call after startup |
| --- | --- |
| Procedural | `FxLowerBound\lowerBound(items needleRecord less)` |
| Functional | `LowerBound\run(items needleRecord less)` |

## LMX — procedural

The complete [canonical core source](../LMX_Fn_Receivers/src/lowerBound.lmx) is shown below; the fixture alias under procedural is not itself the implementation being measured.

```lmx
FxLowerBound:
    @: items
    @: needle
    @: less
    return: int
    lowerBound:
        throws: copy(@FxSeqInfo\get\throws) copy(@FxSeqRead\read\throws) copy(@FxApply\apply\throws) copy(@FxSeqPredicate\truth\throws)
        @: sourceItems := items
        FxSeqInfo\get(sourceItems)
        int: low := 0
        int: high := length(sourceItems)
        if: high = 0
            return: 0
        @: sought := needle
        @: compare := less
        while: low < high
            int: middle := low + (high - low) / 2
            @: item := FxSeqRead\read(sourceItems middle)
            @: flag := FxApply\apply(compare, FxTwo\make(item sought))
            if: FxSeqPredicate\truth(flag) != 0
                low := middle + 1
            else:
                high := middle
        ---
        return: low
```

## LMX — functional

[Source](examples/lmx/100_lower_bound.lm3).

```lmx
LowerBoundStep:
    @: items
    @: needle
    @: less
    int: low
    int: high
    return: int
    search:
        throws: copy(@FxSeqRead\read\throws) copy(@FxApply\apply\throws) copy(@FxSeqPredicate\truth\throws)
        int: begin := low
        int: finish := high
        if: begin >= finish
            return: begin
        @: sourceItems := items
        @: searchKey := needle
        @: comparator := less
        int: middle := begin + (finish - begin) / 2
        @: item := FxSeqRead\read(sourceItems middle)
        @: flag := FxApply\apply(comparator, FxTwo\make(item searchKey))
        if: FxSeqPredicate\truth(flag) != 0
            return: search(sourceItems, searchKey, comparator, middle + 1, finish)
        return: search(sourceItems searchKey comparator begin middle)

LowerBound:
    @: items
    @: needle
    @: less
    return: int
    run:
        throws: copy(@FxSeqInfo\get\throws) copy(@LowerBoundStep\search\throws)
        @: sourceItems := items
        FxSeqInfo\get(sourceItems)
        int: count := length(sourceItems)
        if: count = 0
            return: 0
        return: LowerBoundStep\search(sourceItems needle less 0 count)
```

## Python

[Full source](examples/python/100_lower_bound.py).

```python
from operator import lt


def lower_bound(items, needle, less=lt):
    low, high = 0, len(items)
    while low < high:
        middle = low + (high - low) // 2
        if less(items[middle], needle):
            low = middle + 1
        else:
            high = middle
    return low
```

## C++

[Full source](examples/cpp/100_lower_bound.cpp).

```cpp
#include <cstddef>
#include <functional>
#include <vector>

template<class T, class U, class Less = std::less<>>
std::size_t lowerBound(const std::vector<T>& items, const U& needle, Less less = {}) {
    std::size_t low = 0, high = items.size();
    while (low < high) {
        const auto middle = low + (high - low) / 2;
        if (less(items[middle], needle)) low = middle + 1;
        else high = middle;
    }
    return low;
}
```

## Reference scenarios

All fixed cases for this task from [cases.json](tests/cases.json) are shown below; the algorithm also accepts other valid inputs.

| Case | Input | Expected result |
| --- | --- | --- |
| `lb_empty` | `{"items":[],"needle":2}` | `0` |
| `lb_duplicates` | `{"items":[1,2,2,2,7],"needle":2}` | `1` |
| `lb_after` | `{"items":[1,2,7],"needle":8}` | `3` |
| `lb_before` | `{"items":[1,2,7],"needle":-5}` | `0` |
| `lb_between` | `{"items":[1,4,7],"needle":5}` | `2` |

## Complete source size

| Form | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX — procedural | 506 | 25 |
| LMX — functional | 810 | 35 |
| Python | <span style="color:#176233"><u>182</u></span> | 10 |
| C++ | 328 | 13 |

Each size includes the shared code, the code specific to that version and all failure declarations. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

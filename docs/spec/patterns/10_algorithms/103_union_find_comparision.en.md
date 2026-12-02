# 103. Union–find / disjoint sets

Merge an arbitrary sequence of pairs and return the component representative for each vertex.

## Contract and useful result

n is a nonnegative number of elements 0..n-1. pairs is a finite sequence of two-element pairs of valid indices. Initially, each element forms its own set. For each pair, roots are found using path halving; the smaller component is attached to the larger. For equal sizes, the root of the pair's first argument wins. Merging an already connected component and self-union make no change. The result is n representatives after all operations; input pairs are unchanged. n=0 permits only an empty pair list and returns []. The exact representatives under the tie rule are observable, not merely a matching component count.

## Why these languages

C++ and Java are characteristic languages for indexed data structures. Both have mutable dense arrays, so the same union-by-size and path-halving algorithms are compared, rather than a persistent structure against a mutable array.

## Algorithm, sources, and cost

The implementation provided by the authors of Algorithms links components by size and shortens paths by moving to the grandparent; its description distinguishes the worst-case cost of an individual operation from the amortized bound for a sequence.

[Sedgewick / Wayne: weighted union with path halving](https://algs4.cs.princeton.edu/15uf/WeightedQuickUnionPathHalvingUF.java.html).

Initialization is O(n); for m unions and the final traversal, the standard amortized bound is O(n+(m+n)α(n)), with O(n) space. An individual operation is not claimed to be unconditionally O(1). The functional form adds temporary map results of O(n).

C++ vector(n,value) and Java Arrays.fill specify initial values. LMX uses the shared fill for the same action; parent[i]=i is shown as part of the algorithm, so no new specialized iota is hidden in the example.

## LMX: shared contract of the two forms

Local path compression and merging themselves form one shared mutable body. The procedural form contains initialization, union, and result-output loops; the functional form expresses these passes through map/foldl/map. This makes the fullest use of the existing shared traversals while preserving this algorithm; turning the working forest into a persistent value would change the representation contract and cost, so no such claim is made here.

The selected driver is part of the fixture, not a special entry point. The root starts as an L3 Thread without DATA; the ordinary call specified below is performed after startup. Shared methods are available in the same graph. Working data is passed as explicit arguments; the callback receives a state reference through a bound partial prefix.

| Style | Ordinary call after startup |
| --- | --- |
| Procedural | `UnionFind\run(n; pairs; DsuProcedural\run)` |
| Functional | `UnionFind\run(n; pairs; DsuFunctional\run)` |

[Shared AlgorithmArray — complete body](README.md#общая-подготовка-массива), [source](examples/lmx/common/array.lm3), allocates an array and explicitly fills it using [core fill](../LMX_Fn_Receivers/src/fill.lmx). Its body is included once in the complete boundary of each style. It does not assume a zero-valued resize result and does not hide the task algorithm.

### Shared preparation and step implementation

[Source](examples/lmx/common/103_union_find.lm3). This is a necessary part of both complete listings; its cost does not disappear in the comparison.

```lmx
DsuState:
    int: n 0
    @: pairs 0
    @: parent 0
    @: size 0
    @: labels 0

UnionFind:
    int: n
    @: pairs
    @: traverse
    return: @
    run:
        throws: copy(@AlgorithmArray\make\throws) copy(@FxSeqAllocate\make\throws) copy(@FxApply\apply\throws)
        @: state (int: n 0; @: pairs 0; @: parent 0; @: size 0; @: labels 0)
        state\n := n
        state\pairs := pairs
        state\parent := FxSeqAllocate\make([]int; n)
        state\size := AlgorithmArray\make([]int; n; (1 record))
        state\labels := FxSeqAllocate\make([]int; n)
        FxApply\apply(traverse; FxOne\make(state))
        return: state\labels

DsuInitialize:
    @: state
    int: vertex
    return: int
    run:
        throws: ReceiverIndex
        state\parent[vertex] := vertex
        return: vertex

DsuRoot:
    @: state
    int: vertex
    return: int
    run:
        throws: ReceiverIndex
        while: state\parent[vertex] != vertex
            state\parent[vertex] := state\parent[state\parent[vertex]]
            vertex := state\parent[vertex]
        return: vertex

DsuJoin:
    @: state
    int: count
    @: pair
    return: int
    run:
        throws: copy(@DsuRoot\run\throws)
        int: a DsuRoot\run(state; pair[0])
        int: b DsuRoot\run(state; pair[1])
        if: a = b
            return: count
        if: state\size[a] < state\size[b]
            (a b) := (b a)
        state\parent[b] := a
        state\size[a] += state\size[b]
        return: count - 1

DsuEmit:
    @: state
    int: vertex
    return: int
    run:
        throws: copy(@DsuRoot\run\throws)
        state\labels[vertex] := DsuRoot\run(state; vertex)
        return: state\labels[vertex]
```

## LMX — procedural

[Source](examples/lmx/procedural/103_union_find.lm3); the shared part above is required.

```lmx
DsuProcedural:
    @: state
    return: int
    run:
        throws: copy(@DsuInitialize\run\throws) copy(@DsuJoin\run\throws) copy(@DsuEmit\run\throws)
        int: vertex 0
        while: vertex < state\n
            DsuInitialize\run(state; vertex)
            vertex += 1
        int: count state\n
        int: i 0
        while: i < length(state\pairs)
            count := DsuJoin\run(state; count; state\pairs[i])
            i += 1
        vertex := 0
        while: vertex < state\n
            DsuEmit\run(state; vertex)
            vertex += 1
        return: count
```

## LMX — functional

[Source](examples/lmx/103_union_find.lm3); the shared part above is required.

```lmx
DsuFunctional:
    @: state
    return: int
    run:
        throws: copy(@range\throws) copy(@map\throws) copy(@foldl\throws) copy(@partial\throws)
        @: vertices range(0; state\n)
        map(vertices; partial(@DsuInitialize\run; (state)))
        int: count \foldl(state\pairs; (state\n record); partial(@DsuJoin\run; (state)))
        map(vertices; partial(@DsuEmit\run; (state)))
        return: count
```

## C++

[Full source](examples/cpp/103_union_find.cpp).

```cpp
#include <array>
#include <utility>
#include <vector>

std::vector<int> unionFind(int n, const std::vector<std::array<int, 2>>& pairs) {
    std::vector<int> parent(n), size(n, 1), labels(n);
    for (int vertex = 0; vertex < n; ++vertex) parent[vertex] = vertex;
    const auto root = [&](int vertex) {
        while (parent[vertex] != vertex) {
            parent[vertex] = parent[parent[vertex]];
            vertex = parent[vertex];
        }
        return vertex;
    };
    for (const auto& pair : pairs) {
        auto a = root(pair[0]), b = root(pair[1]);
        if (a == b) continue;
        if (size[a] < size[b]) std::swap(a, b);
        parent[b] = a;
        size[a] += size[b];
    }
    for (int vertex = 0; vertex < n; ++vertex) labels[vertex] = root(vertex);
    return labels;
}
```

## Java

[Full source](examples/java/103_union_find.java).

```java
import java.util.Arrays;

final class UnionFindExample {
    private static int root(int[] parent, int vertex) {
        while (parent[vertex] != vertex) {
            parent[vertex] = parent[parent[vertex]];
            vertex = parent[vertex];
        }
        return vertex;
    }

    static int[] run(int n, int[][] pairs) {
        int[] parent = new int[n], size = new int[n], labels = new int[n];
        Arrays.fill(size, 1);
        for (int vertex = 0; vertex < n; ++vertex) parent[vertex] = vertex;
        for (int[] pair : pairs) {
            int a = root(parent, pair[0]), b = root(parent, pair[1]);
            if (a == b) continue;
            if (size[a] < size[b]) {
                int saved = a;
                a = b;
                b = saved;
            }
            parent[b] = a;
            size[a] += size[b];
        }
        for (int vertex = 0; vertex < n; ++vertex) labels[vertex] = root(parent, vertex);
        return labels;
    }
}
```

## Reference scenarios

All fixed cases for this task from [cases.json](tests/cases.json) are shown below; the algorithm also accepts other valid inputs.

| Case | Input | Expected result |
| --- | --- | --- |
| `dsu_empty` | `{"n":0,"pairs":[]}` | `[]` |
| `dsu_tie_and_repeat` | `{"n":6,"pairs":[[0,1],[2,3],[1,3],[4,4],[0,2]]}` | `[0,0,0,0,4,5]` |
| `dsu_size_wins` | `{"n":5,"pairs":[[1,2],[1,3],[0,3]]}` | `[1,1,1,1,4]` |

## Comparative publication and validation

The complete sizes of both LMX forms have been recalculated from the current sources and are listed below. Shared parts are included exactly once in every boundary that uses them; all declarations and Throws are retained.

The programs in other languages were checked with a [reproducible runner](tests/run_foreign.py), fixed cases, and 120 generated inputs per task. The [execution report](tests/validation.json) distinguishes this from unconfirmed LMX execution. Callback and resource failures are not replaced with fictitious success; violation of explicitly listed preconditions is not a claimed error-recovery API.

## Complete source size

| Form | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX — procedural | 1724 | 91 |
| LMX — functional | 1678 | 82 |
| C++ | <span style="color:#176233"><u>578</u></span> | 23 |
| Java | 608 | 28 |

For each LMX form, all of its source_files are counted, including shared definitions exactly once. All declarations and Throws contribute to the size. Green underlining marks the minimum complete comparable listing; equal minima are highlighted together.

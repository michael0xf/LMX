# 105. Dijkstra / weighted shortest paths

Compute shortest distances in a directed graph with nonnegative weights.

## Contract and useful result

graph is an array of rows of edges [vertex, weight]; vertices are 0..V-1, and weights are exact nonnegative integers. Self-loops, zero weights, and parallel edges are allowed. When V>0, start is valid; when V=0, start=-1 is used. The result contains V exact distances, with -1 denoting an unreachable vertex. The shared comparison domain requires every considered distance[u]+weight sum to fit in signed 64-bit; LMX stores them in []bigint, Python in int, and C++ in int64_t. This is an explicit common boundary of the machine-level C++ implementation, not a property of LMX bigint. On equal distances, the smaller vertex is selected first; the original graph is unchanged. Negative weights are outside the contract and are not checked by a hidden extra pass.

## Why these languages

C++ is natural for numerical graph algorithms with explicit memory costs; Python is natural for a compact, verifiable implementation. Every language uses the same version with a linear search for the minimum unsettled vertex; neither side has a heap.

## Algorithm, sources, and cost

Boost.Graph describes minimum-current-label selection, relaxation, and the requirement for nonnegative weights. Its existing library implementation uses a priority queue; its stronger bound is not transferred to the linear selection shown here.

[Boost.Graph: Dijkstra shortest paths](https://www.boost.org/doc/libs/1_82_0/libs/graph/doc/dijkstra_shortest_paths.html).

For these specific bodies: O(V²+E) time and O(V) primary working state. This follows from at most V minimum selections over V vertices and one examination of each reachable edge. The functional range/collect operations add temporary sequences of O(V) live size; they do not change the algorithm into a heap variant.

heapq and priority_queue are neither imported nor replaced by a nonexistent LMX function. The shared map/foldl/collect/fill remain standard core operations; all domain-specific selection and relaxation logic is visible on the page.

## LMX: shared contract of the two forms

DijkstraPick and DijkstraRelax are shared. The procedural form contains explicit passes over steps, vertices, and edges. The functional form uses foldl for selection and relaxation, and collect for the sequence of settled vertices until Stop. The -1 sentinel is not confused with a reachable zero distance. LMX bigint avoids artificially narrowing its arithmetic to match the reference C++ type.

The selected driver is part of the fixture, not a special entry point. The root starts as an L3 Thread without DATA; the ordinary call specified below is performed after startup. Shared methods are available in the same graph. Working data is passed as explicit arguments; the callback receives a state reference through a bound partial prefix.

| Style | Ordinary call after startup |
| --- | --- |
| Procedural | `Dijkstra\run(graph; start; DijkstraProcedural\run)` |
| Functional | `Dijkstra\run(graph; start; DijkstraFunctional\run)` |

[Shared AlgorithmArray — complete body](README.md#общая-подготовка-массива), [source](examples/lmx/common/array.lm3), allocates an array and explicitly fills it using [core fill](../LMX_Fn_Receivers/src/fill.lmx). Its body is included once in the complete boundary of each style. It does not assume a zero-valued resize result and does not hide the task algorithm.

### Shared preparation and step implementation

[Source](examples/lmx/common/105_dijkstra.lm3). This is a necessary part of both complete listings; its cost does not disappear in the comparison.

```lmx
DijkstraState:
    @: graph 0
    int: n 0
    @: distance 0
    @: settled 0
    int: best -1

Dijkstra:
    @: graph
    int: start
    @: traverse
    return: @
    run:
        throws: copy(@AlgorithmArray\make\throws) copy(@FxApply\apply\throws) ReceiverIndex
        @: state (@: graph 0; int: n 0; @: distance 0; @: settled 0; int: best -1)
        state\graph := graph
        state\n := length(graph)
        state\distance := AlgorithmArray\make([]bigint; state\n; (-1 record))
        state\settled := AlgorithmArray\make([]int; state\n; (0 record))
        if: state\n = 0
            return: state\distance
        state\distance[start] := 0
        FxApply\apply(traverse; FxOne\make(state))
        return: state\distance

DijkstraPick:
    @: state
    int: chosen
    int: vertex
    return: int
    run:
        throws: ReceiverIndex
        if: state\settled[vertex] = 0 && state\distance[vertex] >= 0
            if: chosen = -1
                return: vertex
            if: state\distance[vertex] < state\distance[chosen]
                return: vertex
        ---
        return: chosen

DijkstraRelax:
    @: state
    int: ignored
    @: edge
    return: int
    run:
        throws: ReceiverIndex
        int: vertex edge[0]
        bigint: candidate state\distance[state\best] + edge[1]
        if: state\distance[vertex] = -1 || candidate < state\distance[vertex]
            state\distance[vertex] := candidate
        return: 0
```

## LMX — procedural

[Source](examples/lmx/procedural/105_dijkstra.lm3); the shared part above is required.

```lmx
DijkstraProcedural:
    @: state
    return: int
    run:
        throws: copy(@DijkstraPick\run\throws) copy(@DijkstraRelax\run\throws)
        int: step 0
        while: step < state\n
            state\best := -1
            int: vertex 0
            while: vertex < state\n
                state\best := DijkstraPick\run(state; state\best; vertex)
                vertex += 1
            if: state\best = -1
                return: 0
            state\settled[state\best] := 1
            @: row state\graph[state\best]
            int: i 0
            while: i < length(row)
                DijkstraRelax\run(state; 0; row[i])
                i += 1
            step += 1
        return: 0
```

## LMX — functional

[Source](examples/lmx/105_dijkstra.lm3); the shared part above is required.

```lmx
DijkstraStep:
    @: state
    return: int
    next:
        throws: copy(@range\throws) copy(@foldl\throws) copy(@partial\throws) ReceiverIndex Stop
        state\best := \foldl(range(0; state\n); (-1 record); partial(@DijkstraPick\run; (state)))
        if: state\best = -1
            throw: Stop()
        state\settled[state\best] := 1
        foldl(state\graph[state\best]; (0 record); partial(@DijkstraRelax\run; (state)))
        return: state\best

DijkstraFunctional:
    @: state
    return: int
    run:
        throws: copy(@collect\throws) copy(@partial\throws)
        collect(partial(@DijkstraStep\next; (state)))
        return: 0
```

## Python

[Full source](examples/python/105_dijkstra.py).

```python
def dijkstra(graph, start):
    distance = [-1] * len(graph)
    settled = [False] * len(graph)
    if not graph:
        return distance
    distance[start] = 0
    for _ in graph:
        best = -1
        for vertex, value in enumerate(distance):
            if not settled[vertex] and value >= 0:
                if best == -1 or value < distance[best]:
                    best = vertex
        if best == -1:
            break
        settled[best] = True
        for neighbor, weight in graph[best]:
            candidate = distance[best] + weight
            if distance[neighbor] == -1 or candidate < distance[neighbor]:
                distance[neighbor] = candidate
    return distance
```

## C++

[Full source](examples/cpp/105_dijkstra.cpp).

```cpp
#include <cstdint>
#include <utility>
#include <vector>

std::vector<std::int64_t> dijkstra(
    const std::vector<std::vector<std::pair<int, std::int64_t>>>& graph, int start) {
    std::vector<std::int64_t> distance(graph.size(), -1);
    std::vector<bool> settled(graph.size(), false);
    if (graph.empty()) return distance;
    distance[start] = 0;
    for (std::size_t step = 0; step < graph.size(); ++step) {
        int best = -1;
        for (int vertex = 0; vertex < static_cast<int>(graph.size()); ++vertex) {
            if (!settled[vertex] && distance[vertex] >= 0 &&
                (best == -1 || distance[vertex] < distance[best])) best = vertex;
        }
        if (best == -1) break;
        settled[best] = true;
        for (const auto& [neighbor, weight] : graph[best]) {
            const auto candidate = distance[best] + weight;
            if (distance[neighbor] == -1 || candidate < distance[neighbor])
                distance[neighbor] = candidate;
        }
    }
    return distance;
}
```

## Reference scenarios

All fixed cases for this task from [cases.json](tests/cases.json) are shown below; the algorithm also accepts other valid inputs.

| Case | Input | Expected result |
| --- | --- | --- |
| `dijkstra_empty` | `{"graph":[],"start":-1}` | `[]` |
| `dijkstra_relaxation` | `{"graph":[[[1,9],[2,2]],[[3,1]],[[1,1],[3,8]],[],[]],"start":0}` | `[0,3,2,4,-1]` |
| `dijkstra_zero_parallel` | `{"graph":[[[0,0],[1,7],[1,0]],[[2,0]],[[1,0]]],"start":0}` | `[0,0,0]` |
| `dijkstra_large` | `{"graph":[[[1,1000000000000]],[[2,1000000000000]],[]],"start":0}` | `[0,1000000000000,2000000000000]` |

## Comparative publication and validation

The complete sizes of both LMX forms have been recalculated from the current sources and are listed below. Shared parts are included exactly once in every boundary that uses them; all declarations and Throws are retained.

The programs in other languages were checked with a [reproducible runner](tests/run_foreign.py), fixed cases, and 120 generated inputs per task. The [execution report](tests/validation.json) distinguishes this from unconfirmed LMX execution. Callback and resource failures are not replaced with fictitious success; violation of explicitly listed preconditions is not a claimed error-recovery API.

## Complete source size

| Form | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX — procedural | 1592 | 80 |
| LMX — functional | 1683 | 76 |
| Python | <span style="color:#176233"><u>443</u></span> | 20 |
| C++ | 753 | 25 |

For each LMX form, all of its source_files are counted, including shared definitions exactly once. All declarations and Throws contribute to the size. Green underlining marks the minimum complete comparable listing; equal minima are highlighted together.

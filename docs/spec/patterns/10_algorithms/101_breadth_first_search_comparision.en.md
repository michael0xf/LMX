# 101. Breadth-first search / BFS

Compute the minimum number of edges from the start vertex to every vertex in the graph.

## Contract and useful result

graph is a finite directed graph represented as an array of neighbor rows; vertices have indices 0..V-1. Each row contains valid int indices, preserving order. Self-loops and duplicate edges are allowed. When V>0, start is a valid vertex; when V=0, start=-1 is used and an empty array is returned. The result contains V integer distances: start has 0, and unreachable vertices have -1. The original rows are unchanged. A vertex is marked visited when enqueued, so each vertex is enqueued at most once.

## Why these languages

Python shows compact processing of adjacency lists; Java shows explicit distance arrays and a FIFO queue bounded by capacity V. These are typical graph-traversal implementations with the same observable result.

## Algorithm, sources, and cost

Boost.Graph describes FIFO traversal with distance recorded when a vertex is discovered and an O(V+E) bound. Java Arrays documents explicit array filling; the new shared fill serves that role in LMX.

[Boost.Graph: breadth_first_search](https://www.boost.org/doc/libs/1_82_0/libs/graph/doc/breadth_first_search.html); [Java: Arrays.fill](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Arrays.html).

O(V+E) worst-case time and O(V) additional working state; unreachable edges are not traversed. The functional collect additionally creates a finite sequence of visited vertices of size at most V. The live-value size bound does not promise a particular runtime arena reclamation policy.

Ordinary arrays, a head index, and Python append are used. This does not require a separate hidden deque. fill is already included in the shared core; array allocation is not treated as a promise of zero-valued LMX elements.

## LMX: shared contract of the two forms

distance/queue preparation and the single BfsDiscover discovery step are shared. The procedural driver contains two while loops; the functional driver replaces the vertex stream with collect and neighbor traversal with foldl. distance, queue, head, tail, and nextDistance belong to BfsState, created for one traversal. Both drivers receive state explicitly; the functional callbacks bind it through partial. This form uses functional combinators over separate mutable working state and is not presented as a persistent queue.

The selected driver is part of the fixture, not a special entry point. The root starts as an L3 Thread without DATA; the ordinary call specified below is performed after startup. Shared methods are available in the same graph. Working data is passed as explicit arguments; the callback receives a state reference through a bound partial prefix.

| Style | Ordinary call after startup |
| --- | --- |
| Procedural | `BreadthFirst\run(graph; start; BfsProcedural\run)` |
| Functional | `BreadthFirst\run(graph; start; BfsFunctional\run)` |

[Shared AlgorithmArray — complete body](README.md#общая-подготовка-массива), [source](examples/lmx/common/array.lm3), allocates an array and explicitly fills it using [core fill](../LMX_Fn_Receivers/src/fill.lmx). Its body is included once in the complete boundary of each style. It does not assume a zero-valued resize result and does not hide the task algorithm.

### Shared preparation and step implementation

[Source](examples/lmx/common/101_breadth_first_search.lm3). This is a necessary part of both complete listings; its cost does not disappear in the comparison.

```lmx
BfsState:
    @: graph 0
    @: distance 0
    @: queue 0
    int: head 0
    int: tail 1
    int: nextDistance 0

BreadthFirst:
    @: graph
    int: start
    @: traverse
    return: @
    run:
        throws: copy(@AlgorithmArray\make\throws) copy(@FxSeqAllocate\make\throws) copy(@FxApply\apply\throws) ReceiverIndex
        int: n length(graph)
        @: state (@: graph 0; @: distance 0; @: queue 0; int: head 0; int: tail 1; int: nextDistance 0)
        state\graph := graph
        state\distance := AlgorithmArray\make([]int; n; (-1 record))
        if: n = 0
            return: state\distance
        state\queue := FxSeqAllocate\make([]int; n)
        state\queue[0] := start
        state\distance[start] := 0
        FxApply\apply(traverse; FxOne\make(state))
        return: state\distance

BfsDiscover:
    @: state
    int: tail
    int: vertex
    return: int
    run:
        throws: ReceiverIndex
        if: state\distance[vertex] = -1
            state\distance[vertex] := state\nextDistance
            state\queue[tail] := vertex
            tail += 1
        return: tail
```

## LMX — procedural

[Source](examples/lmx/procedural/101_breadth_first_search.lm3); the shared part above is required.

```lmx
BfsProcedural:
    @: state
    return: int
    run:
        throws: copy(@BfsDiscover\run\throws)
        while: state\head < state\tail
            int: vertex state\queue[state\head]
            state\head += 1
            state\nextDistance := state\distance[vertex] + 1
            @: row state\graph[vertex]
            int: i 0
            while: i < length(row)
                state\tail := BfsDiscover\run(state; state\tail; row[i])
                i += 1
        ---
        return: 0
```

## LMX — functional

[Source](examples/lmx/101_breadth_first_search.lm3); the shared part above is required.

```lmx
BfsVisit:
    @: state
    return: int
    next:
        throws: copy(@foldl\throws) copy(@partial\throws) Stop ReceiverIndex
        if: state\head = state\tail
            throw: Stop()
        int: vertex state\queue[state\head]
        state\head += 1
        state\nextDistance := state\distance[vertex] + 1
        state\tail := \foldl(state\graph[vertex]; (state\tail record); partial(@BfsDiscover\run; (state)))
        return: vertex

BfsFunctional:
    @: state
    return: int
    run:
        throws: copy(@collect\throws) copy(@partial\throws)
        collect(partial(@BfsVisit\next; (state)))
        return: 0
```

## Python

[Full source](examples/python/101_breadth_first_search.py).

```python
def breadth_first_search(graph, start):
    distance = [-1] * len(graph)
    if not graph:
        return distance
    queue = [start]
    distance[start] = 0
    head = 0
    while head < len(queue):
        vertex = queue[head]
        head += 1
        for neighbor in graph[vertex]:
            if distance[neighbor] == -1:
                distance[neighbor] = distance[vertex] + 1
                queue.append(neighbor)
    return distance
```

## Java

[Full source](examples/java/101_breadth_first_search.java).

```java
import java.util.Arrays;

final class BreadthFirstExample {
    static int[] run(int[][] graph, int start) {
        int[] distance = new int[graph.length];
        Arrays.fill(distance, -1);
        if (graph.length == 0) return distance;
        int[] queue = new int[graph.length];
        int head = 0, tail = 1;
        queue[0] = start;
        distance[start] = 0;
        while (head < tail) {
            int vertex = queue[head++];
            for (int neighbor : graph[vertex]) {
                if (distance[neighbor] == -1) {
                    distance[neighbor] = distance[vertex] + 1;
                    queue[tail++] = neighbor;
                }
            }
        }
        return distance;
    }
}
```

## Reference scenarios

All fixed cases for this task from [cases.json](tests/cases.json) are shown below; the algorithm also accepts other valid inputs.

| Case | Input | Expected result |
| --- | --- | --- |
| `bfs_empty` | `{"graph":[],"start":-1}` | `[]` |
| `bfs_branch_unreachable` | `{"graph":[[2,1],[3],[3],[],[]],"start":0}` | `[0,1,1,2,-1]` |
| `bfs_self_duplicate` | `{"graph":[[0,1,1],[0,2],[2]],"start":0}` | `[0,1,2]` |
| `bfs_other_start` | `{"graph":[[1],[2],[],[]],"start":1}` | `[-1,0,1,-1]` |

## Comparative publication and validation

The complete sizes of both LMX forms have been recalculated from the current sources and are listed below. Shared parts are included exactly once in every boundary that uses them; all declarations and Throws are retained.

The programs in other languages were checked with a [reproducible runner](tests/run_foreign.py), fixed cases, and 120 generated inputs per task. The [execution report](tests/validation.json) distinguishes this from unconfirmed LMX execution. Callback and resource failures are not replaced with fictitious success; violation of explicitly listed preconditions is not a claimed error-recovery API.

## Complete source size

| Form | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX — procedural | 1259 | 62 |
| LMX — functional | 1413 | 65 |
| Python | <span style="color:#176233"><u>293</u></span> | 15 |
| Java | 447 | 22 |

For each LMX form, all of its source_files are counted, including shared definitions exactly once. All declarations and Throws contribute to the size. Green underlining marks the minimum complete comparable listing; equal minima are highlighted together.

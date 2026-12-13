# 102. Kahn topological sort / dependency order

Produce a deterministic dependency execution order or report a cycle.

## Contract and useful result

graph is given as outgoing-edge lists with valid indices 0..V-1; parallel edges and self-loops are allowed. The result is a present array of all vertices, or absence if there is any cycle, including one in a separate component. An empty graph yields a present empty array. Initial vertices with zero indegree are enqueued in increasing index order; FIFO then applies, and neighbors are considered in graph-row order. This specifies the exact order when multiple valid sorts exist. Each parallel edge separately increases and decreases the degree. A partial order is not returned when a cycle is found.

## Why these languages

Python is convenient for dependencies and DAGs; Java shows the same work using arrays and an explicit queue. Both listings implement the specified FIFO order, not an arbitrary topological permutation.

## Algorithm, sources, and cost

TopologicalX describes the indegree-and-queue algorithm, O(V+E) time, and O(V) space. Python graphlib provides a broader dependency API with a different representation and readiness rules; it is cited as a related standard mechanism, not silently substituted for the agreed FIFO contract.

[Sedgewick / Wayne: TopologicalX](https://algs4.cs.princeton.edu/code/edu/princeton/cs/algs4/TopologicalX.java.html); [Python: graphlib.TopologicalSorter](https://docs.python.org/3/library/graphlib.html).

O(V+E) time and O(V) primary additional space. The functional map/collect operations create additional temporary results of total logical size O(V), while foldl processes each edge once when counting and at most once when removing.

The existing graphlib.TopologicalSorter accepts predecessor relations, has a separate ready/done phase, and defines its own errors. The simple single-call result on this page is not claimed to be a full equivalent of that API; there is no separate hidden core topologicalSort.

## LMX: shared contract of the two forms

The procedure follows the three passes in Python. It counts incoming edges, queues the initially available vertices in index order and releases neighbors as vertices leave the queue. The queue also holds the result. The functional version uses `map`, `foldl` and `collect` for these steps.

| Style | Ordinary call after startup |
| --- | --- |
| Procedural | `TopoProcedural\run(graph)` |
| Functional | `Topological\run(graph TopoFunctional\run)` |

[Shared AlgorithmArray — complete body](README.md#общая-подготовка-массива), [source](examples/lmx/common/array.lm3), allocates an array and explicitly fills it using [core fill](../LMX_Fn_Receivers/src/fill.lmx). Its body is included once in the complete boundary of each style. It does not assume a zero-valued resize result and does not hide the task algorithm.

### Functional helpers

[Source](examples/lmx/common/102_topological_sort.lm3). Only the functional version uses these definitions. Its size includes their full source.

```lmx
TopoState:
    @:
        graph := 0
        degree := 0
        queue := 0
    int:
        n := 0
        head := 0
        tail := 0

Topological:
    @: graph traverse
    return: @FxMaybe
    run:
        throws: copy(@AlgorithmArray\make\throws) copy(@FxSeqAllocate\make\throws) copy(@FxApply\apply\throws) FxRecordArity
        @: state := (merge(@TopoState, ()))
        state\@\graph := graph
        state\int\n := length(graph)
        state\@\degree := AlgorithmArray\make([]int, state\int\n, (0 record))
        state\@\queue := FxSeqAllocate\make([]int, state\int\n)
        FxApply\apply(traverse, FxOne\make(state))
        if: state\int\tail != state\int\n
            return: none()
        return: some(state\@\queue)

TopoCount:
    @: state
    int: ignored vertex
    return: int
    run:
        throws: ReceiverIndex
        state\@\degree[vertex] += 1
        return: 0

TopoEnqueue:
    @: state
    int: vertex
    return: int
    run:
        throws: ReceiverIndex
        if: state\@\degree[vertex] = 0
            state\@\queue[state\int\tail] := vertex
            state\int\tail += 1
        return: vertex

TopoRemove:
    @: state
    int: tail vertex
    return: int
    run:
        throws: ReceiverIndex
        state\@\degree[vertex] -= 1
        if: state\@\degree[vertex] = 0
            state\@\queue[tail] := vertex
            tail += 1
        return: tail
```

## LMX — procedural

[Source](examples/lmx/procedural/102_topological_sort.lm3). The listing also uses `AlgorithmArray`.

```lmx
TopoProcedural:
    @: graph
    return: @FxMaybe
    run:
        throws: copy(@AlgorithmArray\make\throws) copy(@FxSeqAllocate\make\throws) ReceiverIndex FxRecordArity
        int: n := length(graph)
        @:
            degree := AlgorithmArray\make([]int, n, (0 record))
            order := FxSeqAllocate\make([]int n)
        int: i := 0, j := 0
        @: row
        while: i < n
            row := graph[i]
            j := 0
            while: j < length(row)
                degree[row[j]] += 1
                j += 1
            i += 1
        int: tail := 0
        i := 0
        while: i < n
            if: degree[i] = 0
                order[tail] := i
                tail += 1
            i += 1
        int: head := 0
        while: head < tail
            row := graph[order[head]]
            head += 1
            j := 0
            while: j < length(row)
                int: vertex := row[j]
                degree[vertex] -= 1
                if: degree[vertex] = 0
                    order[tail] := vertex
                    tail += 1
                j += 1
        if: tail != n
            return: none()
        return: some(order)
```

## LMX — functional

[Source](examples/lmx/102_topological_sort.lm3); the shared part above is required.

```lmx
TopoRow:
    @: state row
    return: int
    count:
        throws: copy(@foldl\throws) copy(@partial\throws)
        return: \foldl(row, (0 record), partial(@TopoCount\run, (state)))

TopoVisit:
    @: state
    return: int
    next:
        throws: copy(@foldl\throws) copy(@partial\throws) Stop ReceiverIndex
        if: state\int\head = state\int\tail
            throw: Stop()
        int: vertex := state\@\queue[state\int\head]
        state\int\head += 1
        state\int\tail := \foldl(state\@\graph[vertex], (state\int\tail record), partial(@TopoRemove\run, (state)))
        return: vertex

TopoFunctional:
    @: state
    return: int
    run:
        throws: copy(@map\throws) copy(@range\throws) copy(@collect\throws) copy(@partial\throws)
        map(state\@\graph, partial(@TopoRow\count, (state)))
        map(range(0 state\int\n), partial(@TopoEnqueue\run, (state)))
        collect(partial(@TopoVisit\next, (state)))
        return: 0
```

## Python

[Full source](examples/python/102_topological_sort.py).

```python
def topological_sort(graph):
    degree = [0] * len(graph)
    for row in graph:
        for vertex in row:
            degree[vertex] += 1
    order = [v for v, incoming in enumerate(degree) if incoming == 0]
    head = 0
    while head < len(order):
        vertex = order[head]
        head += 1
        for neighbor in graph[vertex]:
            degree[neighbor] -= 1
            if degree[neighbor] == 0:
                order.append(neighbor)
    return order if len(order) == len(graph) else None
```

## Java

[Full source](examples/java/102_topological_sort.java).

```java
final class TopologicalExample {
    static int[] run(int[][] graph) {
        int[] degree = new int[graph.length], order = new int[graph.length];
        for (int[] row : graph) {
            for (int vertex : row) degree[vertex]++;
        }
        int head = 0, tail = 0;
        for (int vertex = 0; vertex < graph.length; ++vertex) {
            if (degree[vertex] == 0) order[tail++] = vertex;
        }
        while (head < tail) {
            for (int neighbor : graph[order[head++]]) {
                if (--degree[neighbor] == 0) order[tail++] = neighbor;
            }
        }
        return tail == graph.length ? order : null;
    }
}
```

## Reference scenarios

All fixed cases for this task from [cases.json](tests/cases.json) are shown below; the algorithm also accepts other valid inputs.

| Case | Input | Expected result |
| --- | --- | --- |
| `topo_empty` | `{"graph":[]}` | `[]` |
| `topo_fifo` | `{"graph":[[2],[2],[3],[],[]]}` | `[0,1,4,2,3]` |
| `topo_duplicate` | `{"graph":[[1,1],[2],[]]}` | `[0,1,2]` |
| `topo_cycle` | `{"graph":[[1],[0],[]]}` | `null` |
| `topo_self` | `{"graph":[[0]]}` | `null` |

## Complete source size

| Form | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX — procedural | 791 | 49 |
| LMX — functional | 1868 | 87 |
| Python | <span style="color:#176233"><u>333</u></span> | 15 |
| Java | 423 | 18 |

Each size includes all source fragments used by that version, including its error declarations.

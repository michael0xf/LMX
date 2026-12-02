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

TopoCount, TopoEnqueue, and TopoRemove are each written once. The procedural form explicitly traverses rows and the queue. The functional form uses map for rows and initial vertices, foldl for each edge row, and collect until the queue is exhausted. Both forms call the same shared Topological\run, which distinguishes none from some(empty array). Python None and Java null mean absence in the fixture, not an empty successful result.

The selected driver is part of the fixture, not a special entry point. The root starts as an L3 Thread without DATA; the ordinary call specified below is performed after startup. Shared methods are available in the same graph. Working data is passed as explicit arguments; the callback receives a state reference through a bound partial prefix.

| Style | Ordinary call after startup |
| --- | --- |
| Procedural | `Topological\run(graph; TopoProcedural\run)` |
| Functional | `Topological\run(graph; TopoFunctional\run)` |

[Shared AlgorithmArray — complete body](README.md#общая-подготовка-массива), [source](examples/lmx/common/array.lm3), allocates an array and explicitly fills it using [core fill](../LMX_Fn_Receivers/src/fill.lmx). Its body is included once in the complete boundary of each style. It does not assume a zero-valued resize result and does not hide the task algorithm.

### Shared preparation and step implementation

[Source](examples/lmx/common/102_topological_sort.lm3). This is a necessary part of both complete listings; its cost does not disappear in the comparison.

```lmx
TopoState:
    @: graph 0
    int: n 0
    @: degree 0
    @: queue 0
    int: head 0
    int: tail 0

Topological:
    @: graph
    @: traverse
    return: @FxMaybe
    run:
        throws: copy(@AlgorithmArray\make\throws) copy(@FxSeqAllocate\make\throws) copy(@FxApply\apply\throws) FxRecordArity
        @: state (@: graph 0; int: n 0; @: degree 0; @: queue 0; int: head 0; int: tail 0)
        state\graph := graph
        state\n := length(graph)
        state\degree := AlgorithmArray\make([]int; state\n; (0 record))
        state\queue := FxSeqAllocate\make([]int; state\n)
        FxApply\apply(traverse; FxOne\make(state))
        if: state\tail != state\n
            return: none()
        return: some(state\queue)

TopoCount:
    @: state
    int: ignored
    int: vertex
    return: int
    run:
        throws: ReceiverIndex
        state\degree[vertex] += 1
        return: 0

TopoEnqueue:
    @: state
    int: vertex
    return: int
    run:
        throws: ReceiverIndex
        if: state\degree[vertex] = 0
            state\queue[state\tail] := vertex
            state\tail += 1
        return: vertex

TopoRemove:
    @: state
    int: tail
    int: vertex
    return: int
    run:
        throws: ReceiverIndex
        state\degree[vertex] -= 1
        if: state\degree[vertex] = 0
            state\queue[tail] := vertex
            tail += 1
        return: tail
```

## LMX — procedural

[Source](examples/lmx/procedural/102_topological_sort.lm3); the shared part above is required.

```lmx
TopoProcedural:
    @: state
    return: int
    run:
        throws: copy(@TopoCount\run\throws) copy(@TopoEnqueue\run\throws) copy(@TopoRemove\run\throws)
        int: i 0
        while: i < state\n
            @: row state\graph[i]
            int: j 0
            while: j < length(row)
                TopoCount\run(state; 0; row[j])
                j += 1
            i += 1
        i := 0
        while: i < state\n
            TopoEnqueue\run(state; i)
            i += 1
        while: state\head < state\tail
            @: row state\graph[state\queue[state\head]]
            state\head += 1
            int: j 0
            while: j < length(row)
                state\tail := TopoRemove\run(state; state\tail; row[j])
                j += 1
        ---
        return: 0
```

## LMX — functional

[Source](examples/lmx/102_topological_sort.lm3); the shared part above is required.

```lmx
TopoRow:
    @: state
    @: row
    return: int
    count:
        throws: copy(@foldl\throws) copy(@partial\throws)
        return: \foldl(row; (0 record); partial(@TopoCount\run; (state)))

TopoVisit:
    @: state
    return: int
    next:
        throws: copy(@foldl\throws) copy(@partial\throws) Stop ReceiverIndex
        if: state\head = state\tail
            throw: Stop()
        int: vertex state\queue[state\head]
        state\head += 1
        state\tail := \foldl(state\graph[vertex]; (state\tail record); partial(@TopoRemove\run; (state)))
        return: vertex

TopoFunctional:
    @: state
    return: int
    run:
        throws: copy(@map\throws) copy(@range\throws) copy(@collect\throws) copy(@partial\throws)
        map(state\graph; partial(@TopoRow\count; (state)))
        map(range(0; state\n); partial(@TopoEnqueue\run; (state)))
        collect(partial(@TopoVisit\next; (state)))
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

## Comparative publication and validation

The complete sizes of both LMX forms have been recalculated from the current sources and are listed below. Shared parts are included exactly once in every boundary that uses them; all declarations and Throws are retained.

The programs in other languages were checked with a [reproducible runner](tests/run_foreign.py), fixed cases, and 120 generated inputs per task. The [execution report](tests/validation.json) distinguishes this from unconfirmed LMX execution. Callback and resource failures are not replaced with fictitious success; violation of explicitly listed preconditions is not a claimed error-recovery API.

## Complete source size

| Form | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX — procedural | 1579 | 88 |
| LMX — functional | 1829 | 89 |
| Python | <span style="color:#176233"><u>333</u></span> | 15 |
| Java | 423 | 18 |

For each LMX form, all of its source_files are counted, including shared definitions exactly once. All declarations and Throws contribute to the size. Green underlining marks the minimum complete comparable listing; equal minima are highlighted together.

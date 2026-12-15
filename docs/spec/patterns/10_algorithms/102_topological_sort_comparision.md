# 102. Kahn topological sort / порядок зависимостей

Чтобы выполнить задачи с зависимостями, сначала выберем те, которые уже можно начать. Алгоритм Кана повторяет этот выбор после каждого шага.

## Что получает и возвращает алгоритм

graph задаётся списками исходящих рёбер с допустимыми индексами 0..V-1; разрешены кратные рёбра и петли. Результат — присутствующий массив всех вершин, либо отсутствие при любом цикле, включая цикл в отдельной компоненте. Пустой граф даёт присутствующий пустой массив. Начальные вершины с нулевой входящей степенью ставятся в очередь по возрастанию индекса; затем действует FIFO, а соседи рассматриваются в порядке строки graph. Это определяет точный порядок при нескольких допустимых сортировках. Каждое кратное ребро отдельно увеличивает и уменьшает степень. Частичный порядок при цикле наружу не возвращается.

## Почему эти языки

Python удобен для обработки зависимостей и DAG; Java показывает ту же работу на массивах с явной очередью. Оба листинга реализуют именно зафиксированный FIFO-порядок, а не произвольную топологическую перестановку.

## Алгоритм, источники и стоимость

TopologicalX описывает алгоритм через входящие степени и очередь, O(V+E) времени и O(V) памяти. Python graphlib предоставляет более широкий API зависимостей с другим представлением и правилами готовности; он указан как близкий стандартный механизм, а не молча подставлен вместо согласованного FIFO-договора.

[Sedgewick / Wayne: TopologicalX](https://algs4.cs.princeton.edu/code/edu/princeton/cs/algs4/TopologicalX.java.html); [Python: graphlib.TopologicalSorter](https://docs.python.org/3/library/graphlib.html).

O(V+E) времени, O(V) основной дополнительной памяти. Функциональные map/collect создают дополнительные временные результаты суммарного логического размера O(V), а foldl обрабатывает каждое ребро один раз при подсчёте и не более одного раза при снятии.

Готовый graphlib.TopologicalSorter принимает predecessor-отношения, имеет отдельную фазу ready/done и свои ошибки. Простой одновызовный результат на этой странице не объявлен полным аналогом того API; отдельного скрытого topologicalSort из ядра нет.

## LMX: общий договор двух форм

Процедура повторяет три прохода Python. Сначала подсчитываются входящие рёбра, затем в очередь в порядке индексов попадают свободные вершины. Каждый снятый элемент освобождает своих соседей. Та же очередь хранит результат. В функциональной версии эти шаги используют `map`, `foldl` и `collect`.

| Стиль | Вызов |
| --- | --- |
| Процедурный | `TopoProcedural\run(graph)` |
| Функциональный | `Topological\run(graph TopoFunctional\run)` |

[Общий AlgorithmArray — полное тело](README.md#общая-подготовка-массива), [исходник](examples/lmx/common/array.lm3), выделяет массив и явно заполняет его через [ядровый fill](../LMX_Fn_Receivers/src/fill.lmx). Его тело входит в полную границу каждого стиля один раз. Оно не предполагает нулевого результата resize и не скрывает алгоритм задачи.

### Вспомогательные методы функциональной версии

[Исходник](examples/lmx/common/102_topological_sort.lm3). Эти определения нужны только функциональной версии и целиком входят в её размер.

```lmx
TopoState:
    graph :@ 0
    degree :@ 0
    queue :@ 0
    n :int 0
    head :int 0
    tail :int 0

Topological:
    @: graph traverse
    return: @FxMaybe
    run:
        throws: copy(@(AlgorithmArray\make\throws)) copy(@(FxSeqAllocate\make\throws)) copy(@(FxApply\apply\throws)) FxRecordArity
        state :@ (merge(@TopoState, ()))
        state\graph := graph
        state\n := length(graph)
        state\degree := AlgorithmArray\make([]int, state\n, (record(0)))
        state\queue := FxSeqAllocate\make([]int, state\n)
        FxApply\apply(traverse, FxOne\make(state))
        if: state\tail != state\n
            return: none()
        return: some(state\queue)

TopoCount:
    state :@
    int: ignored vertex
    return: int
    run:
        throws: ReceiverIndex
        state\degree[vertex] += 1
        return: 0

TopoEnqueue:
    state :@
    vertex :int
    return: int
    run:
        throws: ReceiverIndex
        if: state\degree[vertex] = 0
            state\queue[state\tail] := vertex
            state\tail += 1
        return: vertex

TopoRemove:
    state :@
    int: tail vertex
    return: int
    run:
        throws: ReceiverIndex
        state\degree[vertex] -= 1
        if: state\degree[vertex] = 0
            state\queue[tail] := vertex
            tail += 1
        return: tail
```

## LMX — процедурный

[Исходник](examples/lmx/procedural/102_topological_sort.lm3). Листинг также использует `AlgorithmArray`.

```lmx
TopoProcedural:
    graph :@
    return: @FxMaybe
    run:
        throws: copy(@(AlgorithmArray\make\throws)) copy(@(FxSeqAllocate\make\throws)) ReceiverIndex FxRecordArity
        n :int length(graph)
        @:
            degree := AlgorithmArray\make([]int, n, (record(0)))
            order := FxSeqAllocate\make([]int n)
        int: i := 0, j := 0
        row :@
        while: i < n
            row := graph[i]
            j := 0
            while: j < length(row)
                degree[row[j]] += 1
                j += 1
            i += 1
        tail :int 0
        i := 0
        while: i < n
            if: degree[i] = 0
                order[tail] := i
                tail += 1
            i += 1
        head :int 0
        while: head < tail
            row := graph[order[head]]
            head += 1
            j := 0
            while: j < length(row)
                vertex :int row[j]
                degree[vertex] -= 1
                if: degree[vertex] = 0
                    order[tail] := vertex
                    tail += 1
                j += 1
        if: tail != n
            return: none()
        return: some(order)
```

## LMX — функциональный

[Исходник](examples/lmx/102_topological_sort.lm3); требуется общая часть выше.

```lmx
TopoRow:
    @: state row
    return: int
    count:
        throws: copy(@(foldl\throws)) copy(@(partial\throws))
        return: (foldl(row, (record(0)), partial(@(TopoCount\run), (state))))@

TopoVisit:
    state :@
    return: int
    next:
        throws: copy(@(foldl\throws)) copy(@(partial\throws)) Stop ReceiverIndex
        if: state\head = state\tail
            throw: Stop()
        vertex :int state\queue[state\head]
        state\head += 1
        state\tail := (foldl(state\graph[vertex], (record(state\tail)), partial(@(TopoRemove\run), (state))))@
        return: vertex

TopoFunctional:
    state :@
    return: int
    run:
        throws: copy(@(map\throws)) copy(@(range\throws)) copy(@(collect\throws)) copy(@(partial\throws))
        map(state\graph, partial(@(TopoRow\count), (state)))
        map(range(0 state\n), partial(@(TopoEnqueue\run), (state)))
        collect(partial(@(TopoVisit\next), (state)))
        return: 0
```

## Python

[Полный исходник](examples/python/102_topological_sort.py).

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

[Полный исходник](examples/java/102_topological_sort.java).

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

## Что получается на разных входах

Все фиксированные случаи этой задачи из [cases.json](tests/cases.json) приведены ниже; алгоритм принимает и остальные допустимые входы.

| Случай | Вход | Ожидаемый результат |
| --- | --- | --- |
| `topo_empty` | `{"graph":[]}` | `[]` |
| `topo_fifo` | `{"graph":[[2],[2],[3],[],[]]}` | `[0,1,4,2,3]` |
| `topo_duplicate` | `{"graph":[[1,1],[2],[]]}` | `[0,1,2]` |
| `topo_cycle` | `{"graph":[[1],[0],[]]}` | `null` |
| `topo_self` | `{"graph":[[0]]}` | `null` |

## Размер полного исходника

| Запись | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX — процедурный | 791 | 49 |
| LMX — функциональный | 1826 | 85 |
| Python | <span style="color:#176233"><u>333</u></span> | 15 |
| Java | 423 | 18 |

Для каждой LMX-формы считаются все её source_files, включая общие определения ровно один раз. Все объявления и Throws входят в размер. Зелёным подчёркнут минимум полного сопоставимого листинга; равные минимумы выделены вместе.

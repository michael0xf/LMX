# 101. Breadth-first search / поиск в ширину

Поиск в ширину обходит сначала соседей начальной вершины, затем их соседей. Так находится минимальное число рёбер до каждой достижимой вершины.

## Что получает и возвращает алгоритм

graph — конечный ориентированный граф в виде массива строк соседей; вершины имеют индексы 0..V-1. Каждая строка содержит допустимые int-индексы, порядок сохраняется. Петли и повторные рёбра разрешены. При V>0 start — допустимая вершина; при V=0 используется start=-1 и возвращается пустой массив. Результат содержит V целых расстояний: start имеет 0, недостижимые вершины — -1. Исходные строки не меняются. Посещение отмечается при постановке в очередь, поэтому каждая вершина ставится не более одного раза.

## Почему эти языки

Python показывает компактную обработку списков соседей, Java — явные массивы расстояний и FIFO-очередь ограниченной ёмкости V. Это типичные реализации обхода графа с одинаковым наблюдаемым результатом.

## Алгоритм, источники и стоимость

Boost.Graph описывает FIFO-обход с записью расстояния при обнаружении вершины и оценкой O(V+E). Java Arrays документирует явное заполнение массива; новый общий fill выполняет эту роль в LMX.

[Boost.Graph: breadth_first_search](https://www.boost.org/doc/libs/1_82_0/libs/graph/doc/breadth_first_search.html); [Java: Arrays.fill](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Arrays.html).

O(V+E) времени в худшем случае, O(V) дополнительного рабочего состояния; недостижимые рёбра не обходятся. Функциональная collect дополнительно создаёт конечную последовательность посещённых вершин размера не больше V. Оценка размера живых значений не обещает конкретную политику освобождения арены runtime.

Используются обычные массивы, индекс головы и append в Python. Это не требует отдельного скрытого deque. fill уже включён в общее ядро; выделение массива не считается обещанием нулевых элементов LMX.

## LMX: общий договор двух форм

Как и в Python, процедура хранит расстояния и очередь в локальных переменных. Вершина попадает в очередь один раз, когда её расстояние меняется с −1 на вычисленное значение. В функциональной версии `collect` получает вершины, а `foldl` обходит соседей.

| Стиль | Вызов |
| --- | --- |
| Процедурный | `BfsProcedural\run(graph start)` |
| Функциональный | `BreadthFirst\run(graph start BfsFunctional\run)` |

[Общий AlgorithmArray — полное тело](README.md#общая-подготовка-массива), [исходник](examples/lmx/common/array.lm3), выделяет массив и явно заполняет его через [ядровый fill](../LMX_Fn_Receivers/src/fill.lmx). Его тело входит в полную границу каждого стиля один раз. Оно не предполагает нулевого результата resize и не скрывает алгоритм задачи.

### Вспомогательные методы функциональной версии

[Исходник](examples/lmx/common/101_breadth_first_search.lm3). Эти определения нужны только функциональной версии и целиком входят в её размер.

```lmx
BfsState:
    graph :@ 0
    distance :@ 0
    queue :@ 0
    head :int 0
    tail :int 1
    nextDistance :int 0

BreadthFirst:
    graph :@
    start :int
    traverse :@
    return: @
    run:
        throws: copy(@(AlgorithmArray\make\throws)) copy(@(FxSeqAllocate\make\throws)) copy(@(FxApply\apply\throws)) ReceiverIndex
        n :int length(graph)
        state :@ (merge(@BfsState, ()))
        state\graph := graph
        state\distance := AlgorithmArray\make([]int, n, (record(-1)))
        if: n = 0
            return: state\distance
        state\queue := FxSeqAllocate\make([]int, n)
        state\queue[0] := start
        state\distance[start] := 0
        FxApply\apply(traverse, FxOne\make(state))
        return: state\distance

BfsDiscover:
    state :@
    int: tail vertex
    return: int
    run:
        throws: ReceiverIndex
        if: state\distance[vertex] = -1
            state\distance[vertex] := state\nextDistance
            state\queue[tail] := vertex
            tail += 1
        return: tail
```

## LMX — процедурный

[Исходник](examples/lmx/procedural/101_breadth_first_search.lm3). Листинг также использует `AlgorithmArray`.

```lmx
BfsProcedural:
    graph :@
    start :int
    return: @
    run:
        throws: copy(@(AlgorithmArray\make\throws)) copy(@(FxSeqAllocate\make\throws)) ReceiverIndex
        n :int length(graph)
        distance :@ AlgorithmArray\make([]int, n, (record(-1)))
        if: n = 0
            return: distance
        queue :@ FxSeqAllocate\make([]int n)
        queue[0] := start
        distance[start] := 0
        int: head := 0, tail := 1
        while: head < tail
            vertex :int queue[head]
            head += 1
            row :@ graph[vertex]
            i :int 0
            while: i < length(row)
                neighbor :int row[i]
                if: distance[neighbor] = -1
                    distance[neighbor] := distance[vertex] + 1
                    queue[tail] := neighbor
                    tail += 1
                i += 1
        return: distance
```

## LMX — функциональный

[Исходник](examples/lmx/101_breadth_first_search.lm3); требуется общая часть выше.

```lmx
BfsVisit:
    state :@
    return: int
    next:
        throws: copy(@(foldl\throws)) copy(@(partial\throws)) Stop ReceiverIndex
        if: state\head = state\tail
            throw: Stop()
        vertex :int state\queue[state\head]
        state\head += 1
        state\nextDistance := state\distance[vertex] + 1
        state\tail := (foldl(state\graph[vertex], (record(state\tail)), partial(@(BfsDiscover\run), (state))))@
        return: vertex

BfsFunctional:
    state :@
    return: int
    run:
        throws: copy(@(collect\throws)) copy(@(partial\throws))
        collect(partial(@(BfsVisit\next), (state)))
        return: 0
```

## Python

[Полный исходник](examples/python/101_breadth_first_search.py).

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

[Полный исходник](examples/java/101_breadth_first_search.java).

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

## Что получается на разных входах

Все фиксированные случаи этой задачи из [cases.json](tests/cases.json) приведены ниже; алгоритм принимает и остальные допустимые входы.

| Случай | Вход | Ожидаемый результат |
| --- | --- | --- |
| `bfs_empty` | `{"graph":[],"start":-1}` | `[]` |
| `bfs_branch_unreachable` | `{"graph":[[2,1],[3],[3],[],[]],"start":0}` | `[0,1,1,2,-1]` |
| `bfs_self_duplicate` | `{"graph":[[0,1,1],[0,2],[2]],"start":0}` | `[0,1,2]` |
| `bfs_other_start` | `{"graph":[[1],[2],[],[]],"start":1}` | `[-1,0,1,-1]` |

## Размер полного исходника

| Запись | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX — процедурный | 717 | 36 |
| LMX — функциональный | 1387 | 64 |
| Python | <span style="color:#176233"><u>293</u></span> | 15 |
| Java | 447 | 22 |

Для каждой LMX-формы считаются все её source_files, включая общие определения ровно один раз. Все объявления и Throws входят в размер. Зелёным подчёркнут минимум полного сопоставимого листинга; равные минимумы выделены вместе.

# 105. Dijkstra / кратчайшие взвешенные пути

Алгоритм Дейкстры находит кратчайшие пути от одной вершины. В этом примере веса всех рёбер неотрицательны.

## Что получает и возвращает алгоритм

graph — массив строк рёбер [vertex, weight]; вершины 0..V-1, веса — точные неотрицательные целые. Самопетли, нулевые веса и кратные рёбра разрешены. При V>0 start допустим; при V=0 используется start=-1. Результат содержит V точных расстояний, -1 обозначает недостижимую вершину. Общая область сравнения требует, чтобы все рассматриваемые суммы distance[u]+weight помещались в signed 64-bit; LMX сохраняет их в []bigint, Python — в int, C++ — в int64_t. Это явная общая граница машинной C++-реализации, не свойство bigint LMX. При равном расстоянии первой выбирается меньшая вершина; исходный graph не меняется. Отрицательные веса не входят в договор и не проверяются скрытым дополнительным проходом.

## Почему эти языки

C++ естественен для численных графовых алгоритмов с явной стоимостью памяти, Python — для компактной проверяемой реализации. Во всех языках используется одна версия с линейным поиском минимальной unsettled-вершины; heap отсутствует на обеих сторонах.

## Алгоритм, источники и стоимость

Boost.Graph описывает выбор минимальной текущей метки, релаксацию и требование неотрицательных весов. Его готовая библиотечная реализация использует очередь приоритетов; её более сильная оценка не перенесена на показанный здесь линейный выбор.

[Boost.Graph: Dijkstra shortest paths](https://www.boost.org/doc/libs/1_82_0/libs/graph/doc/dijkstra_shortest_paths.html).

Именно для приведённых тел: O(V²+E) времени и O(V) основного рабочего состояния. Эта оценка следует из не более V выборов минимума по V вершинам и одного рассмотрения каждого достижимого ребра. Функциональные range/collect добавляют временные последовательности O(V) живого размера, а не меняют алгоритм на heap-вариант.

heapq и priority_queue не подключены и не заменены несуществующей функцией LMX. Общие map/foldl/collect/fill остаются стандартными операциями ядра; весь предметный выбор и relax виден на странице.

## LMX: общий договор двух форм

Как и в Python, каждый шаг процедуры выбирает достижимую вершину с минимальным расстоянием и обновляет расстояния до её соседей. Массивы и индекс выбранной вершины локальны. В функциональной версии `foldl` выполняет выбор и обновление, а `collect` завершает обход по `Stop`.

| Стиль | Вызов |
| --- | --- |
| Процедурный | `DijkstraProcedural\run(graph start)` |
| Функциональный | `Dijkstra\run(graph start DijkstraFunctional\run)` |

[Общий AlgorithmArray — полное тело](README.md#общая-подготовка-массива), [исходник](examples/lmx/common/array.lm3), выделяет массив и явно заполняет его через [ядровый fill](../LMX_Fn_Receivers/src/fill.lmx). Его тело входит в полную границу каждого стиля один раз. Оно не предполагает нулевого результата resize и не скрывает алгоритм задачи.

### Вспомогательные методы функциональной версии

[Исходник](examples/lmx/common/105_dijkstra.lm3). Эти определения нужны только функциональной версии и целиком входят в её размер.

```lmx
DijkstraState:
    graph :@ 0
    distance :@ 0
    settled :@ 0
    n :int 0
    best :int -1

Dijkstra:
    graph :@
    start :int
    traverse :@
    return: @
    run:
        throws: copy(@(AlgorithmArray\make\throws)) copy(@(FxApply\apply\throws)) ReceiverIndex
        state :@ (merge(@DijkstraState, ()))
        state\graph := graph
        state\n := length(graph)
        state\distance := AlgorithmArray\make([]bigint, state\n, (record(-1)))
        state\settled := AlgorithmArray\make([]int, state\n, (record(0)))
        if: state\n = 0
            return: state\distance
        state\distance[start] := 0
        FxApply\apply(traverse, FxOne\make(state))
        return: state\distance

DijkstraPick:
    state :@
    int: chosen vertex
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
    state :@
    ignored :int
    edge :@
    return: int
    run:
        throws: ReceiverIndex
        vertex :int edge[0]
        candidate :bigint (state\distance[state\best] + edge[1])
        if: state\distance[vertex] = -1 || candidate < state\distance[vertex]
            state\distance[vertex] := candidate
        return: 0
```

## LMX — процедурный

[Исходник](examples/lmx/procedural/105_dijkstra.lm3). Листинг также использует `AlgorithmArray`.

```lmx
DijkstraProcedural:
    graph :@
    start :int
    return: @
    run:
        throws: copy(@(AlgorithmArray\make\throws)) ReceiverIndex
        n :int length(graph)
        distance :@ AlgorithmArray\make([]bigint, n, (record(-1)))
        if: n = 0
            return: distance
        settled :@ AlgorithmArray\make([]int, n, (record(0)))
        distance[start] := 0
        step :int 0
        while: step < n
            int: best := -1, vertex := 0
            while: vertex < n
                if: !settled[vertex] && distance[vertex] >= 0
                    if: best = -1
                        best := vertex
                    else:
                        if: distance[vertex] < distance[best]
                            best := vertex
                vertex += 1
            if: best = -1
                return: distance
            settled[best] := 1
            row :@ graph[best]
            i :int 0
            while: i < length(row)
                edge :@ row[i]
                neighbor :int edge[0]
                candidate :bigint (distance[best] + edge[1])
                if: distance[neighbor] = -1 || candidate < distance[neighbor]
                    distance[neighbor] := candidate
                i += 1
            step += 1
        return: distance
```

## LMX — функциональный

[Исходник](examples/lmx/105_dijkstra.lm3); требуется общая часть выше.

```lmx
DijkstraStep:
    state :@
    return: int
    next:
        throws: copy(@(range\throws)) copy(@(foldl\throws)) copy(@(partial\throws)) ReceiverIndex Stop
        state\best := (foldl(range(0 state\n), (record(-1)), partial(@(DijkstraPick\run), (state))))@
        if: state\best = -1
            throw: Stop()
        state\settled[state\best] := 1
        foldl(state\graph[state\best], (record(0)), partial(@(DijkstraRelax\run), (state)))
        return: state\best

DijkstraFunctional:
    state :@
    return: int
    run:
        throws: copy(@(collect\throws)) copy(@(partial\throws))
        collect(partial(@(DijkstraStep\next), (state)))
        return: 0
```

## Python

[Полный исходник](examples/python/105_dijkstra.py).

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

[Полный исходник](examples/cpp/105_dijkstra.cpp).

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

## Что получается на разных входах

Все фиксированные случаи этой задачи из [cases.json](tests/cases.json) приведены ниже; алгоритм принимает и остальные допустимые входы.

| Случай | Вход | Ожидаемый результат |
| --- | --- | --- |
| `dijkstra_empty` | `{"graph":[],"start":-1}` | `[]` |
| `dijkstra_relaxation` | `{"graph":[[[1,9],[2,2]],[[3,1]],[[1,1],[3,8]],[],[]],"start":0}` | `[0,3,2,4,-1]` |
| `dijkstra_zero_parallel` | `{"graph":[[[0,0],[1,7],[1,0]],[[2,0]],[[1,0]]],"start":0}` | `[0,0,0]` |
| `dijkstra_large` | `{"graph":[[[1,1000000000000]],[[2,1000000000000]],[]],"start":0}` | `[0,1000000000000,2000000000000]` |

## Размер полного исходника

| Запись | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX — процедурный | 901 | 46 |
| LMX — функциональный | 1687 | 75 |
| Python | <span style="color:#176233"><u>443</u></span> | 20 |
| C++ | 753 | 25 |

Для каждой LMX-формы считаются все её source_files, включая общие определения ровно один раз. Все объявления и Throws входят в размер. Зелёным подчёркнут минимум полного сопоставимого листинга; равные минимумы выделены вместе.

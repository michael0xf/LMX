# 090. MapReduce

Сначала каждый элемент превращают в пару из ключа и значения. Затем одинаковые ключи собирают вместе и сводят их значения к общему результату.

## Пример

Две входные части [1,2] и [3,4] группируются по чётности. Map выдаёт (n mod 2,1); reduce считает элементы.

**Результат** — результат {0:2,1:2}. Чтение итогов выполняется после четырёх подтверждённых reduce-операций.

Нет spill-to-disk, сбойного перезапуска map, dedup, сортировки ключей и durable shuffle. Неотрицательные целые ограничены четырьмя значениями; порядок обработки не влияет на сумму.

## LMX

```lmx
MapperMessage:
    int: value
    @: even
    @: odd
    @: barrier
    map:
        @: reducer := even
        if: value % 2 = 1
            reducer := odd
        post:
            ask:
                reducer\add()
            answer:
                barrier\accepted

ReducerMessage:
    int: count := 0
    return: int
    add:
        node\int\count += 1
        return: read()
    read:
        return: node\int\count
```

У каждого [обработчика сообщений](../MESSAGE_HTTP_PROFILE.md) свои данные. Он обрабатывает запросы по очереди. Метод `post` передаёт запрос адресату и связывает его с ответом.

Хост запускает два MapperMessage и два ReducerMessage. Каждый элемент partition посылается своему mapper. barrier.accepted(int):void считает четыре семантических ответа add; только затем хост запрашивает read у обоих reducers. Barrier не выводится из группировки post автоматически. Go/Erlang используют один reducer для двух ключей — та же агрегация с иным размещением. ReducerMessage повторно использует свой read после изменения count; mapper, отдельные владельцы и подтверждения барьера остаются прежними.

[Отдельный листинг](examples/lmx/090_map_reduce.lm3)

## Go

```go
import "sync"
func MapReduce(parts [][]int) map[int]int {
    keys := make(chan int)
    var wg sync.WaitGroup
    for _, part := range parts {
        wg.Add(1)
        go func(xs []int) {
            defer wg.Done()
            for _, x := range xs { keys <- x % 2 }
        }(part)
    }
    go func(){ wg.Wait(); close(keys) }()
    totals := map[int]int{0:0,1:0}
    for key := range keys { totals[key]++ }
    return totals
}
```

[Отдельный листинг](examples/go/090_map_reduce.go)

## Erlang

```erlang
map_reduce(Parts) ->
    Parent = self(),
    [spawn(fun() -> [Parent ! {key,X rem 2} || X <- Part] end) || Part <- Parts],
    reduce(lists:sum([length(P) || P <- Parts]), #{0=>0,1=>0}).
reduce(0, Totals) -> Totals;
reduce(N, Totals) ->
    receive {key,K} -> reduce(N-1, maps:update_with(K,fun(V)->V+1 end,1,Totals)) end.
```

[Отдельный листинг](examples/erlang/090_map_reduce.erl)

## Сопоставление

LMX выражает shuffle явным выбором Message-владельца ключа; Go channel и Erlang mail переносят ключи. Это раскрывает алгоритм map/group/reduce, но ещё не распределённый движок Google MapReduce.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 216 | 22 |
| Go | 290 | 16 |
| Erlang | 267 | 7 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Dean and Ghemawat — MapReduce](https://research.google/pubs/mapreduce-simplified-data-processing-on-large-clusters/) — Map порождает ключи, shuffle направляет их владельцам, reduce объединяет значения по ключу.
- [Go — Pipelines and cancellation](https://go.dev/blog/pipelines) — Map порождает ключи, shuffle направляет их владельцам, reduce объединяет значения по ключу.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)

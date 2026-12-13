# 058. Thread Pool

Пул рабочих потоков принимает задания через общую очередь. Освободившийся поток берёт следующее задание.

## Пример

Два worker обрабатывают четыре задания 1,2,3,4, вычисляя квадрат.

**Результат** — получено множество результатов {1,4,9,16}; одновременно активны не более двух worker. Порядок ответов не задан.

Показан пул задач, а не доказательство двух OS threads. Размер почты/буфера и fairness задаются отдельно; round-robin LMX не является work stealing.

## LMX

```lmx
PoolMessage:
    int: job
    int: next := 0
    @: worker0
    @: worker1
    submit:
        @: selected := worker0
        if: node\int\next = 1
            selected := worker1
        node\int\next := 1 - node\int\next
        post:
            ask:
                selected\work(job := job)

WorkerMessage:
    int: job
    @: collector
    work:
        post:
            ask:
                collector\accept(value := job * job)
```

У каждого [обработчика сообщений](../MESSAGE_HTTP_PROFILE.md) свои данные. Он обрабатывает запросы по очереди. Метод `post` передаёт запрос адресату и связывает его с ответом.

Хост создаёт ровно два WorkerMessage и один PoolMessage, явно передавая ссылки worker0/worker1/collector. collector.accept(int):void собирает четыре результата и используется как barrier. Pool хранит только прикладные адресаты; runtime membership остаётся Thread.children. Завершение работников после drain выполняет lifecycle harness.

[Отдельный листинг](examples/lmx/058_thread_pool.lm3)

## Go

```go
func Pool(input []int) []int {
    jobs := make(chan int, len(input))
    results := make(chan int, len(input))
    for worker := 0; worker < 2; worker++ {
        go func() { for job := range jobs { results <- job * job } }()
    }
    for _, job := range input { jobs <- job }; close(jobs)
    out := make([]int, 0, len(input))
    for range input { out = append(out, <-results) }
    return out
}
```

[Отдельный листинг](examples/go/058_thread_pool.go)

## Erlang

```erlang
pool(Input) ->
    Parent = self(),
    A = spawn(fun() -> worker(Parent) end),
    B = spawn(fun() -> worker(Parent) end),
    distribute(Input, A, B),
    A ! stop, B ! stop,
    [receive {result, V} -> V end || _ <- Input].
distribute([], _, _) -> ok;
distribute([X | Xs], A, B) -> A ! {job, X}, distribute(Xs, B, A).
worker(Parent) ->
    receive
        {job, X} -> Parent ! {result, X * X}, worker(Parent);
        stop -> ok
    end.
```

[Отдельный листинг](examples/erlang/058_thread_pool.erl)

## Сопоставление

LMX ограничивает количество логических исполнителей; отображение на OS threads определяется штатным Thread scheduler. Go goroutine и Erlang process также не равны одному выделенному OS thread.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 233 | 20 |
| Go | 290 | 11 |
| Erlang | 322 | 14 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Go — Effective Go concurrency](https://go.dev/doc/effective_go) — Ограниченный набор исполнителей переиспользуется для последовательности заданий.
- [Erlang — Concurrent Programming](https://www.erlang.org/doc/system/conc_prog.html) — Ограниченный набор исполнителей переиспользуется для последовательности заданий.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)

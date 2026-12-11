# 054. Competing Consumers

Несколько обработчиков берут задания из одной очереди. Получивший очередное задание отвечает за его обработку.

## Пример

Очередь содержит 1,2,3. Два worker Message по очереди выполняют take до исчерпания.

**Результат** — каждое значение 1,2,3 выдаётся ровно одному worker в этом безаварийном прогоне; пустая очередь даёт −1.

Изъятие не равно durable acknowledgement. Сбой после take может потерять работу; для redelivery нужны leases/ack и идемпотентность. Глобальный порядок завершения не обещан.

## LMX

```lmx
JobQueueMessage:
    @: queue
    return: int
    take:
        if: queue\size() = 0
            return: -1
        return: queue\pop()

WorkerMessage:
    int: job
    @: queueOwner
    @: selfAddress
    @: process
    start:
        post:
            ask:
                queueOwner\take()
            answer:
                selfAddress\received
    ---
    received:
        if: job = -1
            return
        process(job)
        start()
```

queue.size/pop — FIFO одного JobQueueMessage. Хост создаёт два WorkerMessage, каждому явно передаёт queueOwner и selfAddress. Worker start и received посылают post и завершают turn; received вызывается следующим входом после результата take. Никакого блокирующего ожидания собственного answer внутри turn нет. process(int):void завершает работу и пишет в потокобезопасный sink. Go закрывает jobs channel; C# завершает ChannelWriter и запускает два Worker через Task.Run.

[Отдельный листинг](examples/lmx/054_competing_consumers.lm3)

## Go

```go
func Worker(jobs <-chan int, process func(int), done chan<- bool) {
    for job := range jobs { process(job) }
    done <- true
}
func Start(jobs <-chan int, process func(int)) {
    done := make(chan bool, 2)
    go Worker(jobs, process, done); go Worker(jobs, process, done)
    <-done; <-done
}
```

[Отдельный листинг](examples/go/054_competing_consumers.go)

## C#

```csharp
static async System.Threading.Tasks.Task Worker(
    System.Threading.Channels.ChannelReader<int> jobs,
    System.Action<int> process) {
    await foreach (int job in jobs.ReadAllAsync()) process(job);
}
static System.Threading.Tasks.Task Start(
    System.Threading.Channels.ChannelReader<int> jobs,
    System.Action<int> process) =>
    System.Threading.Tasks.Task.WhenAll(
        System.Threading.Tasks.Task.Run(() => Worker(jobs, process)),
        System.Threading.Tasks.Task.Run(() => Worker(jobs, process)));
```

[Отдельный листинг](examples/csharp/054_competing_consumers.cs)

## Сопоставление

Worker не конкурируют за выполнение одного LMX Thread: конкурируют запросы к QueueMessage, затем работа идёт в разных Message. Go channel и .NET Channel предоставляют собственную атомарную выдачу.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 242 | 24 |
| Go | 233 | 9 |
| C# | 445 | 11 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Microsoft Azure — Competing Consumers](https://learn.microsoft.com/en-us/azure/architecture/patterns/competing-consumers) — Несколько рабочих участников запрашивают работу у единственного владельца очереди.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)

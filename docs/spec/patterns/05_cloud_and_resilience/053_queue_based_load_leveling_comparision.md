# 053. Queue-Based Load Leveling

Очередь сглаживает всплески нагрузки. Производитель складывает в неё задания, а потребитель забирает их по мере готовности.

## Пример

В очередь сразу поступают 1,2,3. Каждый tick обрабатывает не более одного элемента.

**Результат** — после первого tick обработан только 1; после трёх — 1,2,3, очередь пуста.

Очередь в памяти не переживает crash. Capacity, persistence, retry и dead-letter policy являются расширениями, одинаково необходимыми во всех языках.

## LMX

```lmx
BufferMessage:
    int: job
    @: queue
    @: process
    accept:
        queue\push(job)
    tick:
        if: queue\size() > 0
            int: next := queue\pop()
            process(next)
```

У каждого [обработчика сообщений](../MESSAGE_HTTP_PROFILE.md) свои данные. Он обрабатывает запросы по очереди. Метод `post` передаёт запрос адресату и связывает его с ответом.

queue.push(int), size():int, pop():int — поставленная owner-local FIFO, pop требует непустую очередь; process(int):void — завершённая обработка. Хост посылает accept и tick владельцу; tick не запускается автоматически почтой. В Go/C# вызовы экземпляра также serial.

[Отдельный листинг](examples/lmx/053_queue_based_load_leveling.lm3)

## Go

```go
type Buffer struct { jobs []int }
func (b *Buffer) Accept(job int) { b.jobs = append(b.jobs, job) }
func (b *Buffer) Tick(process func(int)) {
    if len(b.jobs) == 0 { return }
    job := b.jobs[0]; b.jobs = b.jobs[1:]; process(job)
}
```

[Отдельный листинг](examples/go/053_queue_based_load_leveling.go)

## C#

```csharp
sealed class Buffer {
    readonly System.Collections.Generic.Queue<int> jobs = new();
    public void Accept(int job) => jobs.Enqueue(job);
    public void Tick(System.Action<int> process) {
        if (jobs.Count > 0) process(jobs.Dequeue());
    }
}
```

[Отдельный листинг](examples/csharp/053_queue_based_load_leveling.cs)

## Сопоставление

LMX inbox служит доставке, а прикладной буфер и темп обслуживания здесь заданы явно. Ни один листинг не маскирует unbounded очередь как backpressure.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 113 | 10 |
| Go | 189 | 6 |
| C# | 202 | 7 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Microsoft Azure — Queue-Based Load Leveling](https://learn.microsoft.com/en-us/azure/architecture/patterns/queue-based-load-leveling) — Буферная очередь отделяет быстрый приём запросов от ограниченной скорости обработки.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)

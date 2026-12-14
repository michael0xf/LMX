# 044. Sidecar

Вспомогательная служба работает рядом с основной и берёт на себя одну из её технических задач.

## Пример

Приложение посылает запись 7 локальному журналирующему sidecar, который записывает её в sink.

**Результат** — Sink содержит одну запись 7. Завершение deployment закрывает и приложение, и sidecar.

Развёртывание и IPC-кодек заданы контрактом профиля и не реализованы листингом. Без отдельного процесса этот листинг описывает вспомогательный actor, а не полный Sidecar.

## LMX

```lmx
AppMessage:
    record :int
    sidecar :@
    run:
        post:
            ask:
                sidecar\append(record(record :=))

LogSidecarMessage:
    record :int
    sink :@
    append:
        sink\write(record)
```

У каждого [обработчика сообщений](../MESSAGE_HTTP_PROFILE.md) свои данные. Он обрабатывает запросы по очереди. Метод `post` передаёт запрос адресату и связывает его с ответом.

sink.write(int): void — поставленный append-only sink. sendLocal/post создаёт письмо, декодируемое sidecar. В LMX sidecar является Message другого процесса и адресуется локальным HTTP endpoint. В Go channel и C# enumerable здесь адаптеры декодированного IPC-входа, а не доказательство отдельного процесса.

[Отдельный листинг](examples/lmx/044_sidecar.lm3)

## Go

```go
func App(record int, sendLocal func(int)) { sendLocal(record) }
func Sidecar(in <-chan int, write func(int)) {
    for record := range in { write(record) }
}
```

[Отдельный листинг](examples/go/044_sidecar.go)

## C#

```csharp
static void App(int record, System.Action<int> sendLocal) => sendLocal(record);
static void Sidecar(System.Collections.Generic.IEnumerable<int> input,
                    System.Action<int> write) {
    foreach (int record in input) write(record);
}
```

[Отдельный листинг](examples/csharp/044_sidecar.cs)

## Сопоставление

Основной код мал во всех языках; определяющая часть Sidecar — deployment: два процесса/контейнера, общий lifecycle и endpoint. Локальный дочерний Message в одном процессе имеет более слабую изоляцию.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 134 | 12 |
| Go | 130 | 4 |
| C# | 204 | 5 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Microsoft Azure — Sidecar](https://learn.microsoft.com/en-us/azure/architecture/patterns/sidecar) — Служебная обработка выполняется рядом с приложением в отдельном процессе с общим жизненным циклом.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
